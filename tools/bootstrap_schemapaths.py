"""Bootstrap a workbook's schema-path placement spec (docs/<wb>.schemapaths.json) WITHOUT a hand-
authored `schema path` column, by combining:

  1. a path LIBRARY from an already-clean reference workbook (LA-Q_SF-ICPMS) — reused for rows whose
     Metadata Item matches (exactly, or via a Procedure<->Protocol rename);
  2. CONTENT inference for the rest — direct protocol props, method parameters, analyte columns, and
     the shared analysis-instance rows — from the tier + Data Type columns.

Every inferred path is canonicalised (normalize_schema_paths.mechanical) and parser-validated
(schema_path_parser); anything that can't be resolved is FLAGGED for a human (typically the
technique-specific instrument tree). Output feeds the existing path-driven generator unchanged.

    python tools/bootstrap_schemapaths.py <workbook.xlsx>            # write spec + coverage report
    python tools/bootstrap_schemapaths.py <workbook.xlsx> --dry-run
"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_tapp as b
import tapp_source
import _tapp_lib
import normalize_schema_paths as norm
import schema_path_parser as spp
import schemapath_io

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# the reference library is the (curated) LA-Q sidecar CSV
LIB_SPEC = schemapath_io.csv_path(os.path.join(ROOT, "docs", "LA-Q_SF-ICPMS_TAPP_v3.xlsx"))

# analysis-instance shared rows keyed by a normalized item token -> canonical $Dataset path.
# (identical technique-to-technique; sourced from the LA-Q reference.)
SHARED = {
    "analyst": "$Dataset.schema:contributor[schema:roleName='analyst'].schema:name",
    "analysis start date": "$Dataset.prov:wasGeneratedBy.schema:startTime",
    "analysis end date": "$Dataset.prov:wasGeneratedBy.schema:endTime",
    "funding source for analysis": "$Dataset.schema:funding",
}


def _norm(s):
    return " ".join(str(s).split()).lower()


def _aslist(p):
    return list(p) if isinstance(p, list) else [p]


def load_rows(path):
    rs = tapp_source.rows(path)            # .csv or .xlsx
    hdr = [(str(c).strip() if c is not None else "") for c in rs[0]]
    def col(*pfx):
        return next((i for i, h in enumerate(hdr) for p in pfx if h.lower().startswith(p)), None)
    ci = {"P": col("procedure-level", "protocol-level", "procedure", "protocol"),
          "A": col("analysis-level", "analysis"), "dt": col("data type"),
          "kb": col("keyed by", "keyed"),
          # Column K (tapp b6af32d). NOTE the "procedure" prefix above would also match
          # "Procedure Value"; it is safe only because "Procedure-Level Tier" sits at a
          # LOWER index and col() returns the first matching header.
          "pv": col("procedure value")}
    out = []
    for r in rs[1:]:
        it = (str(r[0]).strip() if r[0] else "")
        if not it or re.match(r"^\d+\.\s", it):
            continue
        g = lambda k: (str(r[ci[k]]).strip() if ci[k] is not None and ci[k] < len(r) and r[ci[k]] else "")
        out.append({"item": it, "P": g("P"),
                    "A": _tapp_lib._derive_analysis_tier(g("P"), g("A"), g("pv"), it),
                    "dt": g("dt"), "kb": g("kb")})
    return out


_MD_DEFAULT_RE = re.compile(
    r"^\$MethodDefinition\.schema:additionalProperty\[schema:name='(.+?)'\]\.schema:defaultValue$")


# (Protocol tier, Analysis tier) pairs the canonical matrix (docs/TierImplementationPatterns.xlsx)
# says are DUAL-HOMED: a protocol-level default in the TAPP plus a per-analysis value in the detail.
# Advanced/Basic belongs here because the matrix requires a detail property for it; it previously
# fell through to the read-only branch and landed in the TAPP only.
DUAL_HOMED = {("Advanced", "Editable"), ("Advanced", "Advanced"), ("Advanced", "Basic"),
              ("Basic", "Editable")}

# Matching $Dataset counterpart for a direct ada: protocol property (the Basic tier shape).
_MD_ADA_DEFAULT_RE = re.compile(r"^\$MethodDefinition\.ada:(.+?)Default$")

# A TAPP path nested under an instrument or a workflow step. The tail may express its default
# either way, and both forms are in use:
#   …schema:instrument[X].schema:additionalProperty[P].schema:defaultValue   (Advanced shape)
#   …schema:instrument[X].ada:acceleratingVoltageDefault                     (Basic shape, nested)
_MD_NESTED_RE = re.compile(
    r"^\$MethodDefinition\.(schema:instrument\[[^\]]*\]|schema:actionProcess\.schema:step\[[^\]]*\])"
    r"\.(.+)$")
_ADA_DEFAULT_TAIL_RE = re.compile(r"^(ada:.+)Default$")


# Anything under ada:targetSpeciesTemplate — the per-analyte column definitions and the default analyte
# rows.
_ANALYTE_TEMPLATE_RE = re.compile(r"\bada:targetSpeciesTemplate\b")


def is_analyte_template(path):
    """True for a path targeting the analyte template, which is NEVER dual-homed.

    An analyteColumn is a column DEFINITION, not a value: the per-analyte values live in the rows —
    ada:defaultTargetSpecies on the TAPP side, and schema:variableMeasured on the dataset side. So there
    is nothing for a $Dataset schemapath to point at; the analysis-tier expression of an analyte
    column is a variableMeasured array that no schemapath row describes.

    Editable-vs-read-only is still carried, on the column's schema:readonlyValue (54 read-only /
    29 editable across the registry). TargetSpeciesColumn does have a schema:defaultValue slot, but it is
    unused and means something different anyway — a default across ALL analyte rows, where the
    protocol's actual per-element defaults are the ada:defaultTargetSpecies rows themselves.

    Without this guard a Basic/Editable analyte column looks dual-homable on its tiers alone, and
    every pass would try to give it a $Dataset partner it must not have.
    """
    return bool(_ANALYTE_TEMPLATE_RE.search(path))


def _dataset_counterpart(path, item):
    if is_analyte_template(path):
        return None
    """The $Dataset partner for a TAPP-side default, MIRRORING any nesting.

    A nested default keeps its context on the dataset side rather than collapsing to a flat
    property, because the context is what says which instrument or which step the value belongs to:

      $MethodDefinition.schema:instrument[X].schema:additionalProperty[P].schema:defaultValue
        -> $Dataset.prov:wasGeneratedBy.schema:instrument[X].schema:additionalProperty[P].schema:value

      $MethodDefinition.schema:instrument[X].ada:acceleratingVoltageDefault
        -> $Dataset.prov:wasGeneratedBy.schema:instrument[X].ada:acceleratingVoltage

      $MethodDefinition.schema:actionProcess.schema:step[S]....schema:defaultValue
        -> $Dataset.prov:wasGeneratedBy.schema:actionProcess.schema:step[S]....schema:value

    schema:instrument keeps its name: the provenance activity carries what it used as
    schema:instrument too (until 2026-11-11 it was prov:used, and this rewrote the head to it).
    The Default marker is dropped on the dataset side — that value is the
    actual one, not a default. Un-nested defaults hang off prov:wasGeneratedBy too:

      $MethodDefinition.schema:additionalProperty[P].schema:defaultValue
        -> $Dataset.prov:wasGeneratedBy.schema:additionalProperty[P].schema:value
    """
    m = _MD_NESTED_RE.match(path)
    if m:
        head, tail = m.group(1), m.group(2)
        if tail.endswith(".schema:defaultValue"):
            tail = tail[: -len(".schema:defaultValue")] + ".schema:value"
        else:
            ada = _ADA_DEFAULT_TAIL_RE.match(tail)
            if not ada:
                return None      # nested but not a default (identity / read-only) -> no partner
            tail = ada.group(1)
        return f"$Dataset.prov:wasGeneratedBy.{head}.{tail}"
    # Un-nested defaults land on the provenance ACTIVITY, not the dataset itself: the value records
    # what this analysis session used, which is what prov:wasGeneratedBy denotes. A bare
    # `$Dataset.schema:additionalProperty[…]` is not a grammar family (SCHEMA_PATH_GRAMMAR.md lists
    # only `dataset-prov-parameter`), so emitting it produced rows no emitter could consume.
    if _MD_DEFAULT_RE.match(path):
        return (f"$Dataset.prov:wasGeneratedBy.schema:additionalProperty"
                f"[schema:name='{_MD_DEFAULT_RE.match(path).group(1)}'].schema:value")
    if _MD_ADA_DEFAULT_RE.match(path):
        return (f"$Dataset.prov:wasGeneratedBy.schema:additionalProperty"
                f"[schema:name='{item}'].schema:value")
    return None


def _dualize(paths, row):
    """Editable protocol parameters are DUAL-HOMED: the TAPP carries the protocol default and the
    detail carries the per-dataset value. For a dual-homed (Protocol, Analysis) row whose path is a
    recognised MethodDefinition DEFAULT, also emit the $Dataset counterpart (see
    _dataset_counterpart for the nesting mirror).

    Only paths that actually express a default are dualized — `…schema:defaultValue` or a direct
    `ada:{name}Default`. A nested path ending in `.schema:value`, `.schema:description` or
    `.schema:identifier` is the READ-ONLY shape or an identity field, so it is left alone rather
    than guessed at; that also keeps identity rows (schema:location, a computational tool's name,
    schema:relatedLink) single-homed, which is correct — they are not per-analysis parameters.
    """
    if (row["P"], row["A"]) not in DUAL_HOMED:
        return paths
    if any(is_analyte_template(p) for p in paths):
        return paths            # analyte columns are never dual-homed — see is_analyte_template
    out = list(paths)
    if any(p.startswith("$Dataset.") for p in out):
        return out
    for p in paths:
        partner = _dataset_counterpart(p, row["item"])
        if partner:
            out.append(partner)
            break
    return out


_ISAMPLE = "https://w3id.org/isample/vocabulary/materialsampleobjecttype/materialsample"


# Some items are selected in schema:variableMeasured by a shorter name than the table's wording.
# The selector literal is the variable's own name, not the Metadata Item.
# A reported property whose `schema:variableMeasured[schema:name=...]` selector is NOT its item
# name. Empty, deliberately: the one entry it held shortened
# "Goodness-of-Fit or Dispersion Statistic" to "Goodness-of-Fit", but that short token is the
# `dqv:isMeasurementOf` measurement name, not the variable name - all 9 authored variableMeasured
# rows use the full item name, so the shortening matched none of them and reported an existing
# keyed row as missing.
_VM_SELECTOR = {}


def _reported_property_paths(row, it):
    """The reported-property route, which depends on the row's tier pair."""
    name = _VM_SELECTOR.get(_norm_item(it), it)
    P = re.sub(r"[^a-z]+", "", str(row.get("P") or "").lower())
    A = re.sub(r"[^a-z]+", "", str(row.get("A") or "").lower())
    ds = f"$Dataset.schema:variableMeasured[schema:name='{name}'].schema:value"
    if P in ("na", "n/a", ""):
        return [ds]
    leaf = "schema:value" if A == "readonly" else "schema:defaultValue"
    return [f"$MethodDefinition.schema:variableMeasured[schema:name='{name}'].{leaf}", ds]


def _norm_item(s):
    """Case/punctuation-insensitive item key, for the keyed_path item overrides."""
    return re.sub(r"[^a-z0-9]+", " ", str(s).lower()).strip()


def keyed_path(row):
    """The canonical schema path(s) implied by the workbook's 'Keyed By' column, or None to fall
    through to content inference. `defines: X` rows are the template's list ROOT; the plain values
    are its per-member COLUMN family. Technique-scoped keys (channel — which needs a specific
    instrument component to host it — and the standard/combination keys) are left to inference or
    hand-authoring, so this only routes the technique-agnostic families."""
    kb = (row.get("kb") or "").strip().lower()
    it = row["item"]
    if not kb or kb == "(none)":
        return None
    # A few items are not generic members of their domain: they map onto a first-class property of
    # the sample rather than onto an additionalProperty bag keyed by their own name. Checked before
    # the domain routes so the specific rule wins.
    _STANDARD_COLUMNS = "$MethodDefinition.ada:standardTemplate.ada:standardColumns[]"
    item_routes = {
        "sample persistent identifier":
            [f"$Dataset.prov:wasGeneratedBy.schema:object[@type='{_ISAMPLE}'].schema:identifier"],
        # The certified value of a standard, delivered by tapp 2a96259 (tapp#22) and keyed
        # `standard x reported property` -- the standards table's own key, since a standard has one
        # accepted value per reported property.
        #
        # ITEM-ROUTED RATHER THAN KEY-ROUTED, AND THAT IS THE WHOLE POINT. `standard x reported
        # property` has TWO legitimate destinations and the key alone cannot choose between them:
        # a PROPERTY OF THE STANDARD (its accepted value) belongs on the procedure's standards
        # table, while a MEASUREMENT AGAINST the standard (achieved precision, achieved accuracy)
        # belongs on the record at
        # $Dataset.dqv:hasQualityMeasurement[dqv:isMeasurementOf=...].dqv:value. Both are the same
        # key by design -- tapp Rule 14.1 makes those fields two-level, expected at the procedure
        # and achieved at the session.
        #
        # Measured before writing this: 69 sidecar rows carry that key -- 36 empty (these three
        # items) and 33 ALREADY PLACED on dqv:hasQualityMeasurement, of which 26 are
        # Source=authored. A generic `routes` entry would re-route all 33, because the `if it in
        # keep:` branch below treats a keyed route as authoritative and overrides whatever the
        # sidecar had, authored included. That is the SEM-FIBSEM failure -- 21 authored paths
        # flattened -- reached through the route table instead of through --reseed.
        "reference value": [_STANDARD_COLUMNS],
        "reference value uncertainty": [_STANDARD_COLUMNS],
        "reference value uncertainty basis": [_STANDARD_COLUMNS],
    }
    special = item_routes.get(_norm_item(it))
    if special:
        return (special, "keyed:" + kb.replace(" ", "-"))

    routes = {
        "defines: analyte": ["$MethodDefinition.ada:targetSpeciesTemplate.ada:defaultTargetSpecies[]"],
        "analyte": ["$MethodDefinition.ada:targetSpeciesTemplate.ada:targetSpeciesColumns[]"],
        # `channel` is a keyed table exactly like `analyte`: a spectrometer/detector channel
        # assignment repeats the same set of columns. It was left unrouted as "technique-scoped",
        # and in the absence of a route the sidecars drifted onto three different structures —
        # analyte columns (which conflates a channel with the element it measures), instrument
        # hasPart components, and bare ada: defaults.
        "channel": ["$MethodDefinition.ada:monitoredPropertyTemplate.ada:monitoredPropertyColumns[]"],
        "defines: reported property": ["$MethodDefinition.ada:reportedProperties[]"],
        # TIER-DEPENDENT. A reported property is stated by the procedure only when the procedure
        # has something to state: at Protocol N/A there is no procedure side at all, and where the
        # analysis cannot vary it (Read-Only) the procedure states a VALUE, not a default. Emitting
        # `…defaultValue` for every tier asserted an editable default that the tier denies.
        "reported property": _reported_property_paths(row, it),
        # Core v8 (amds-ldeo/tapp#8) split `Sampling Unit`. The definer is now the NAME, and it
        # lives on the SAMPLE, because a sampling unit that belongs to no sample does not exist --
        # which is why the key is the containment form `sample > sampling unit` and not
        # `sampling unit per sample`, whose `per` parent is documented nullable. The old
        # `defines: sampling unit` is retired: `ada:samplingUnitType` holds a controlled type and
        # defines nothing, so it routes as a plain procedure property with no key.
        # The identifier of a PARTICULAR sampling unit is not metadata. The procedure and the
        # analysis can state only the KIND of unit (ada:samplingUnitType); a particular unit is a
        # column in one of the dataset's distributions, declared here as the variableMeasured that
        # names it. Settled 2026-10-01, after an array of sampling-unit OBJECTS was tried on
        # 2026-09-25 and removed: the binding from a unit to its target material exists only in the
        # instance data table beside the analytical results, so there is nothing for the record to
        # hold but the column declaration.
        "defines: sample > sampling unit":
            [f"$Dataset.schema:variableMeasured[schema:name='{it}']"],
        "defines: sample": [f"$Dataset.prov:wasGeneratedBy.schema:object[@type='{_ISAMPLE}'].schema:name"],
        # Dual-homed, like `reported property`: the procedure states a default for the sample
        # property, and each analysis supplies its own value. Routing only the $Dataset half left
        # the procedure side unstated for every sample-keyed field.
        "sample": [f"$MethodDefinition.schema:object[@type='{_ISAMPLE}']"
                   f".schema:additionalProperty[schema:name='{it}'].schema:defaultValue",
                   f"$Dataset.prov:wasGeneratedBy.schema:object[@type='{_ISAMPLE}']"
                   f".schema:additionalProperty[schema:name='{it}'].schema:value"],

        # --- the 2026-10-01 delivery's two new domains (tapp @ 94fa379) -----------------------
        #
        # Routed to follow the keying model the Legends sheet now states outright: `defines: X` is
        # "the header of the child table, not a column in it", a bare domain is a column in that
        # table, and `X x Y` is a composite key. So a definer gets the row's identifying property
        # and a plain key gets the row array itself.
        #
        # target material is PROCEDURE-side: it is what the procedure declares it can analyse
        # (Basic/Read-Only), and the five electron-beam conditions plus Primary Calibration
        # Standard Name are keyed by it, so the per-material values ride on these rows.
        # The standards table, delivered by tapp 2a96259 (tapp#22). `defines: standard` is the row
        # list, `standard` the per-standard column family -- the same definer/column split every
        # other domain uses. Safe to route generically, unlike `standard x reported property`
        # above: measured before writing, ALL 48 rows carrying these two keys are empty
        # (Source=flagged) in all 12 composition sidecars, so an authoritative route has nothing
        # to override. `Reference Materials` was renamed from `Secondary Reference Materials`,
        # which is why its old $Dataset placement is gone and only the procedure side survives.
        "defines: standard": ["$MethodDefinition.ada:standardTemplate.ada:defaultStandards[]"],
        "standard": [_STANDARD_COLUMNS],

        "defines: target material": ["$MethodDefinition.ada:targetMaterialTemplate.ada:defaultTargetMaterials[]"],
        "target material": ["$MethodDefinition.ada:targetMaterialTemplate.ada:targetMaterialColumns[]"],
        # `Calibration Standard` (renamed from Primary Calibration Standard Name) and
        # `Quality-Control Standards`, 12 tables each -- the two roles of the CALIBRATION ASSIGNMENT
        # table, which is the only thing keyed this way.
        #
        # THIS ROUTE USED TO COLLAPSE THE CROSS-PRODUCT and the collapse lost half of it. It pointed
        # at ada:targetMaterialColumns[] under the convention that "the cross-product is ONE column
        # on the X rows, and the Y half -- here the target species -- is carried by the column's
        # schema:valueName". The emitter NEVER IMPLEMENTED that convention: the generated column is
        # just `schema:valueName: calibrationStandard` with an @id of
        # ada:targetMaterialColumn/<TAPP>/calibrationStandard, so which target species a standard
        # calibrated was recorded NOWHERE. A convention a generator does not implement is not a
        # convention, it is a silent omission with a comment over it.
        #
        # Both halves are now real key columns of ada:calibrationAssignmentTemplate (tapp#22,
        # delivered 2a96259), so a row names the material AND the species.
        #
        # `target material x monitored property` below is the SAME unimplemented convention on a
        # different key (Peak and Background Counting Time) and is deliberately NOT changed here:
        # it needs its own target-material x monitored-property container, and that is a separate
        # decision from this one. So is the pre-Legend fallback still holding ~55 cross-product rows
        # on ada:targetSpeciesColumns[].
        "target material x target species": ["$MethodDefinition.ada:calibrationAssignmentTemplate.ada:calibrationAssignmentColumns[]"],

        # Same construction, added by tapp 6a6eed2: Peak and Background Counting Time in EPMA v88,
        # SEM v85 and SEM_Composition v83 moved from `monitored property` to
        # `target material x monitored property`, because a counting time is set per spectrometer
        # AND per material. X names the table and the monitored-property half rides the column's
        # schema:valueName, exactly as above. Routed rather than left to inference because the
        # cross-product has a settled home the moment the X half is a table we own.
        "target material x monitored property": ["$MethodDefinition.ada:targetMaterialTemplate.ada:targetMaterialColumns[]"],

        # combined result is ANALYSIS-side only. The procedure can say HOW results will be
        # combined (Combination Method, keyed by reported property) but never WHICH were, so
        # there is no procedure-side counterpart to route. It sits on the ACTIVITY rather than in
        # a sample because a combined result names its own sample and need not belong to exactly
        # one -- an isochron over 36 runs is the case in hand -- which is the opposite of
        # sampling units, nested in the sample precisely because a unit cannot belong to two.
        "defines: combined result":
            ["$Dataset.prov:wasGeneratedBy.ada:combinedResults[].schema:name"],
        "combined result": ["$Dataset.prov:wasGeneratedBy.ada:combinedResults[]"],
        # Goodness-of-Fit or Dispersion Statistic, and Other Statistics. The cross-product rides
        # on the combined-result row as a per-reported-property value; the reported-property half
        # of the key is carried by the column's valueName, not by a second container.
        "combined result x reported property":
            ["$Dataset.prov:wasGeneratedBy.ada:combinedResults[]"],
    }

    # The Rule 7 key vocabulary was renamed twice under these routes, and because an
    # unrouted key returns None rather than raising, both renames broke routing SILENTLY:
    #
    #   2026-09-01  analyte -> target species       (tapp aafd6d3)
    #   2026-09-10  channel -> monitored property   (tapp f95ce2f..9ef18c2)
    #
    # By 6f29b4c three of the eight routes above matched nothing in the sixteen current
    # tables -- `analyte`, `defines: analyte`, `channel` -- while 181 rows carrying their
    # replacements fell through to generic inference. That is the drift the `channel`
    # route was added to stop, recurring on the same route under a new name.
    #
    # The new keys ALIAS the old routes rather than restating their paths, so this is
    # behaviour-preserving by construction -- the same schema paths, reached by the new
    # key names -- and the ada: property renames of the Analyte -> Target Species work
    # flow through here on their own instead of needing a second edit that could be
    # missed.
    #
    # Note the property names still say `analyte` and `channel` while the keys reaching
    # them no longer do. Whether ada:targetSpeciesTemplate becomes ada:targetSpeciesTemplate,
    # and whether `monitored property` earns its own family rather than borrowing
    # ada:monitoredPropertyTemplate, are open questions with Ruolin -- A1 and section 6 of
    # docs/TAPP-2026-09-11-migration-plan.md in the metadata repo. Aliasing keeps this
    # step from prejudging either.
    routes["target species"] = routes["analyte"]
    routes["defines: target species"] = routes["defines: analyte"]
    routes["monitored property"] = routes["channel"]

    p = routes.get(kb)
    return (p, "keyed:" + kb.replace(" ", "-")) if p else None


def infer(row, lib, lib_norm, sidecar):
    """Return (paths_list, source) or (None, reason). paths_list is usually length 1, but 2 for a
    dual-homed editable protocol parameter (TAPP defaultValue + detail value)."""
    it, P, A, dt = row["item"], row["P"], row["A"], row["dt"]
    # 0. per-workbook override sidecar (authored paths for rows content can't resolve)
    ov = sidecar.get(it)
    if ov:
        if ov.get("path"):
            return [ov["path"]], "sidecar"
        if ov.get("name"):  # a curated dataset-scalar name for an analysis-instance row
            return [f"$Dataset.ada:{ov['name']}"], "sidecar:name"
    # 0b. the workbook's Keyed By column routes template families to their canonical structure
    kp = keyed_path(row)
    if kp:
        return kp
    # 1. exact reference match (identity, instrument, params — path is exactly right for the same item)
    if it in lib:
        return _dualize(_aslist(lib[it]["path"]), row), "reuse"
    # 2. Procedure<->Protocol rename of a reference row (identity/shared rows carry no item name)
    alt = re.sub(r"\bProcedure\b", "Protocol", it)
    if alt != it and alt in lib:
        return _dualize(_aslist(lib[alt]["path"]), row), "reuse:proc->prot"
    n = _norm(it)
    if n in lib_norm:
        return _dualize(_aslist(lib_norm[n]["path"]), row), "reuse:norm"
    # 3. shared analysis-instance rows
    if n in SHARED:
        return [SHARED[n]], "shared"
    # 4. content inference
    name = b.camel(it)
    if not name:
        return None, "no-name"
    # The analysis-tier half hangs off prov:wasGeneratedBy, matching _dataset_counterpart: the value
    # records what THIS session used, which is what the provenance activity denotes. A bare
    # `$Dataset.schema:additionalProperty[…]` is not a grammar family — normalization does not
    # rescue it either — so inferring one produced rows no emitter could consume, silently dropping
    # the analysis-tier half of every dual-homed parameter.
    _ds_param = lambda i: f"$Dataset.prov:wasGeneratedBy.schema:additionalProperty[schema:name='{i}'].schema:value"
    if P == "Advanced":
        if (P, A) in DUAL_HOMED:  # dual-home: protocol default + per-dataset value
            return ([f"$MethodDefinition.schema:additionalProperty[schema:name='{it}'].schema:defaultValue",
                     _ds_param(it)], "infer:param-dual")
        # Read-Only / N/A analysis -> read-only protocol value in the TAPP only
        return [f"$MethodDefinition.schema:additionalProperty[schema:name='{it}'].schema:value"], "infer:param"
    if P == "Basic":
        # Matrix: Basic/Editable -> '{propertyName}Default' required in the TAPP, plus the
        # per-analysis value in the detail. Basic/Read-Only stays a single bare ada: property.
        if (P, A) in DUAL_HOMED:
            return ([f"$MethodDefinition.ada:{name}Default", _ds_param(it)],
                    "infer:direct-ada-dual")
        return [f"$MethodDefinition.ada:{name}"], "infer:direct-ada"
    # N/A protocol tier = analysis-instance we couldn't map -> flag
    return None, "analysis-instance (needs mapping)"


def _base(row):
    kb = (row.get("kb") or "").strip()
    return {"Metadata Item": row["item"], "Protocol Tier": row["P"],
            "Analysis Tier": row["A"], "Data Type": row["dt"],
            "Key by": "" if kb.lower() in ("", "(none)") else kb}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    dry = "--dry-run" in sys.argv
    if not args:
        print("usage: bootstrap_schemapaths.py <workbook.xlsx> [--dry-run] [--reseed] [--reseed-all]\n"
              "  (default)     keep every existing row; infer only NEW workbook items\n"
              "  --reseed      re-infer everything EXCEPT Source=authored rows\n"
              "  --reseed-all  drop ALL existing rows and re-infer (destroys hand modelling)")
        return 1
    wb = args[0] if os.path.isabs(args[0]) else os.path.join(ROOT, args[0])
    # The reference library is optional: when it is absent, rows fall through to the Keyed By routing
    # and content inference (identity/instrument reuse is simply unavailable).
    lib = schemapath_io.load_spec(LIB_SPEC) if os.path.exists(LIB_SPEC) else {}
    lib_norm = {_norm(k): v for k, v in lib.items()}
    # legacy overrides sidecar is folded in on first seed (rows become Source=authored); optional
    sc_path = os.path.splitext(wb)[0] + ".overrides.json"
    sidecar = json.load(open(sc_path, encoding="utf-8")) if os.path.exists(sc_path) else {}
    rows = load_rows(wb)
    out_csv = schemapath_io.csv_path(wb)
    reseed = "--reseed" in sys.argv     # re-infer, but still keep Source=authored rows
    # By default PRESERVE every existing row verbatim (keyed by Metadata Item) so hand edits survive
    # a re-seed regardless of their Source; only NEW workbook items are inferred.
    #
    # --reseed re-infers everything EXCEPT rows marked Source=authored. It used to drop the file
    # wholesale, which silently destroyed authored modelling: a reseed of SEM-FIBSEM flattened
    # 21 authored paths — the whole schema:instrument[...] tree and the ionMilling /
    # samplePreparation step nesting — into bare ada: properties. `authored` was only ever a
    # provenance label; nothing read it back, so the protection it implies did not exist. Now it
    # does, which is what makes --reseed usable for picking up generator improvements without
    # discarding hand modelling. Use --reseed-all for the old drop-everything behaviour.
    reseed_all = "--reseed-all" in sys.argv
    existing = schemapath_io.read(out_csv) if (os.path.exists(out_csv) and not reseed_all) else []
    if reseed:
        existing = [r for r in existing if (r.get("Source") or "").strip() == "authored"]
    keep = {}
    for r in existing:
        keep.setdefault((r.get("Metadata Item") or "").strip(), []).append(r)
    out_rows, flagged, sources = [], [], {}
    for row in rows:
        it = row["item"]
        if it in keep:
            kp = keyed_path(row)
            if kp:
                # the workbook Keyed By is authoritative for template families: re-route this row to
                # its canonical path (overriding whatever the sidecar had), preserving Scope. Rows
                # with no structured Keyed By keep their existing paths verbatim, so hand-modelled
                # instrument / step nesting survives.
                paths, _src = kp
                scope = (keep[it][0].get("Scope") or "") if keep[it] else ""
                for p in paths:
                    c = norm.mechanical(norm.preclean(p))
                    spp.parse(c)
                    out_rows.append({**_base(row), "Schema Path": c, "Source": "keyed", "Scope": scope, "Notes": ""})
                sources["keyed"] = sources.get("keyed", 0) + 1
            else:
                for r in keep[it]:                      # keep the existing paths; refresh context columns
                    out_rows.append({**r, **_base(row)})
                sources["kept"] = sources.get("kept", 0) + 1
            continue
        paths, src = infer(row, lib, lib_norm, sidecar)
        canon = []
        if paths:
            try:
                canon = [norm.mechanical(norm.preclean(p)) for p in paths]
                for c in canon:
                    spp.parse(c)
            except spp.SchemaPathError as e:
                canon, src = [], f"parse-fail: {e}"
        if not canon:
            out_rows.append({**_base(row), "Schema Path": "", "Source": "flagged", "Notes": src})
            flagged.append((row["item"], row["P"], row["A"], src)); continue
        source = "authored" if src.startswith("sidecar") else "inferred"
        for c in canon:
            out_rows.append({**_base(row), "Schema Path": c, "Source": source, "Notes": ""})
        sources[source] = sources.get(source, 0) + 1
    # kept items no longer present in the workbook are retained but noted
    wb_items = {r["item"] for r in rows}
    for it, rs in keep.items():
        if it not in wb_items:
            for r in rs:
                out_rows.append({**r, "Notes": ((r.get("Notes") or "") + " [not in current workbook]").strip()})
    if not dry:
        schemapath_io.write(out_csv, out_rows)
    n_items = len({r["Metadata Item"] for r in out_rows if r.get("Schema Path")})
    print(f"{os.path.basename(wb)}: {n_items}/{len(rows)} placed, {len(flagged)} flagged"
          + ("" if dry else f"  -> {os.path.relpath(out_csv, ROOT)}"))
    print("  by source:", ", ".join(f"{k}={v}" for k, v in sorted(sources.items())))
    if flagged:
        print(f"\n  FLAGGED ({len(flagged)}) — author the schema path in the CSV (Source=authored):")
        for it, P, A, why in flagged:
            print(f"    [{P or '-':9}|{A or '-':9}] {it}   <- {why}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
