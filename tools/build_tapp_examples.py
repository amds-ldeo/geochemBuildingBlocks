#!/usr/bin/env python
"""Generic publication-derived example builder for tier-column TAPPs.

For a given <tappName>, reads the publication columns of its workbook (everything
after the 'Literature Assessment' separator) and emits one example TAPP instance per
publication, using the same routing as tools/build_tapp.py so the fields match the
generated schema exactly. Identity fields are placed by `schema path`; Basic props,
Advanced parameters (editable -> PropertyValueSpecification, read-only ->
PropertyValue), analyticalMode (list), and the analyteTemplate are populated from the
per-publication cell values.

Usage:  python tools/build_tapp_examples.py <tappName>
Run after tools/build_tapp.py <tappName>.
"""
import glob, json, os, re, sys
import openpyxl

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build_tapp as bt  # noqa: E402
import schemapath_io  # noqa: E402
import schema_path_example_emitter as ex  # noqa: E402  (shared nested path interpreter)
import schema_path_emitter as e  # noqa: E402  (KEYED_TABLES: the one home for the keyed domains)

# schema.org-typed marker the instrument BB requires every instrument to carry -- the Wikidata
# entity IRI, which is also the CDIF kind term. One definition, in the shared emitter.
WIKIDATA_INSTRUMENT = ex.WIKIDATA_INSTRUMENT

# "ex" belongs here because these examples USE it: the root @id is ex:<tapp>-<code> and the
# instrument ids are ex:instrument/<Token>. An undeclared prefix is not a CURIE, so the JSON-LD
# uplift drops the term rather than expanding it and the identifiers never reach the RDF the
# SHACL shapes see. https://example.org/ matches what the examples that already declare it use.
# NOTE: this is the fourth copy of the prefix table in tools/ (see _tapp_lib._ADA_CONTEXT,
# schema_path_example_emitter._CTX, build_module_bb.PREFIX_IRI) -- one fact, several homes,
# which is how 537 examples ended up missing this one. Worth consolidating.
CTX = {"schema": "http://schema.org/", "ada": "https://ada.astromat.org/metadata/",
       "ex": "https://example.org/",
       "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/", "bios": "https://bioschemas.org/", "prov": "http://www.w3.org/ns/prov#"}
SUP = {"⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4", "⁵": "5",
       "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9"}


# The two @type members $defs/WorkflowStep requires of every workflow step.
# schema:Action carries the schema.org process semantics; schema:HowToStep is what schema.org
# expects of a schema:step value on a schema:HowTo, and the base cdifProvActivity requires it too.
# Emitting without it left these steps invalid against the plain schema.org reading and against
# the base -- 565 examples carried cdi:Activity + schema:Action and 15 carried HowToStep alone,
# depending on which side emitted them. cdi:Activity was the third member until 2026-11-11, when it
# was dropped from TAPPs and steps alike (no step carries a DDI-CDI process property). Named once
# because it was written out at three separate sites, which is how they came to disagree.
STEP_TYPE = ["schema:Action", "schema:HowToStep"]

def norm(v):
    return " ".join(str(v).split()) if v is not None else ""


def meaningful(v):
    return bt.meaningful(v)


def cell(v):
    """A publication cell value, citations stripped, or None if not meaningful."""
    s = re.sub(r"\s*\[P[^\]]*\]", "", norm(v)).strip()
    return s if bt.meaningful(s) else None


def short_code(header, idx):
    """`Author+Year` from a publication column header, else the positional code.

    Anchored to the FIRST pipe- or newline-delimited segment, which is the citation. Unanchored,
    re.search scanned the whole header and, whenever the author failed to match, happily matched an
    instrument model from a later segment: three EPMA columns were named JEOL8200-2, JEOL8530 and
    JEOL8530-2 after the microprobe rather than the paper.

    The separator is [\\s+,]* rather than \\s* because EPMA writes `Ma+2015` and `McCoy+2025_SI`,
    where the `+` sat between author and year and stopped the author matching at all. EPMA is the
    only one of the sixteen that uses that form; SEM's `Garvie et al. 2008` matched either way.
    """
    pat = r"([A-Z][A-Za-z]+)[\s+,]*(?:et al\.?)?[\s+,]*\(?(\d{4})"
    # Citation segment FIRST, then the whole header. Anchoring alone cost 12 techniques an
    # example: where the first segment carries no author the code fell through to P{idx}, and
    # for column 0 that is "P0" -- the reserved synthetic code -- so the de-dup loop dropped
    # one of the pair. DSC, GC-C-IRMS, GCMS, ICPOES, LCMS, QRIS, RAMAN, SEM-CL, SVRUEC, VNMIR,
    # XANES and XRD each went from two tapp examples to one. Falling back to the unanchored
    # scan keeps their existing instrument-derived names, so only the headers the anchored
    # search actually matches change.
    m = re.search(pat, re.split(r"[|\n]", header)[0]) or re.search(pat, header)
    return (m.group(1) + m.group(2)) if m else f"P{idx}"


def parse_analytes(v):
    """Comma/pipe-delimited analyte list -> normalised isotope strings (³¹P -> 31P)."""
    toks = re.findall(r"([⁰¹²³⁴-⁹\d]{1,3})\s*([A-Z][a-z]?)", re.sub(r"\s*\[P[^\]]*\]", "", v))
    out, seen = [], set()
    for mass, el in toks:
        iso = "".join(SUP.get(c, c) for c in mass) + el
        if iso not in seen:
            seen.add(iso); out.append(iso)
    if out:
        return out
    return [a.strip() for a in re.split(r"[;,|]", v) if a.strip()]


def technique_code(v, allowed):
    """The controlled technique code inside a publication cell.

    Cells qualify the code with prose the enum cannot carry — "LA-ICP-MS (193 nm excimer laser +
    ICP-MS; top-level technique)", "LA-ICP-MS (same as silicate protocol)". The code is the leading
    token; the qualification stays in schema:name, which is free text. Longest match first so
    LA-MC-ICP-MS is not shortened to LA-ICP-MS by a prefix test.
    """
    if not allowed or v in allowed:
        return v
    # "fs-"/"ns-"/"ps-" is the laser pulse width, not the mass analyser, and is recorded elsewhere
    s = re.sub(r"^(?:fs|ns|ps)-", "", v)
    if s in allowed:
        return s
    for cand in sorted(allowed, key=len, reverse=True):
        if s.startswith(cand):
            return cand
    # The release Technique list is the generic family (LA-ICP-MS); the analyser is already carried
    # by which TAPP this is. Drop the analyser token only if that yields a member — LA-MC-ICP-MS is
    # itself a member and must survive.
    generic = re.sub(r"^LA-(?:Q|SF|HR)-", "LA-", s)
    return generic if generic in allowed else s


def place_identity(inst, item, sp, v, allowed_techniques=()):
    """Place an inherited identity field's value into the JSON-LD envelope by schema path."""
    if "schema:measurementTechnique" in sp:
        # 1..* -> always a JSON array, per the repo-wide cardinality policy
        inst["schema:measurementTechnique"] = [{"@type": ["schema:DefinedTerm"],
                                                "schema:termCode": technique_code(v, allowed_techniques),
                                                "schema:name": v}]
    elif "prov:wasDerivedFrom" in sp:
        # Procedure Reference(s): the publication(s) the procedure was derived from, kept as a plain
        # string citation. Previously this row's sidecar path ended in a nested ...schema:target.schema:name,
        # which the greedy schema:name branch below grabbed for the TAPP's own name.
        inst["prov:wasDerivedFrom"] = v
    elif sp.strip() == "$MethodDefinition.schema:name":
        # The TAPP's own name (Procedure Name) is the ONLY row mapped to the top-level schema:name.
        # Match the exact top-level path: any nested ...schema:name (reference target, instrument
        # model, location) has its own branch and must not hijack the procedure name.
        inst["schema:name"] = v
    elif "schema:creator" in sp:
        inst["schema:creator"] = {"@type": ["schema:Person"], "schema:name": v}
    elif "schema:location" in sp and ("identifier" in sp.lower()):
        inst.setdefault("schema:location", {"@type": ["schema:Place"]})["schema:identifier"] = v
    elif "schema:location" in sp:
        loc = inst.setdefault("schema:location", {"@type": ["schema:Place"]})
        loc["schema:name"] = v
    elif "schema:datePublished" in sp:
        inst["schema:datePublished"] = v.split()[0]
    elif "schema:identifier" in sp:
        inst["schema:identifier"] = v
    elif "schema:funding" in sp:
        for f in [t.strip() for t in v.split("|") if t.strip()]:
            inst.setdefault("schema:funding", []).append(
                {"@type": ["schema:MonetaryGrant"], "schema:name": f})
    elif "schema:relatedLink" in sp:
        for u in [t.strip() for t in v.split("|") if t.strip()]:
            inst.setdefault("schema:relatedLink", []).append(
                {"@type": ["schema:CreativeWork"], "schema:url": u, "schema:name": "Protocol reference"})
    elif "schema:object" in sp:
        for m in [t.strip() for t in v.split("|") if t.strip()]:
            inst.setdefault("schema:object", []).append(
                {"@type": ["schema:DefinedTerm"], "schema:name": m})
    elif re.search(r"schema:instrument\[\s*ada:toolRole", sp):
        # a computational tool: a schema:instrument item of the software kind (until 2026-11-11 the
        # direct property bios:computationalTool). Tested BEFORE the instrument branch, which would
        # otherwise read it as an instrument with no type token.
        m = re.search(r"ada:toolRole\s*=\s*'([^']+)'", sp)
        role = m.group(1) if m else ("dataReduction" if "reduction" in item.lower() else "acquisition")
        for tool in [t.strip() for t in v.split("|") if t.strip()]:
            inst.setdefault("schema:instrument", []).append(
                {"@type": ["schema:SoftwareApplication"],
                 "schema:additionalType": [{"@id": ex.WIKIDATA_SOFTWARE}],
                 "schema:name": tool, "ada:toolRole": role})
    elif "schema:instrument" in sp:
        # 0..* -> array (upstream cdifProvActivity is array-only for schema:instrument). The overlay
        # selects instruments BY schema:additionalType — an LA-ICP-MS declares a "Laser Ablation
        # System" and an "ICPMS" separately — so the selector in the path decides which instrument a
        # row describes. Merging both manufacturer rows into one untyped instrument left the overlay's
        # `contains` unsatisfiable. additionalType also carries the Wikidata scientific-instrument
        # term the instrument BB requires of every instrument.
        m = re.search(r"schema:instrument\[\s*schema:additionalType\s*=\s*'([^']+)'", sp)
        token = m.group(1) if m else "nxs:base_classes/NXinstrument.html"
        # additionalType carries a URI-shaped value as a sealed reference
        # and a free label as a plain string -- the selector can name
        # either ('Laser Ablation System' is a label, not a term). The
        # token itself stays a string: _type_token() reads the first plain
        # string out of additionalType to derive the @id, and
        # a dict there would silently rewrite every instrument @id.
        addl = {"@id": token} if ":" in token else token
        arr = inst.setdefault("schema:instrument", [])
        cur = next((i for i in arr if addl in (i.get("schema:additionalType") or [])), None)
        if cur is None:
            # no @id here: identity is minted once, by ex.assign_instrument_ids, after the
            # document's own @id exists. Deriving one from `token` is what made the TYPE the
            # identity -- `ex:instrument/SEM` in 85 documents.
            cur = {"@type": ["schema:Product", "schema:Thing"],
                   "schema:additionalType": [addl, {"@id": WIKIDATA_INSTRUMENT}],
                   "schema:name": ""}
            arr.append(cur)
        cur["schema:name"] = (cur.get("schema:name", "") + " " + v).strip()
    # other inherited fields (sample prep, references already handled) are skipped


# schema paths that bind a schema:description to a specific computational tool instance, e.g.
# "$MethodDefinition.schema:instrument[ada:toolRole='dataReduction'].schema:name='3d image
# registration' schema:description" (before 2026-11-11, `bios:computationalTool[].schema:name=...`).
# route() classifies these as role=description and skips them; here we honour the instance binding.
_TOOL_DESC_RE = re.compile(r"schema:instrument\[\s*ada:toolRole[^\]]*\][.\s]*schema:name\s*=\s*'([^']*)'")


def tool_desc_selector(sp):
    """If sp binds a schema:description to a named computational tool, return that name; else None."""
    m = _TOOL_DESC_RE.search(sp)
    return m.group(1) if (m and "schema:description" in sp) else None


_INSTRUMENT_SEL = re.compile(r"schema:instrument\[\s*schema:additionalType\s*=\s*'([^']+)'")


_STEP_SEL = re.compile(r"schema:actionProcess\.schema:step\[\s*schema:name\s*=\s*'([^']+)'")


def place_parameter(inst, entry, sp):
    """Attach one parameter where its schema path puts it, not blindly at the TAPP root.

    An LA parameter is often scoped to a part rather than the procedure: ICP Tuning and Memory Effect
    Mitigation hang off the ICP-MS instrument, Laser Energy off the laser, Spike/Outlier Filtering and
    Signal Smoothing off the 'Data processing' workflow step. The root schema:additionalProperty is an
    anyOf enumerating only the parameters that genuinely live there, so root-placing a scoped
    parameter fails against every branch — this was the whole of the original 32-error report.
    Returns True when the parameter has been placed here.
    """
    if ".ada:targetSpeciesTemplate" in sp:
        return True          # an analyte-template column, emitted with the template, not as a parameter
    m = _INSTRUMENT_SEL.search(sp)
    if m:
        for i in inst.get("schema:instrument", []):
            if m.group(1) in (i.get("schema:additionalType") or []):
                i.setdefault("schema:additionalProperty", []).append(entry)
                return True
        return True          # selector declared but instrument absent: drop rather than misplace
    m = _STEP_SEL.search(sp)
    if m:
        proc = inst.setdefault(
            "schema:actionProcess",
            # CDIF's cdifProvActivity SHACL requires schema:name on any
            # schema:HowTo (sh:targetClass schema:HowTo, minCount 1). The JSON
            # Schema does not, so no fill pass supplied it and 230 generated
            # HowTo nodes shipped without one. Safe as a sentinel here because
            # NOTHING keys a discriminator on a HowTo's own name: 0 of 3268
            # schema:name discriminators in the repo, against 131 that key on a
            # STEP name, where a sentinel would mint a second, separate step.
            {"@type": ["schema:HowTo"], "schema:name": SENTINEL_TEXT,
             "schema:step": []})
        steps = proc.setdefault("schema:step", [])
        step = next((s for s in steps if s.get("schema:name") == m.group(1)), None)
        if step is None:
            # $defs/WorkflowStep requires both STEP_TYPE members and schema:position: a
            # step is an ordered activity AND a schema.org HowToStep, not one or the other.
            step = {"@type": list(STEP_TYPE), "schema:name": m.group(1),
                    "schema:additionalType": ["bios:LabProcess"],
                    "schema:position": len(steps) + 1}
            steps.append(step)
        step.setdefault("schema:additionalProperty", []).append(entry)
        return True
    return False


def structural_paths(sp_by_item):
    """sp_by_item PLUS the paths the composed modules own, for the three ensure_* helpers below.

    A module-covered row is blanked in the technique sidecar — the module owns the placement — so
    sp_by_item cannot see the workflow step, instrument or component the module's $def still
    asserts a `contains` for. EPMA is the case that surfaced it: `Sample Preparation Method` moved
    into Module_Core in the 2026-09 delivery, the technique row went blank, and every EPMA example
    stopped declaring the `Sample preparation` step the composed schema requires.

    Deliberately SEPARATE from sp_by_item rather than merged into it: identity placement,
    inherited_items and the analyte row all read sp_by_item and must keep seeing only what the
    technique itself places. This union is structural — which containers must exist — and nothing
    else.
    """
    import module_composition as mc
    out = dict(sp_by_item)
    try:
        refs, _ = mc.plan(bt.XLSX)
    except Exception:
        return out
    for name, _defs in refs:
        side = os.path.join(ROOT, "docs", "modules", f"Module_{name}.schemapaths.csv")
        if not os.path.exists(side):
            continue
        for row in schemapath_io.read(side):
            it = (row.get("Metadata Item") or "").strip()
            sp = (row.get("Schema Path") or "").strip()
            if it and sp and not out.get(it):
                out[it] = sp
    return out


def ensure_required_steps(inst, sp_by_item):
    """Declare every workflow step the sidecar selects on, in workbook order.

    Same reason as ensure_required_instruments: the overlay asserts `contains` a step of each name,
    which an absent step cannot satisfy, so a publication reporting no parameter for (say) sample
    preparation still has to declare the step. Order follows the procedure, not the alphabet.
    """
    wanted = [m for sp in sp_by_item.values() for m in _STEP_SEL.findall(sp or "")]
    if not wanted:
        return
    order = ["Sample preparation", "Data acquisition", "Data processing"]
    uniq = sorted(set(wanted), key=lambda s: (order.index(s) if s in order else len(order), s))
    proc = inst.setdefault(
        "schema:actionProcess",
        # CDIF's cdifProvActivity SHACL requires schema:name on any
        # schema:HowTo (sh:targetClass schema:HowTo, minCount 1). The JSON
        # Schema does not, so no fill pass supplied it and 230 generated
        # HowTo nodes shipped without one. Safe as a sentinel here because
        # NOTHING keys a discriminator on a HowTo's own name: 0 of 3268
        # schema:name discriminators in the repo, against 131 that key on a
        # STEP name, where a sentinel would mint a second, separate step.
        {"@type": ["schema:HowTo"], "schema:name": SENTINEL_TEXT,
         "schema:step": []})
    steps = proc.setdefault("schema:step", [])
    for name in uniq:
        st = next((s for s in steps if s.get("schema:name") == name), None)
        if st is None:
            # the overlay pins each step's kind on additionalType (Sample preparation is a
            # bios:LabProcess); a step declared without it cannot satisfy the contains
            steps.append({"@type": list(STEP_TYPE), "schema:name": name,
                          "schema:additionalType": ["bios:LabProcess"], "schema:position": 0})
        else:
            # a step the path interpreter already built (from a step-scoped parameter) carries its
            # name and parameters but not the structural @type/additionalType the contains demands
            st.setdefault("@type", list(STEP_TYPE))
            at = st.setdefault("schema:additionalType", [])
            if "bios:LabProcess" not in at:
                at.append("bios:LabProcess")
    steps.sort(key=lambda s: (uniq.index(s["schema:name"]) if s.get("schema:name") in uniq else 99))
    for i, s in enumerate(steps, 1):
        s["schema:position"] = i


_HASPART_SEL = re.compile(r"schema:instrument\[\s*schema:additionalType\s*=\s*'([^']+)'\s*\]"
                          r"\.schema:hasPart\[\s*schema:additionalType\s*=\s*'([^']+)'")


_TEMPLATE_COLS = {cfg["template"]: ckey for ckey, cfg in e.KEYED_TABLES.items()}


def populate_template_columns(inst, tapp_res):
    """A keyed-table template requires its columns array, and the columns are the schema-side column
    DEFINITIONS (an identifier column plus the technique's own columns). The path interpreter leaves
    them out (they carry no per-publication value), so instantiate each column def from the resolved
    schema (const -> its value) and fill the template's required columns array."""
    if not isinstance(tapp_res, dict):
        return
    defs = tapp_res.get("$defs", {})

    def resolve(node):
        seen = 0
        while isinstance(node, dict) and isinstance(node.get("$ref"), str) and "#/$defs/" in node["$ref"] and seen < 8:
            node = defs.get(node["$ref"].split("#/$defs/")[1], {}); seen += 1
        return node

    # The columns constraint is split across the resolved schema: the base carries the required
    # identifier column as `contains` (inlined, not a named $def), the overlay carries the technique
    # columns as items.anyOf. Accumulate BOTH across every occurrence of the columns property.
    #
    # `contains` is a LIST, not one schema, and it is collected from the columns property AND from
    # its allOf members. A CROSS-PRODUCT key needs two key columns -- a calibration assignment is a
    # (target material, target species) pair -- and JSON Schema allows only ONE `contains` per
    # schema, so the base states the second under allOf. Reading sub["contains"] alone found NONE of
    # them there, and the columns array would then be built without either key column while the base
    # requires both: every generated example of that technique would fail its own schema. Keeping a
    # single-contains table working is the same code path with a one-element list.
    found = {}   # columns-key -> {"contains": [schema, ...], "branches": [schema, ...]}

    def walk(n):
        if isinstance(n, dict):
            for ckey in set(_TEMPLATE_COLS.values()):
                sub = (n.get("properties") or {}).get(ckey)
                if isinstance(sub, dict):
                    f = found.setdefault(ckey, {"contains": [], "branches": []})
                    for _src in [sub] + [m for m in (sub.get("allOf") or []) if isinstance(m, dict)]:
                        _c = _src.get("contains")
                        if isinstance(_c, dict) and _c not in f["contains"]:
                            f["contains"].append(_c)
                    items = sub.get("items") or {}
                    f["branches"].extend(items.get("anyOf") or ([items] if items else []))
            for v in n.values():
                walk(v)
        elif isinstance(n, list):
            for v in n:
                walk(v)
    walk(tapp_res)
    for tkey, ckey in _TEMPLATE_COLS.items():
        tpl = inst.get(tkey)
        f = found.get(ckey)
        if not f:
            continue
        # CREATE the template when the technique's schema declares columns for it but the instance
        # has none. The path interpreter only creates a keyed template when a sidecar row lands on
        # its ROW array, and a domain whose rows are a CROSS-PRODUCT of two other tables has no such
        # row to land: ada:calibrationAssignmentTemplate's rows are (target material, target
        # species) pairs, derived from the two tables that define those, so no workbook item defines
        # them. The table was therefore absent from every generated example while the schema defined
        # it -- and re-pathing `Calibration Standard` onto it took the column OUT of
        # ada:targetMaterialColumns and put it nowhere, losing its @id and default value from 74
        # examples with every example still passing, because a smaller instance is a more
        # permissively valid one.
        #
        # Gated on f["branches"], the TECHNIQUE's own column defs, not on the base's `contains`
        # alone: a TAPP that declares no columns for a domain must not be given an empty table
        # asserting it has one. And gated on the domain's `rows_derived` flag, because only a
        # cross-product domain lacks a row source: without that second gate this created a template
        # for every domain whose columns a technique declares, adding 7,168 paths across six
        # templates and 240 examples -- a corpus-wide expansion of what every example asserts, which
        # is a separate change from adding one table and needs its own review.
        if tpl is None and f["branches"] and e.KEYED_TABLES.get(ckey, {}).get("rows_derived"):
            tpl = inst[tkey] = {}
        if not (isinstance(tpl, dict) and ckey not in tpl):
            continue
        built, seen = [], set()
        for br in f["contains"] + f["branches"]:
            rb = resolve(br)
            if not (isinstance(rb, dict) and (rb.get("properties") or rb.get("allOf"))):
                continue
            obj = ex.instance_from_def(rb)
            _add_pinned_type(obj, rb, resolve)
            if not isinstance(obj, dict):
                continue                 # a non-object branch (bare string item) — not a column def
            _sentinel_scaffold_default(obj, rb)
            vn = obj.get("schema:valueName")
            if vn in seen:
                continue
            seen.add(vn)
            built.append(obj)
        if built:
            tpl[ckey] = built


def _add_pinned_type(col, branch, resolve=lambda n: n):
    """Carry the column's pinned @type onto a column this builder instantiated.

    A keyed-table column is ALWAYS a schema:PropertyValueSpecification on the procedure side, so the
    @type is structural identity, not an optional field. instance_from_def drops it twice over: it
    merges only ONE level of allOf, and KeyedTableColumn sits behind a NESTED one, so @type never
    reaches the merged properties; and `keys = req or list(props)` instantiates only the REQUIRED
    keys once any are present, which @type is not.

    The omission is older than the table that exposed it. Columns reaching an example through the
    PATH INTERPRETER carry @type because the sidecar row's own emitted def pins it, while columns
    this function builds from the base's `contains` never did -- 97 ada:reportedPropertyColumns
    entries sat in that state, and nothing failed, because @type is not required there. It only
    became visible when re-pathing `Calibration Standard` off ada:targetMaterialColumns[] left 57
    target-material tables with no sidecar-driven column at all, so this builder produced the key
    column instead of the interpreter and the @type those 57 used to carry disappeared.

    Read the pin out of the schema rather than hardcoding the class name, so a column whose @type is
    pinned to something else gets that instead of a wrong constant. `resolve` must be the caller's
    $defs resolver: the pin is reached through allOf -> allOf -> $ref KeyedTableColumn, and a $ref
    member carries no properties of its own, so a search that does not resolve finds nothing and
    silently adds no @type at all -- which is the same quiet no-op this function exists to fix.
    """
    if not isinstance(col, dict) or "@type" in col:
        return
    def pinned(node, depth=0):
        node = resolve(node)
        if not isinstance(node, dict) or depth > 6:
            return None
        t = (node.get("properties") or {}).get("@type")
        if isinstance(t, dict):
            if isinstance(t.get("const"), list):
                return list(t["const"])
            c = (t.get("contains") or {}).get("const")
            if isinstance(c, str):
                return [c]
        for m in (node.get("allOf") or []):
            got = pinned(m, depth + 1)
            if got:
                return got
        return None
    got = pinned(branch)
    if got:
        col["@type"] = got


def _sentinel_scaffold_default(col, branch):
    """Replace instance_from_def's scaffold NUMBER with the transcription sentinel.

    instance_from_def is a pure schema SAMPLER, and the two halves of it disagree about absence: its
    text branch returns the "no value available" sentinel, which every vocabulary filter catches,
    while its numeric branch returns a literal 1. So a column with no publication value arrived
    carrying 1 -- and 1 is a plausible Beam Current in nA, so no consumer can tell it from a
    measurement. Barnes+2025 actually used 10 nA; the stored definition said 1.

    _channel_value already gets this right one function below, writing -9999 for a numeric channel
    with no publication value and calling it "the transcription sentinel, not a fake placeholder".
    The column path never had the equivalent. Measured before this fix, over the generated examples:
    162 keyed-table column defaults were a bare 1 -- backgroundCountingTime 56, peakCountingTime 56,
    dwellTimePerMass 33, beamCurrent 17 -- and NOT ONE was -9999, so the convention never reached
    this path at all.

    Gated on the SCHEMA, not on the value: a column that legitimately pins its default with const or
    enum keeps whatever instance_from_def read off that pin. Measured across all 61 techniques, no
    keyed-table column pins one today, so the guard protects a future one rather than a present one
    -- which is exactly why it tests the branch instead of testing whether the value happens to be 1.

    A unit-bearing column whose default is an OBJECT (quantitative_placeholder's shape) is left
    alone: its value is a dict, not a number, so it never reaches the assignment. -9999 would be the
    wrong repair there, since the object has its own required unitText.
    """
    vk = ("schema:defaultValue" if "schema:defaultValue" in col
          else ("schema:value" if "schema:value" in col else None))
    if vk is None or col.get("ada:dataType") not in ("number", "integer"):
        return
    for src in [branch] + list(branch.get("allOf") or []):
        if not isinstance(src, dict):
            continue
        leaf = (src.get("properties") or {}).get(vk)
        if not isinstance(leaf, dict):
            continue
        for node in [leaf] + [b for b in (leaf.get("anyOf") or []) if isinstance(b, dict)]:
            if "const" in node or "enum" in node:
                return                       # the schema pins it; the sampled value IS the pin
    if isinstance(col[vk], (int, float)) and not isinstance(col[vk], bool):
        col[vk] = SENTINEL_NUMERIC


def _channel_value(col, raw):
    """Set the value of one channel column from its publication cell, with two special cases the
    channels need: a numeric column reported as "<number> <unit> <prose>" (Integration Time) splits
    into schema:value/unitText/description; a delimited free-text column (Interfering Species) splits
    on ';' into a list. The value key is schema:value (PropertyValue) or schema:defaultValue (Spec)."""
    vk = "schema:value" if "schema:value" in col else ("schema:defaultValue" if "schema:defaultValue" in col else None)
    if vk is None:
        return
    if not raw:
        # no publication value for this channel -> the transcription sentinel, not a fake placeholder
        col[vk] = -9999 if col.get("ada:dataType") in ("number", "integer") else "missing"
        return
    if col.get("schema:name") == "Interfering Species":
        # the one column whose value is a discrete delimited list (isotope interference pairs);
        # the schema admits a literal-or-list here (the deliberate channel-value exception).
        parts = [p.strip() for p in raw.split(";") if p.strip()]
        col[vk] = parts if len(parts) > 1 else raw
        return
    num, desc = ex.numify(raw, col.get("ada:dataType"))
    col[vk] = num
    if desc:                               # a number reported with prose -> keep the full text
        col["schema:description"] = desc


def populate_collector_config(inst, tapp_res, values=None):
    """Populate ada:collectorConfiguration.ada:monitoredPropertyColumns on the ICP-MS Collector component.

    Unlike the analyte table (a top-level template), an MC-ICP-MS defines its channels as columns of
    a collectorConfiguration that hangs off instrument[ICPMS].hasPart[Collector]; each channel row is
    a PropertyValue/PropertyValueSpecification column def whose identity is the row label. The schema
    pins those columns via channelColumns.allOf[].contains, so instantiate each, fill its value from
    the matching publication cell, and attach them to the Collector.
    """
    values = values or {}
    if not isinstance(tapp_res, dict):
        return
    defs = tapp_res.get("$defs", {})

    def resolve(node):
        seen = 0
        while isinstance(node, dict) and isinstance(node.get("$ref"), str) and "#/$defs/" in node["$ref"] and seen < 8:
            node = defs.get(node["$ref"].split("#/$defs/")[1], {}); seen += 1
        return node

    sch = None
    def find(n):
        nonlocal sch
        if isinstance(n, dict):
            cc = (n.get("properties") or {}).get("ada:collectorConfiguration")
            if isinstance(cc, dict) and sch is None and cc.get("type") == "array":
                sch = cc            # collectorConfiguration IS the channel-column array schema
            for v in n.values():
                find(v)
        elif isinstance(n, list):
            for v in n:
                find(v)
    find(tapp_res)
    if not sch:
        return
    branches = [a["contains"] for a in (sch.get("allOf") or [])
                if isinstance(a, dict) and isinstance(a.get("contains"), dict)]
    branches += (sch.get("items") or {}).get("anyOf") or []
    built, seen = [], set()
    for br in branches:
        rb = resolve(br)
        if not (isinstance(rb, dict) and (rb.get("properties") or rb.get("allOf"))):
            continue
        obj = ex.instance_from_def(rb)
        if not isinstance(obj, dict):
            continue
        key = obj.get("schema:valueName") or obj.get("schema:name")
        if key in seen:
            continue
        seen.add(key)
        _channel_value(obj, values.get(obj.get("schema:name")))
        built.append(obj)
    if not built:
        return
    for insn in inst.get("schema:instrument", []) or []:
        for part in (insn.get("schema:hasPart", []) or []):
            if isinstance(part, dict) and "Collector" in (part.get("schema:additionalType") or []):
                part["ada:collectorConfiguration"] = built   # the array of channel columns, directly


def populate_reported_properties(inst, tapp_res, values):
    """Build schema:variableMeasured ONLY when the procedure enumerates 'Reported Variables and
    Units'. Each reported property becomes the PropertyValueSpecification / PropertyValue the overlay
    defines, its value taken from the matching publication cell. When the field is empty (Zhang), the
    property is left off schema:variableMeasured and its value stays on its workflow step (the
    interpreter used the non-'reported property' path instead)."""
    if not values.get("Reported Variables and Units") or not isinstance(tapp_res, dict):
        return
    defs = tapp_res.get("$defs", {})

    def resolve(node):
        seen = 0
        while isinstance(node, dict) and isinstance(node.get("$ref"), str) and "#/$defs/" in node["$ref"] and seen < 8:
            node = defs.get(node["$ref"].split("#/$defs/")[1], {}); seen += 1
        return node

    sch = None
    def find(n):
        nonlocal sch
        if isinstance(n, dict):
            vm = (n.get("properties") or {}).get("schema:variableMeasured")
            # the technique OVERLAY copy carries generated column defs (items.anyOf / allOf-contains);
            # the permissive base copy does not — pick the overlay.
            if isinstance(vm, dict) and sch is None and (
                    (vm.get("items") or {}).get("anyOf") or vm.get("allOf")):
                sch = vm
            for v in n.values():
                find(v)
        elif isinstance(n, list):
            for v in n:
                find(v)
    find(tapp_res)
    if not sch:
        return
    branches = [a["contains"] for a in (sch.get("allOf") or [])
                if isinstance(a, dict) and isinstance(a.get("contains"), dict)]
    branches += (sch.get("items") or {}).get("anyOf") or []
    built, seen = [], set()
    for br in branches:
        rb = resolve(br)
        if not (isinstance(rb, dict) and (rb.get("properties") or rb.get("allOf"))):
            continue
        obj = ex.instance_from_def(rb)
        if not isinstance(obj, dict):
            continue
        key = obj.get("schema:name")
        if key in seen:
            continue
        seen.add(key)
        raw = values.get(key)
        vk = "schema:value" if "schema:value" in obj else ("schema:defaultValue" if "schema:defaultValue" in obj else None)
        if vk and raw:
            num, desc = ex.numify(raw, obj.get("ada:dataType"))
            obj[vk] = num
            if desc:
                obj["schema:description"] = desc
        built.append(obj)
    if built:
        inst["schema:variableMeasured"] = built


def type_instrument_tree(inst):
    """Normalise the instrument tree. Delegates to the ONE shared implementation.

    This used to carry its own copy of the rules, and the synthetic-example builder carried another.
    They drifted: the other supplied @id but typed components ["schema:Thing"] alone, which failed
    the component branch requiring schema:Product, and every ICP-MS detail -P0 example broke. One
    rule, one place.
    """
    ex.normalize_instrument_tree(inst)


def ensure_required_hasparts(inst, sp_by_item):
    """Declare every instrument sub-component the overlay selects on, even when unreported.

    An instrument's hasPart is `contains`-constrained the same way the top-level instrument array is
    — a Basic parameter scoped to (say) the ICP-MS Collector requires the ICP-MS to CONTAIN a
    Collector component. When the publication reports no value for that component it is never built,
    so the contains fails; declare it with the sentinel name, mirroring ensure_required_instruments.
    """
    pairs = {(m.group(1), m.group(2)) for sp in sp_by_item.values()
             for m in _HASPART_SEL.finditer(sp or "")}
    if not pairs:
        return
    for host, comp in sorted(pairs):
        ins = next((i for i in inst.get("schema:instrument", [])
                    if host in (i.get("schema:additionalType") or [])), None)
        if ins is None:
            continue
        parts = ins.setdefault("schema:hasPart", [])
        if not any(comp in (p.get("schema:additionalType") or []) for p in parts):
            parts.append({"@type": ["schema:Product", "schema:Thing"],
                          "schema:additionalType": [comp, {"@id": WIKIDATA_INSTRUMENT}],
                          "schema:name": "missing"})


def ensure_required_instruments(inst, sp_by_item):
    """Declare every instrument the overlay selects on, even when no publication names it.

    The technique overlay asserts `contains` an instrument of each selected additionalType — an
    LA-ICP-MS must record both a laser ablation system and an ICP-MS. `contains` cannot be satisfied
    by an absent entry, so a publication that names only one of the two failed. The instrument is
    declared with the sentinel name, which says the source did not state the make and model rather
    than inventing one.
    """
    wanted = {m for sp in sp_by_item.values() for m in _INSTRUMENT_SEL.findall(sp or "")}
    if not wanted:
        return
    arr = inst.setdefault("schema:instrument", [])
    for token in sorted(wanted):
        if not any(token in (i.get("schema:additionalType") or []) for i in arr):
            arr.append({"@type": ["schema:Product", "schema:Thing"],
                        "schema:additionalType": [token, {"@id": WIKIDATA_INSTRUMENT}],
                        "schema:name": "missing"})


def place_tool_description(inst, item, selector, desc):
    """Attach an instance-bound description to the named computational tool -- a schema:instrument
    item of the software kind: set it on an existing tool whose schema:name matches the selector
    (or the row label), else add a data-reduction tool entry named for the row carrying it."""
    arr = inst.setdefault("schema:instrument", [])
    keys = {selector.strip().lower(), item.strip().lower()}
    for t in arr:
        if (ex.resource_kind(t) == "software"
                and str(t.get("schema:name", "")).strip().lower() in keys):
            t["schema:description"] = desc
            return
    arr.append({"@type": ["schema:SoftwareApplication"],
                "schema:additionalType": [{"@id": ex.WIKIDATA_SOFTWARE}], "schema:name": item,
                "ada:toolRole": "dataReduction", "schema:description": desc})


_REQ_CACHE = {}
JTYPE_BY_PROP = {}


def _required_scalar_props(tapp_dir):
    """(required, all) maps of ada:/schema: property -> composed subschema, from resolvedSchema.json.

    A field a composition module owns is deliberately absent from the technique's own overlay, so it
    never reaches route()'s tapp_prop and the coverage-based sentinel cannot see it — yet the
    composed schema still requires it. Reading requiredness back off the built schema catches those
    (ablationSpotDuration, ablationPitDepthRate, carrierGasFlowRate and friends: 6 of every LA
    example's missing properties). The second map covers optional fields too, because conform() and
    the sentinel both need a property's declared shape whether or not it is required.
    """
    if tapp_dir in _REQ_CACHE:
        return _REQ_CACHE[tapp_dir]
    path = os.path.join(tapp_dir, "resolvedSchema.json")
    req, props = set(), {}
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            doc = json.load(f)

        # Descend ONLY through composition keywords. Recursing into a property's own subschema
        # collects requiredness that belongs to a nested object — schema:geo, schema:latitude,
        # schema:termCode, ada:fieldScope — and hoists it to the TAPP root, which pollutes every
        # example with sentinels for properties the root never had. Requiredness is positional.
        COMPOSITION = ("allOf", "anyOf", "oneOf", "then", "else", "if")

        def walk(n):
            if isinstance(n, dict):
                for r in (n.get("required") or []):
                    if isinstance(r, str):
                        req.add(r)
                for k, v in (n.get("properties") or {}).items():
                    v = v if isinstance(v, dict) else {}
                    # First occurrence wins, EXCEPT that an enum beats no enum. The base branch
                    # for a property the overlay narrows comes first and carries only its type, so
                    # setdefault alone discarded the overlay's enum and left conform_enums with
                    # nothing to snap against.
                    if k not in props:
                        props[k] = v
                    elif _enum_of(v) and not _enum_of(props[k]):
                        props[k] = v
                for k in COMPOSITION:
                    walk(n.get(k))
            elif isinstance(n, list):
                for v in n:
                    walk(v)
        walk(doc)
    out = ({k: props.get(k, {}) for k in req if k.startswith(("ada:", "schema:"))},
           {k: v for k, v in props.items() if k.startswith(("ada:", "schema:"))})
    _REQ_CACHE[tapp_dir] = out
    return out


def prop_schema(tapp_dir, key):
    """The composed subschema for one property, required or not."""
    return _required_scalar_props(tapp_dir)[1].get(key) or {}


def conform(value, sub):
    """Wrap a scalar in a list where the schema declares an array.

    Cardinality 1..*/0..* is always a JSON array in this repo, and the release moved several
    free-text fields to that shape (elementalFractionationCorrection, calibrationStrategyPerTargetSpecies).
    The publication columns hold one prose value per field, so a transcribed value has to be lifted
    into the array rather than assigned straight through.
    """
    if isinstance(sub, dict) and sub.get("type") == "array" and not isinstance(value, list):
        return [value]
    return value


# Transcription sentinels. A publication that did not report a value is not the same as a lab
# omitting one, and `required` cannot tell them apart -- so the value says which it is rather than
# the property being absent.
#
# "missing" and -9999 are the library's existing convention and are kept: they are already in every
# shipped example, and changing them would rewrite files wholesale for no gain. SENTINEL_URI is new
# rather than a change -- the convention had no URI case, and a URI slot needs a resolvable nil
# rather than the bare word "missing", which in an @id position is a broken reference.
# JSON-LD structural keys are never sentinelled. "the @type of this node is missing" is not a
# transcription gap, and a scalar in @type breaks the array cardinality the base asserts -- which
# is exactly what put 'missing' into schema:manufacturer/@type and failed ten SEM/TEM examples.
# ex.fill_required_types already types nodes properly; leave them to it.
NEVER_SENTINEL = {"@type", "@id", "@context"}

# Arrays whose sentinel is an EMPTY array, never ["missing"]. The comment in sentinel_for defends
# ["missing"] in a scalar array as "a true statement -- this value was not reported", and for most
# properties it is. For these two it is not: the members ARE the statement, so a lone "missing"
# asserts a target species, or a monitored mass, actually called that -- and it validates, because
# the row shape admits any string. Measured 2026-09-29: three examples whose declaration could not
# be parsed carried ada:defaultTargetSpecies: ["missing"].
#
# The honest state is no rows plus ada:targetSpeciesDeclaration holding the statement verbatim,
# which is exactly what that field was added for. An empty array still satisfies `required`; where
# a schema genuinely demands members it says minItems, which sentinel_for still honours.
# Properties whose value is an ORDINAL -- derivable from where the member sits, never sentinelled.
# Kept beside NEVER_SENTINEL and EMPTY_ARRAY_SENTINEL because it is the same kind of statement:
# which properties the generic sentinel must not be allowed to answer.
ORDINAL_FROM_PATH = {"schema:position"}

# ada:defaultStandards was missing and belongs: all five are array-of-object with no minItems,
# the shape for which fabricating a member asserts that one EXISTS and then names it "missing".
# It is declared in 173 resolved schemas and instantiated in 0 examples today, so adding it
# changes nothing now and stops the set being accidentally four-of-five when a technique starts
# requiring it. (sentinel_for reaches the same answer from the schema; this list is for the fill
# sites where the subschema is not locally inspectable.)
EMPTY_ARRAY_SENTINEL = set(e.KEYED_ROW_ARRAYS)


# A text sentinel that NAMES the field it stands in for. "missing" alone says a value was not
# reported; "no value available: schema:description" also says which value, which is what a
# reader of a synthetic -P0 example needs -- 405 of its text sentinels sat on free-text properties
# where the bare word gave no clue what the slot was.
#
# The wording was "test value <property>" until 2026-10-10. It was accurate about the mechanism and
# wrong about the meaning: a reader of a PUBLISHED block saw "test value" and read the example as
# unfinished, when the field is required and genuinely has no source. Only the named prefix moved;
# the bare SENTINEL_TEXT cannot, because every generated enum admits exactly "missing".
#
# NOT used where the property carries an enum. tools/_tapp_lib.py:1408 appends exactly "missing"
# to every generated enum so the sentinel is a valid term, so an arbitrary string would fail the
# very schema the example demonstrates. Measured 2026-10-09: 82 occurrences sit on an
# enum-constrained property and 81 of those are schema:name -- the structural discriminator every
# `if {schema:name: {const: ...}}` branch keys on, where an invented name matches no branch and
# inherits none of its constraints. Those keep the bare word.
# Imported, not restated: _tapp_lib owns the sentinel vocabulary because five modules used to
# carry their own copy of this string and a consumer that misses a rename publishes the sentinel
# as a real term.
import _tapp_lib as _sent
SENTINEL_TEXT_PREFIX = _sent.SENTINEL_TEXT_PREFIX
# The OGC nil reason, from _tapp_lib -- the one home for it, shared with the schema:url
# gap-filler. It was `nil:missing`, a CURIE against a prefix NO CONTEXT DECLARES: zero of the 90
# context.jsonld files define `nil`, so it never expanded and stayed a bare string a JSON-LD
# processor may read as a relative IRI or drop. CLAUDE.md already prescribed the expanded form,
# and the concept's own definition in registry/vocab/componentType.json already called it an "OGC
# nil reason", so this finishes an intent rather than changing one.
SENTINEL_URI = _sent.SENTINEL_URL


def text_sentinel(name, sub=None, root=None):
    """The text sentinel for a property: named where that is safe, bare otherwise.

    One place decides it, because the rule has two halves that must not drift apart: a named
    sentinel is clearer, and it is INVALID wherever the schema pins the permitted terms --
    _tapp_lib.py:1408 appends exactly "missing" to every generated enum, so nothing else is an
    allowed value there.

    Without a name there is nothing to say, so the bare word stands. That is the case for every
    call that reaches sentinel_for with no property in hand.
    """
    if not name or constrains_terms(sub, root):
        return SENTINEL_TEXT
    return SENTINEL_TEXT_PREFIX + name


def constrains_terms(sub, root=None, depth=4):
    """True when a subschema pins permitted terms ANYWHERE, not only at its top level.

    sub.get("enum") is the wrong test and cost 89 failing examples: an enum is routinely nested
    inside an anyOf offering the scalar and the array form, as
      {"anyOf": [{"type": "string", "enum": [...]}, {"type": "array", "items": {"enum": [...]}}]}
    so the top-level lookup returns None and a named sentinel lands in a controlled slot. This is
    the same shape as the contains.anyOf discriminator fixed alongside it -- a constraint one level
    down from where the obvious lookup checks.
    """
    if not isinstance(sub, dict) or depth <= 0:
        return False
    if root is not None:
        sub = _deref(sub, root)
        if not isinstance(sub, dict):
            return False
    if isinstance(sub.get("enum"), list) or "const" in sub:
        return True
    for key in ("anyOf", "oneOf", "allOf"):
        for branch in (sub.get(key) or []):
            if constrains_terms(branch, root, depth - 1):
                return True
    if isinstance(sub.get("items"), dict):
        return constrains_terms(sub["items"], root, depth - 1)
    return False


def is_text_sentinel(v):
    """True for either text sentinel. A PREFIX test, not an equality test.

    Every consumer that recognised sentinels compared against the literal "missing"
    (build_ada_vocabulary.SENTINELS, _tapp_lib term filtering, check_step_names.SENTINELS, the
    enum snapping below). Naming the field makes the value per-property, so an equality test
    silently stops matching and the named string reaches a published vocabulary as a real term.
    Delegates to _tapp_lib, which accepts the bare word, the current named form and the legacy
    spellings, so an artifact written before the rename is still recognised.
    """
    return _sent.is_text_sentinel(v)


# Exactly "missing": every generated enum admits that literal (appended by
# schema_path_emitter.with_sentinel()), so a controlled slot accepts nothing else. Aliased from
# _tapp_lib rather than re-declared.
SENTINEL_TEXT = _sent.SENTINEL_TEXT
SENTINEL_NUMERIC = -9999


def sentinel_by_jtype(jtype, sub, root=None, name=None):
    """The sentinel for a property whose workbook Data Type is known, else fall back to the schema."""
    if jtype == "uri":
        return SENTINEL_URI
    return sentinel_for(sub, root=root, name=name)


def _deref(sub, root):
    """Follow a local #/$defs/... $ref so the sentinel sees the real shape.

    Without this a $ref looks like a schema with no type, no properties and no required, which fell
    through to the string sentinel -- putting "missing" where schema:actionProcess wanted a HowTo
    object and schema:step an array of them. Only local refs are followed; anything else is left
    alone rather than guessed at.
    """
    seen = 0
    while isinstance(sub, dict) and isinstance(sub.get("$ref"), str) and seen < 8:
        ref = sub["$ref"]
        if not ref.startswith("#/"):
            break
        node = root
        for part in ref[2:].split("/"):
            if not isinstance(node, dict):
                node = None
                break
            node = node.get(part)
        if not isinstance(node, dict):
            break
        sub = node
        seen += 1
    return sub


def sentinel_for(sub, depth=4, root=None, name=None):
    """The sentinel a subschema will actually accept, or None if no scalar can stand in.

    Follows the SCHEMA rather than the workbook's Data Type: the same field is a bare string in one
    TAPP and an array of strings in another (the 1..*/0..* cardinality policy makes every repeatable
    field an array), so a flat "missing" was landing in array-typed fields — perAnalyteCalibration-
    Strategy and elementalFractionationCorrection in every LA example. anyOf/oneOf are searched for a
    branch that is scalar or array, which is how the …Default numerics are declared.
    """
    if not isinstance(sub, dict):
        return None
    if root is not None:
        sub = _deref(sub, root)
        if not isinstance(sub, dict):
            return None
    t = sub.get("type")
    if t == "array":
        items = sub.get("items") or {"type": "string"}
        probe = _deref(items, root) if root is not None else items
        if isinstance(probe, dict) and not sub.get("minItems") and (
                probe.get("type") == "object" or probe.get("properties") or probe.get("required")):
            # An array of OBJECTS cannot be sentinelled by fabricating a member. `["missing"]` in a
            # scalar array is a true statement -- this value was not reported. A fabricated object
            # asserts that a member EXISTS and then names it "missing", and where that name is a
            # structural discriminator the damage is silent: schema:step's name is what every
            # `if {schema:name: {const: ...}}` in a profile keys on, so the invented step matches no
            # branch and inherits none of its constraints, exactly the reasoning behind
            # NEVER_SENTINEL. Measured 2026-09-13: this put a contentless
            # {"schema:name": "missing", "schema:position": -9999} at index 0 of schema:step in the
            # synthetic -P0 example of all three *-UPb techniques, ahead of the three correctly
            # named steps that fill_structural_gaps then appended from the `contains` branches.
            # An empty array satisfies `required` without inventing anything. Where the schema
            # genuinely demands members it says so with minItems, which is still honoured below.
            return []
        inner = sentinel_for(items, depth, root, name=name)
        return None if inner is None else [inner]
    if t in ("number", "integer"):
        return SENTINEL_NUMERIC
    if t == "string":
        return text_sentinel(name, sub, root)
    if t == "boolean":
        return False        # a required boolean with no reported value defaults to false (not applied)
    if t == "object":
        # A required OBJECT cannot be stood in for by a scalar, so build the smallest instance its
        # own schema accepts: its required properties, each sentinelled in turn. Returning None
        # here left schema:actionProcess and schema:manufacturer absent, which is what kept the
        # LA and EPMA examples failing after everything scalar had been filled.
        if depth <= 0:
            return None
        obj = {}
        for k in (sub.get("required") or []):
            if k in NEVER_SENTINEL:
                continue
            inner = (sub.get("properties") or {}).get(k) or {}
            got = sentinel_for(inner, depth - 1, root, name=k)
            if got is not None:
                obj[k] = got
        if not obj:
            # An object whose only required members are NEVER_SENTINEL keys (or which requires
            # nothing) yields {}, and fill_required_types then stamps an @type onto it. That pair
            # produced `{"@type": ["schema:HowTo"]}` at
            # prov:wasGeneratedBy[].schema:actionProcess in 26 of the 30 profile examples -- a
            # typed node with no content, which satisfies none of the branches the constraint
            # actually offers (an object with schema:name + schema:url, a string, or an object
            # with @id). A bare @id reference does satisfy it, says only "this points somewhere we
            # cannot name", and is what SENTINEL_URI exists for.
            return {"@id": SENTINEL_URI}
        return obj
    for branch in (sub.get("anyOf") or sub.get("oneOf") or []):
        got = sentinel_for(branch, depth, root, name=name)
        if got is not None:
            return got
    return (text_sentinel(name, sub, root)
            if t is None and not sub.get("properties") else None)


def fill_required_sentinels(inst, tapp_dir):
    """Give every still-absent required field the transcription sentinel its schema accepts."""
    # sorted: the required set is a set, and unsorted iteration reordered keys on every rebuild,
    # producing a 385-line diff across the examples with no content change
    for key, sub in sorted(_required_scalar_props(tapp_dir)[0].items()):
        if key in inst:
            continue
        # The key is right here; passing it is what lets a text sentinel name its field. This
        # loop had the pair and discarded half of it, which is why naming the sentinel inside
        # sentinel_for reached only 3 further values until this line changed.
        got = sentinel_for(sub, name=key)
        if got is not None:
            inst[key] = got


# A value on schema:additionalType or schema:propertyID that IS an identifier has to be
# serialized as a JSON-LD IRI reference, not as a string literal. CDIF's
# schemaorgProperties/additionalProperty SHACL reports a bare literal at sh:Violation
# severity -- 740 of ~2,499 violations in the build, the largest single class -- because
# "ada:DataDeliveryPackage" as a string stays a literal that merely LOOKS like a URI and
# resolves to nothing.
#
# The shape is equally explicit that free labels must NOT be converted: "MaterialSample",
# "award number", "Electron Source", "SEM", "Torch" are names, not identifiers, and stay
# strings. _IS_IRI is therefore deliberately conservative -- a prefix, a colon and no
# whitespace. Measured over the corpus it separates 1,542 identifier occurrences from
# 1,397 free-label ones with nothing misfiled either way.
#
# Only safe because every schema site these two properties are written to now admits
# anyOf[string, {@id}] (#77 step 1, completed in the commit before this one). Running it
# earlier would have traded 740 SHACL violations for 272 hard JSON Schema failures.
_IS_IRI = re.compile(r"^[A-Za-z][\w.-]*:[^\s]+$")
_IRI_PROPS = ("schema:additionalType", "schema:propertyID")


def _as_iri_ref(value):
    """{"@id": value} when value is an identifier, else value untouched."""
    if isinstance(value, str) and _IS_IRI.match(value):
        return {"@id": value}
    return value


def idify_uri_values(inst):
    """Serialize identifier values on _IRI_PROPS as IRI references. Returns the count.

    A post-pass rather than an edit at each write site: these values are set in many
    places across build_tapp, _tapp_lib and the path-driven emitter, and one pass over
    the finished instance cannot miss a site the way hunting them individually would.
    Idempotent -- a value already in {"@id": ...} form is left alone -- so a later full
    regeneration converges rather than double-wrapping.
    """
    converted = 0

    def walk(node):
        nonlocal converted
        if isinstance(node, dict):
            for key, value in list(node.items()):
                if key in _IRI_PROPS:
                    if isinstance(value, list):
                        new = [_as_iri_ref(v) for v in value]
                        converted += sum(1 for a, b in zip(value, new) if a is not b)
                        node[key] = new
                    else:
                        new = _as_iri_ref(value)
                        if new is not value:
                            converted += 1
                        node[key] = new
                else:
                    walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    walk(inst)
    return converted


def workflow_name(tapp):
    """"<Technique> analytical workflow" -- the name pattern tappDefinition documents.

    Derived from TAPP_CONFIGS[tapp]["title"], so it is a function of the source and not of
    when or how the generator ran. Most titles read "SEM Technique-Aligned Procedure Profile
    (semTAPP)", but three do not carry that phrase and two carry a parenthetical that belongs
    to the technique rather than to the TAPP token -- hence the two branches below, checked
    against all 61.
    """
    title = (bt.TAPP_CONFIGS.get(tapp) or {}).get("title") or ""
    if "Technique-Aligned" in title:
        tech = title.split("Technique-Aligned")[0]
    else:
        # The three U-Pb titles do not carry the phrase: "LA-MC-ICP-MS U-Pb Geochronology TAPP
        # (laMcicpmsUPbTAPP)". Strip the TAPP token and the word only in THIS branch -- doing it
        # unconditionally ate semCompositionTAPP's own "(EDS/WDS)", which is part of the technique
        # name, not a token.
        tech = re.sub(r"\s*\([^()]*\)\s*$", "", title)
        tech = re.sub(r"\s+TAPP\s*$", "", tech)
    tech = tech.strip()
    # epmaTAPP leads with "EPMA/EPMA". Collapse only a repeated pair, so a genuine "X/Y"
    # technique name keeps both halves.
    halves = [x.strip() for x in tech.split("/")]
    if len(halves) == 2 and halves[0] == halves[1]:
        tech = halves[0]
    return f"{tech} analytical workflow" if tech else SENTINEL_TEXT


def name_unnamed_howtos(inst, name=None):
    """Give every schema:HowTo a schema:name, which CDIF's SHACL requires.

    The two creation sites above now set it, but a HowTo can also be built by
    fill_nested_required when the JSON Schema requires schema:actionProcess and
    the instance has none -- which is how every synthetic -P0 example got a bare
    {"@type": ["schema:HowTo"]}. That path cannot supply the name, because
    schema:name is not JSON-Schema-required there; only the SHACL asks for it.

    `name` is the value to write -- pass workflow_name(tapp) so the example carries a real
    workflow name rather than a sentinel. A SHACL minCount is satisfied by any string, so
    writing "missing" into the 149 publication examples that were missing one would have
    bought a green shape with junk content. Defaults to SENTINEL_TEXT for callers that have
    no TAPP in hand.

    A SENTINEL name counts as absent. The two creation sites above set SENTINEL_TEXT
    ("missing") when they build the HowTo, which runs BEFORE this pass, so a skip-if-named
    test left 70 plan-root HowTos named "missing" -- satisfying the shape with junk, next to
    the real names their siblings carry. Overwriting is safe for exactly the reason those
    sites already record: nothing keys a discriminator on a HowTo's own name (0 of 3268
    schema:name discriminators, against 131 that key on a STEP name, where a change would
    mint a second step). Tested with is_text_sentinel, which matches the bare word and the
    named "no value available: ..." form but not an authored name.

    Returns how many nodes were named. Mutates in place.
    """
    named = 0
    # NOT `value`: walk() below binds `value` as its loop variable, which would make this
    # assignment unreachable from inside it and raise UnboundLocalError at every call site.
    label = name or SENTINEL_TEXT

    def walk(node):
        nonlocal named
        if isinstance(node, dict):
            types = node.get("@type")
            if isinstance(types, list) and "schema:HowTo" in types and (
                    "schema:name" not in node
                    or _sent.is_text_sentinel(node.get("schema:name"))):
                node["schema:name"] = label
                named += 1
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    walk(inst)
    return named


def pinned_const(sub, depth=3):
    """The value a subschema pins, looking THROUGH anyOf/oneOf, or None.

    A discriminator is pinned one level down as {"type": "array", "contains": {...}}, and the
    `contains` itself may be an anyOf of equivalent serializations rather than a bare const:

        "schema:additionalType": {"type": "array", "contains": {"anyOf": [
            {"const": "bios:LabProcess"},
            {"type": "object", "required": ["@id"],
             "properties": {"@id": {"const": "bios:LabProcess"}}}]}}

    That shape arrived when the schema began accepting the plain CURIE or its JSON-LD IRI-reference
    form. The caller tested `"const" in contains`, which is False for an anyOf, so the synthesised
    step was again born without schema:additionalType and the sentinel pass filled ["missing"] --
    the identical symptom the comment below already describes from the previous round. Reading
    through the branches is what stops it recurring the next time a serialization is added.

    Returns the first const or enum value found, preferring a plain scalar over an {@id} object
    because that is what the step builders themselves emit (see STEP_TYPE sites above).
    """
    if not isinstance(sub, dict) or depth <= 0:
        return None
    if "const" in sub:
        return sub["const"]
    enum = sub.get("enum")
    if isinstance(enum, list) and enum:
        return enum[0]
    for key in ("anyOf", "oneOf"):
        for branch in (sub.get(key) or []):
            got = pinned_const(branch, depth - 1)
            if got is not None:
                return got
    return None


def fill_nested_required(inst, resolved_schema, jtype_by_prop, max_passes=6):
    """Fill every absent required property AT ANY DEPTH with its sentinel.

    fill_required_sentinels only reaches the instance root, so a required property inside an
    instrument, a howto step or a variableMeasured entry stayed absent and the example failed its
    own schema. Validator-driven for the same reason conform_nested_enums is: the nesting is not
    knowable up front, and the schema already says exactly which property is missing and where.

    Mutates inst; returns the number of properties filled.
    """
    from jsonschema import Draft202012Validator
    V = Draft202012Validator(resolved_schema)
    total = 0
    for _ in range(max_passes):
        changed = 0
        for e in list(V.iter_errors(inst)):
            for c in [e] + list(e.context or []):
                # An array whose `contains` pins a discriminator (a HowTo step named
                # "Sample preparation", "Data processing") is not satisfied by a generic sentinel
                # item -- the pinned value IS the item's identity. Build one that matches and
                # append it, rather than leaving the array failing with a member in it.
                if c.validator == "contains" and isinstance(c.instance, list):
                    want = c.validator_value if isinstance(c.validator_value, dict) else None
                    if not want:
                        continue
                    item = sentinel_for(dict(want, type="object"), root=resolved_schema)
                    if not isinstance(item, dict):
                        continue
                    for k, v in (want.get("properties") or {}).items():
                        if not isinstance(v, dict):
                            continue
                        if "const" in v:
                            item[k] = v["const"]
                        elif pinned_const(v.get("contains")) is not None:
                            # An array property pins its discriminator ONE LEVEL DOWN, as
                            # {"type": "array", "contains": {"const": "bios:LabProcess"}} -- the
                            # shape _type_const() already documents for instrument additionalType.
                            # Reading only a top-level `const` missed it, so the synthesized
                            # "Sample preparation" step was born without schema:additionalType and
                            # the sentinel pass below then filled the slot with ["missing"], which
                            # satisfies the `contains` no better than absence did. That was the
                            # remaining -P0 failure in all three *-UPb TAPPs after the fabricated
                            # step at index 0 was fixed.
                            # pinned_const reads through an anyOf, so a `contains` that offers
                            # the CURIE and its {@id} form alike still yields the token.
                            #
                            # `type: array` is NOT part of the test, and requiring it was the
                            # same miss one level further out. A declaration appearing inside a
                            # `contains` or an `if` CONDITION carries no type -- it is
                            # {"contains": {...}} and nothing else -- so the discriminator went
                            # unread and the sentinel pass wrote
                            # "no value available: schema:additionalType" into 92 samples when
                            # the iSamples term moved to that property (2026-11-23). `contains`
                            # applies only to arrays, so its presence already says so.
                            #
                            # The bare token is right: idify_uri_values runs after the fills at
                            # every site and wraps an identifier-shaped value as {"@id": ...} per
                            # docs/ADDITIONALTYPE_POLICY.md, which is also why the step builders
                            # that emit a plain scalar here stay correct.
                            item[k] = [pinned_const(v.get("contains"))]
                    if not item:
                        continue
                    arr = inst
                    for step in list(c.absolute_path):
                        try:
                            arr = arr[step]
                        except (KeyError, IndexError, TypeError):
                            arr = None
                            break
                    if not isinstance(arr, list):
                        continue
                    # Deep equality is the wrong test: two items built from different `contains`
                    # branches differ in their optional properties while naming the SAME step, and
                    # appending both produced five "Sample preparation" steps. Match on the pinned
                    # discriminator, which is the item's identity.
                    pinned = {k: v["const"] for k, v in (want.get("properties") or {}).items()
                              if isinstance(v, dict) and "const" in v}
                    if pinned and any(isinstance(m, dict) and
                                      all(m.get(k) == v for k, v in pinned.items()) for m in arr):
                        continue
                    arr.append(item)
                    changed += 1
                    continue
                if c.validator != "required":
                    continue
                missing = [k for k in (c.validator_value or [])
                           if isinstance(c.instance, dict) and k not in c.instance]
                if not missing:
                    continue
                parent = inst
                for step in list(c.absolute_path):
                    try:
                        parent = parent[step]
                    except (KeyError, IndexError, TypeError):
                        parent = None
                        break
                if not isinstance(parent, dict):
                    continue
                for key in missing:
                    if key in NEVER_SENTINEL:
                        continue
                    sub = (c.schema.get("properties") or {}).get(key) or {}
                    if key in EMPTY_ARRAY_SENTINEL:
                        got = []
                    elif key in ORDINAL_FROM_PATH:
                        # An ORDERED member's index is not a transcription gap, it is where the
                        # member sits -- and the validator error already says where that is, in
                        # the last integer of its absolute_path. sentinel_by_jtype types this as
                        # an integer and so returned -9999, which every synthetic -P0 shipped: a
                        # step claiming position -9999 in a list of two. It validates (an integer
                        # is an integer), so no gate ever objected.
                        #
                        # The real step builders renumber 1..n after sorting, but that runs BEFORE
                        # this pass, so a member this pass fills was never renumbered. Positions
                        # are 1-based here, matching those builders.
                        idx = next((q for q in reversed(list(c.absolute_path))
                                    if isinstance(q, int)), None)
                        got = (idx + 1) if idx is not None else sentinel_by_jtype(
                            jtype_by_prop.get(key), sub, resolved_schema)
                    else:
                        # The name goes IN rather than being patched on afterwards, so one
                        # function decides named-vs-bare for every site -- the two halves of that
                        # rule (clearer when named, INVALID where an enum pins the terms) must not
                        # drift apart in two places.
                        got = sentinel_by_jtype(jtype_by_prop.get(key), sub, resolved_schema,
                                                name=key)
                    if got is not None and key not in parent:
                        parent[key] = got
                        changed += 1
        total += changed
        if not changed:
            break
    return total


def _enum_of(sub):
    """The enum list a (possibly array/anyOf-wrapped) subschema constrains a value to, or None."""
    if not isinstance(sub, dict):
        return None
    if isinstance(sub.get("enum"), list):
        return sub["enum"]
    it = sub.get("items")
    if isinstance(it, dict):
        e = _enum_of(it)
        if e:
            return e
    for br in (sub.get("anyOf") or sub.get("oneOf") or []):
        e = _enum_of(br)
        if e:
            return e
    return None


def _snap_enum(v, enum):
    """Snap a free-text value onto a strict enum. Returns (snapped_or_None, dropped_text_or_None).

    A publication states a controlled value with extra detail — "Transect (continuous line scan at
    2-6 µm s⁻¹)" for the option "Transect (continuous line scan)". Match an option as a substring of
    the value (value = option + detail, keep the detail to fold into the description), else the value
    inside an option, else the option's leading label (text before the first "("). No match -> None,
    leaving the value for the required-field sentinel.
    """
    strs = [o for o in enum if isinstance(o, str)]
    if v in strs:
        return v, None
    low = v.strip().lower()
    for o in sorted(strs, key=len, reverse=True):
        if o.lower() in low:
            return o, v
    for o in strs:
        if low in o.lower():
            return o, None
    for o in sorted(strs, key=len, reverse=True):
        head = o.split("(")[0].strip().lower()
        if head and low.startswith(head):
            return o, v
    return None, None


def _is_bool(sub):
    """True if the subschema constrains a value to a boolean (directly or via array/anyOf)."""
    if not isinstance(sub, dict):
        return False
    if sub.get("type") == "boolean":
        return True
    it = sub.get("items")
    if isinstance(it, dict) and _is_bool(it):
        return True
    return any(_is_bool(br) for br in (sub.get("anyOf") or sub.get("oneOf") or []))


def _bool_from_text(v):
    """Extract a boolean from a prose cell — the first standalone yes/no gives the value, the rest is
    returned to fold into the description. (None, None) when neither word is present.
    e.g. "Yes — correction for doubly charged ions: …" -> (True, "correction for doubly charged …")."""
    m = re.search(r"\b(yes|no)\b", v, re.I)
    if not m:
        return None, None
    return m.group(1).lower() == "yes", ((v[:m.start()] + v[m.end():]).strip(" —-:;,.\t") or None)


def conform_enums(inst, tapp_dir, technique_enum):
    """Snap free-text publication values onto the strict schema constraints the path interpreter
    cannot honour on its own — the technique code (kept as schema:name), controlled enum fields, and
    boolean fields carrying prose. The dropped detail is folded into schema:description. Mirrors the
    old tier-code normalisation."""
    for mt in inst.get("schema:measurementTechnique", []) or []:
        tc = mt.get("schema:termCode")
        if isinstance(tc, str) and technique_enum and tc not in technique_enum:
            code = technique_code(tc, technique_enum)
            if code != tc:
                mt.setdefault("schema:name", tc)
                mt["schema:termCode"] = code
    notes, props = [], _required_scalar_props(tapp_dir)[1]
    for key, val in list(inst.items()):
        if not key.startswith(("ada:", "schema:")) or key == "schema:measurementTechnique":
            continue
        sub = props.get(key, {})
        if _is_bool(sub):
            # a Boolean field the publication reported as prose ("Yes — corrections applied for …"):
            # take the yes/no as the value, fold the rest into the description.
            seq = val if isinstance(val, list) else [val]
            out = []
            for v in seq:
                b, rest = _bool_from_text(v) if isinstance(v, str) else (None, None)
                if b is None:
                    out.append(v)
                else:
                    out.append(b)
                    if rest:
                        notes.append(f"{key} = {rest}")
            inst[key] = out if isinstance(val, list) else out[0]
            continue
        enum = _enum_of(sub)
        if not enum:
            continue
        seq = val if isinstance(val, list) else [val]
        out = []
        for v in seq:
            if not isinstance(v, str) or v in enum:
                out.append(v)
                continue
            snapped, dropped = _snap_enum(v, enum)
            if snapped is None:
                # The cell names no member of the list -- typically the workbook's "N - <why>",
                # which says the source does not report this. Keeping the prose asserts an enum
                # member that does not exist and fails validation, so record the text and drop
                # the value. This is what _snap_enum's "leaving the value for the required-field
                # sentinel" always meant; the value used to survive instead.
                notes.append(f"{key} = {v}")
                continue
            out.append(snapped)
            if dropped:
                notes.append(f"{key} = {dropped}")
        if out:
            inst[key] = out if isinstance(val, list) else out[0]
        elif key in _required_scalar_props(tapp_dir)[0]:
            # required: an empty array still satisfies `required`; a required scalar has no honest
            # stand-in here, so leave it untouched for the sentinel passes rather than inventing one
            if isinstance(val, list):
                inst[key] = []
        else:
            inst.pop(key, None)
    if notes:
        inst["schema:description"] = (inst.get("schema:description", "").rstrip()
                                      + " Reported detail: " + "; ".join(notes) + ".").strip()


def sentinel_pinned_members(inst, resolved_schema):
    """Give every `contains`-PINNED member its declared value, sentinelled when absent.

    A mandatory `contains` (see docs/ISSUE_2026-09-06_mandatory_selector_contains.md) forces a
    member to exist -- an analyst Role, a "Detection Limit" variable, a "Data processing" step. But
    the member satisfies the pin by carrying the discriminator ALONE, so an example can tick the
    constraint while reporting nothing. Nine such literals occur in 0 of 2,621 ADA records, and the
    argument for sentinelling them is that a literal which is ALWAYS a sentinel is the evidence its
    cardinality constraint needs revisiting. That evidence is only countable if the value is there.

    fill_nested_required cannot do this: it fills what the schema REQUIRES, and these value leaves
    are optional inside their branch.

    Nothing is hardcoded. The pins come from allOf[].contains, and the value leaf from the matching
    if/then branch -- which is schema:defaultValue on a MethodDefinition template form and
    schema:value on a Dataset value form, so naming either would have been wrong half the time.
    Only scalar-accepting leaves are filled, via sentinel_for; a leaf needing an object is left to
    fill_nested_required. Returns the number filled.
    """
    pins = {}                       # (discriminator, const) -> {leaf: subschema}
    def collect(n):
        if isinstance(n, dict):
            for decl in (n.get("properties") or {}).values():
                if not isinstance(decl, dict):
                    continue
                pinned = [(k, v["const"])
                          for a in (decl.get("allOf") or []) if isinstance(a, dict)
                          for k, v in ((a.get("contains") or {}).get("properties") or {}).items()
                          if isinstance(v, dict) and "const" in v]
                if not pinned:
                    continue
                for br in ((decl.get("items") or {}).get("allOf") or []):
                    cond = ((br.get("if") or {}).get("properties") or {})
                    for k, v in cond.items():
                        if not (isinstance(v, dict) and "const" in v):
                            continue
                        if (k, v["const"]) not in pinned:
                            continue
                        leaves = (br.get("then") or {}).get("properties") or {}
                        pins.setdefault((k, v["const"]), {}).update(
                            {lk: lv for lk, lv in leaves.items()
                             if isinstance(lv, dict) and lk not in NEVER_SENTINEL})
            for v in n.values():
                collect(v)
        elif isinstance(n, list):
            for v in n:
                collect(v)
    collect(resolved_schema)
    if not pins:
        return 0

    filled = 0
    def apply(n):
        nonlocal filled
        if isinstance(n, dict):
            for (disc, const), leaves in pins.items():
                if n.get(disc) != const:
                    continue
                for leaf, sub in leaves.items():
                    if leaf in n:
                        continue
                    d = _deref(sub, resolved_schema)
                    # A leaf the schema PINS is not a transcription gap -- it has one legal value.
                    # Writing a sentinel over a const produced invalid examples: 'missing' where
                    # schema:valueName had to be 'guardElectrode'. Use the const; leave enum-pinned
                    # leaves to conform_nested_enums, which knows the allowed set.
                    if isinstance(d, dict) and "const" in d:
                        n[leaf] = d["const"]
                        filled += 1
                        continue
                    if isinstance(d, dict) and "enum" in d:
                        continue
                    # `leaf` is the property name, so the sentinel can say which leaf it stands
                    # in for. const- and enum-pinned leaves already returned above, so anything
                    # reaching here is free text.
                    val = sentinel_for(d, root=resolved_schema, name=leaf)
                    if val is not None:
                        n[leaf] = val
                        filled += 1
            for v in n.values():
                apply(v)
        elif isinstance(n, list):
            for v in n:
                apply(v)
    # GUARD. The fill is schema-driven but not schema-complete: a member can belong to a
    # DISCRIMINATED UNION, where the legal value of each leaf depends on which parameter the member
    # is, and filling those generically produced
    #   {'schema:valueName': 'missing', 'schema:name': 'missing', ...}
    # which matches no branch -- 28 previously-passing examples broke that way. Rather than try to
    # recognise every such shape, the pass is reverted wholesale if it makes the instance worse.
    # Evidence beats cleverness here: the only thing that matters is that an example does not get
    # worse, and the validator can answer that directly.
    from jsonschema import Draft202012Validator as _V
    before = len(list(_V(resolved_schema).iter_errors(inst)))
    snapshot = json.loads(json.dumps(inst))
    apply(inst)
    after = len(list(_V(resolved_schema).iter_errors(inst)))
    if after > before:
        inst.clear()
        inst.update(snapshot)
        print(f"      sentinel_pinned_members: reverted ({before} -> {after} errors)")
        return 0
    return filled


def conform_nested_enums(inst, resolved_schema, max_passes=4):
    """Snap any string value that violates an enum AT ANY DEPTH onto a matching option — the same
    normalisation conform_enums does for top-level fields, but validator-driven so it reaches nested
    fields (an instrument component's controlled schema:description: a publication reporting an
    electron source as 'Other: FEG …' is snapped to the enum's catch-all). Prevents the downstream
    fill pass from over-wrapping the unmatched string into an array. Mutates inst; returns count."""
    from jsonschema import Draft202012Validator
    V = Draft202012Validator(resolved_schema)
    total = 0
    for _ in range(max_passes):
        changed = 0
        for e in V.iter_errors(inst):
            enum = None
            for c in [e] + list(e.context or []):
                if c.validator == "enum" and isinstance(c.instance, str):
                    enum = c.validator_value
                    path = list(c.absolute_path)
                    break
            if enum is None or not path:
                continue
            parent = inst
            for step in path[:-1]:
                try:
                    parent = parent[step]
                except (KeyError, IndexError, TypeError):
                    parent = None
                    break
            if not isinstance(parent, (dict, list)):
                continue
            val = parent[path[-1]]
            if not isinstance(val, str) or val in enum:
                continue
            snapped, _ = _snap_enum(val, enum)
            if snapped is None:
                # "None" is NOT a fallback. Since 2026-10-30 it is a published concept
                # meaning "no action was taken", so snapping an unrecognised value onto it would
                # ASSERT that -- a substantive claim this pass cannot know to be true. What is
                # left all means "not determined". ("N/A" asserts irrelevance and is arguably the
                # same mistake; that is a separate ruling and is not made here.)
                snapped = next((o for o in ("Unknown", "N/A", SENTINEL_TEXT) if o in enum), None)
            if snapped is not None and snapped != val:
                parent[path[-1]] = snapped
                changed += 1
        total += changed
        if not changed:
            break
    return total


def coerce(v, jtype):
    """Coerce a string cell value to the JSON type implied by the field's data type."""
    if jtype in ("number", "integer"):
        m = re.match(r"-?\d+(?:\.\d+)?", v)
        if m:
            x = m.group(0)
            return int(x) if jtype == "integer" or "." not in x else float(x)
    return v


_SIMPLE_DATASET_LEAF = re.compile(r"^\$Dataset\.([A-Za-z]+:[A-Za-z0-9]+)$")


def _placed_scalars(tree):
    """Every scalar build_example actually wrote into the $Dataset tree, as stripped strings.

    Used by build_detail's unplaced_only pass to answer "did this row's transcribed value land?"
    rather than the weaker "does this row have an authored path?" -- see the gate for why.
    """
    out = set()

    def walk(o):
        if isinstance(o, dict):
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
        elif o is not None and not isinstance(o, bool):
            out.add(str(o).strip())

    walk(tree)
    return out


def _value_landed(v, placed):
    """True when v is already carried somewhere in the placed $Dataset tree.

    Deliberately asymmetric. A false POSITIVE drops a transcribed value for good; a false
    NEGATIVE only repeats it at a tolerated flat key. So this errs toward "not landed":
    exact match, or containment in a longer placed string (the emitter may wrap or
    annotation-strip a value), or -- for a measurement such as "0.5 um" that becomes a
    QuantitativeValue -- a match on the leading numeric token alone.
    """
    if v is None:
        return False
    s = str(v).strip()
    if not s:
        return True                      # nothing to carry
    if s in placed:
        return True
    if len(s) >= 8 and any(s in p for p in placed):
        return True
    head = s.split()[0].rstrip(",;")
    try:
        float(head)
    except ValueError:
        return False
    return head in placed or str(float(head)) in placed


def build_detail(tapp, code, pc, R, pubval, param_base, detail_name, component_types, canon_sp=None,
                 unplaced_only=False, placed=None):
    """Build one analysis-level detail-block instance from a publication column:
    componentType + required analysis-level (detail_req) fields + per-dataset
    schema:PropertyValue entries (detail_addl). Pairs with the TAPP example by @id.

    unplaced_only=True returns ONLY the flat ada:<name> fields for detail_req rows that have NO
    authored path, and no envelope. The caller merges those over build_example's placed $Dataset
    tree, because build_example places an item AT its canonical path and an item without one has
    no path to be placed at -- so this fallback is its only carrier. Measured when the whole
    function was replaced: 173 of 222 examples lost 356 transcribed publication values, every one
    of them free text on an unplaced row (detection-limit tables, sample-labelling notes). The
    rows that DO carry an authored path are skipped here ONLY when that path actually carried
    the value (see the gate): build_example has then put it at its real home, and emitting it
    flat as well is the bypass this change removes. When the path placed nothing, the flat key
    is kept, because a silently dropped value is worse than an undeclared key. `placed` is the
    set of scalars build_example really wrote, from _placed_scalars().
    """
    canon_sp = canon_sp or {}
    ct = component_types[0] if component_types else "ada:Tabular"
    # CTX, not a fresh literal: this was a fifth inline copy of the prefix table and the reason
    # 222 detail examples still had no "ex" declaration after the other four were fixed. The extra
    # prefixes CTX carries are inert in JSON-LD, and using it removes a copy instead of adding one.
    inst = {} if unplaced_only else {"@context": CTX,
            # QUALIFIED BY TAPP. detail_name is os.path.basename(DETAIL_DIR), which is literally
            # "detail" for every technique, so this minted ex:detail-P0 in all 34 of them -- one
            # @id for 34 different records. In RDF the @id IS the identity, so merging those
            # graphs collapsed 34 techniques' detail records into a single node with their
            # properties union'd: the same "two files, one @id, is a fork" defect CLAUDE.md
            # records for the vocabularies, here in the examples. 143 files across 42 colliding
            # ids, worst ex:detail-P0 at 34. Mirrors the paired TAPP example's ex:{tapp}-{code},
            # which this record already references in schema:measurementTechnique. The FILENAME is
            # left alone -- it only has to be unique within its directory, and renaming 222
            # committed files would buy nothing.
            "@id": f"ex:{tapp}-{detail_name}-{code}", "@type": [ct], "ada:componentType": ct,
            "schema:measurementTechnique": [{"@id": f"ex:{tapp}-{code}"}]}
    seen = set()
    for b in R["detail_req"]:
        if b["name"] in seen:
            continue
        seen.add(b["name"])
        v = cell(pubval[b["item"]].get(pc))
        # Honor the canonical schema path for fields whose analysis-instance home is a SIMPLE
        # top-level $Dataset property, so the example key matches the (build_pathdriven) schema
        # exactly instead of the camelCase(item) fallback. This fixes drift such as
        # "Spot Diameter (Measured)" -> $Dataset.ada:spotDiameterMeasured (camel drops the
        # parenthetical to spotDiameter) and "Funding Source for Analysis" -> $Dataset.schema:funding
        # (the analysis-level grant, distinct from procedure funding $MethodDefinition.schema:funding;
        # ada:fundingSourceForAnalysis was a camelCase artifact). Nested / $MethodDefinition paths
        # keep the tolerated flat ada:<name> form (the schema does not require those keys).
        if unplaced_only and canon_sp.get(b["item"], "").strip():
            # The row HAS an authored path, so build_example owns its placement -- but skip it
            # here only if the transcribed value ACTUALLY LANDED. "Has a path" is not the same
            # question, and the gap between them loses content silently: a keyed-table COLUMN
            # array holds PropertyValueSpecifications, not values, so a figure pathed to
            # ada:targetSpeciesColumns[] is placed NOWHERE, and some keyed selector paths
            # ($Dataset.schema:variableMeasured[schema:name='...']) are not filled either. At
            # HEAD this fallback was unconditional, which masked both. Measured when the gate
            # was "has a path" alone: 87 transcribed values vanished from 222 detail examples
            # while validate_examples stayed green -- losing content only makes an instance
            # smaller and more permissively valid. Content preservation is the invariant; the
            # undeclared flat key is the lesser evil, and it self-retires per row as the path
            # becomes placeable.
            if _value_landed(v, placed or set()):
                continue
        m = _SIMPLE_DATASET_LEAF.match(canon_sp.get(b["item"], ""))
        leaf = m.group(1) if m else None
        if leaf == "schema:funding":
            if v is not None:
                inst["schema:funding"] = [{"@type": ["schema:MonetaryGrant"], "schema:name": v}]
            elif not b["multivol_only"]:   # required -> sentinel
                inst["schema:funding"] = [{"@type": ["schema:MonetaryGrant"], "schema:name": "missing"}]
            continue
        key = leaf or ("ada:" + b["name"])
        if v is not None:
            inst[key] = coerce(v, b["jtype"])
        elif not b["multivol_only"]:   # required -> sentinel
            inst[key] = (-9999 if b["jtype"] in ("number", "integer") else "missing")
    # detail_addl is already path-driven -- it keeps only rows whose canonical path is the
    # detail-root schema:additionalProperty -- so build_example places those; skip the block
    # entirely when only the unplaced are wanted.
    saps, seen_pv = [], set()
    for b in (R["detail_addl"] if not unplaced_only else []):
        if b["name"] in seen_pv:
            continue
        # Only a param whose canonical path is the detail-ROOT schema:additionalProperty belongs in
        # this array. Skip ones that live on a workflow step (Sample Preparation Method -> the step's
        # schema:description) or nested under another node (Sample Persistent Identifier ->
        # schema:object[...].schema:additionalProperty) — the detail schema does not enumerate them
        # here, so dumping them makes the whole additionalProperty array reject.
        _cp = canon_sp.get(b["item"], "")
        for _root in ("$Dataset.", "$MethodDefinition."):
            if _cp.startswith(_root):
                _cp = _cp[len(_root):]
                break
        if not _cp.startswith("schema:additionalProperty"):
            continue
        v = cell(pubval[b["item"]].get(pc))
        if not v:
            continue
        seen_pv.add(b["name"])
        e = {"@id": f"{param_base}/{b['name']}", "@type": ["schema:PropertyValue"],
             # array form: schema:PropertyValue.propertyID is a list under additionalProperty /
             # variableMeasured, and a scalar only under schema:identifier (CDIF core guide)
             "schema:propertyID": [{"@id": f"{param_base}/{b['name']}"}], "schema:name": b["item"],
             "schema:value": coerce(v, b["jtype"])}
        if b.get("unit") and b["unit"] != "free":
            e["schema:unitText"] = b["unit"]
        saps.append(e)
    if saps:
        inst["schema:additionalProperty"] = saps
    return inst


def _prune(dirpath, prefix, keep):
    """Delete example files for publications the table no longer has.

    examples.yaml is rewritten from `written`, so a removed publication vanishes from the manifest
    -- but its example<TAPP>-<Pub>.json stayed on disk and kept being validated. When Ruolin
    narrowed the SEM sub-technique tables (SEM_Composition 35 publication columns -> 9, SEM_FIBSEM
    -> 8, SEM_Imaging -> 18, removing columns that belonged to other SEM techniques), 70 orphaned
    files survived and failed the analyticalMode enum with modes their own table no longer declares.
    The failure reads as a schema bug; it is an artifact nothing owns.

    -P0 is NOT ours -- build_pathdriven writes it -- so it is always kept.
    """
    gone = []
    for f in sorted(glob.glob(os.path.join(dirpath, "example%s-*.json" % prefix))):
        code = os.path.basename(f)[len("example%s-" % prefix):-len(".json")]
        if code == "P0" or code in keep:
            continue
        os.remove(f)
        gone.append(code)
    if gone:
        print("  pruned %d example(s) with no publication column: %s" % (len(gone), gone))
    return gone


def main():
    if len(sys.argv) < 2:
        raise SystemExit("usage: build_tapp_examples.py <tappName>")
    tapp = sys.argv[1]
    bt.configure(tapp)
    short = tapp.replace("TAPP", "")
    R = bt.route()
    # jtype comes from the workbook's Data Type column and is the only place URI-ness is recorded:
    # the resolved schema declares a DOI slot as anyOf[string, PropertyValue], indistinguishable
    # from free text. Needed so a missing identifier gets the OGC nil reason (SENTINEL_URI),
    # not "not provided".
    global JTYPE_BY_PROP
    JTYPE_BY_PROP = {r["name"]: r.get("jtype") for r in R.get("tapp_prop", []) if r.get("name")}
    JTYPE_BY_PROP.update({("ada:" + r["name"]): r.get("jtype")
                          for r in R.get("tapp_prop", []) if r.get("name")})
    # The 2026-08 delivery moved the tables to CSV, but this builder reads publication columns
    # through openpyxl. Every delivered table ships an .xlsx twin beside the .csv, so resolve that
    # rather than teaching the whole publication-column reader a second input format.
    src = bt.XLSX
    if src.lower().endswith(".csv"):
        twin = os.path.splitext(src)[0] + ".xlsx"
        if not os.path.exists(twin):
            raise SystemExit("%s is a .csv and no .xlsx twin exists beside it; this builder needs "
                             "the workbook form to read publication columns" % src)
        src = twin
    ws = openpyxl.load_workbook(src, data_only=True, read_only=True)["TAPP"]
    rows = list(ws.iter_rows(min_row=1, values_only=True))
    hdr = rows[0]
    H = [norm(h).lower() for h in hdr]
    lit = next((i for i, h in enumerate(H) if h == "literature assessment"), None)
    sp_col = next((i for i, h in enumerate(H) if h == "schema path"), None)
    pub_cols = [i for i in range(lit + 1, len(hdr)) if norm(hdr[i])] if lit is not None else []

    # per-item lookups: schema-path (for identity placement) + pub values
    sp_by_item, pubval = {}, {}
    for r in rows[1:]:
        item = norm(r[0])
        if not item or re.match(r"^\d+\.\s", item):
            continue
        sp_by_item[item] = norm(r[sp_col]) if sp_col is not None and sp_col < len(r) else ""
        pubval[item] = {i: (r[i] if i < len(r) else None) for i in pub_cols}

    # The release workbooks carry no `schema path` column — that placement moved out to the docs
    # sidecar, which is the whole point of the path-driven pipeline. Without this every identity
    # field silently fell back to a stub: schema:name became "<prefix> protocol — <code>" and
    # schema:measurementTechnique became {termCode: "laSficpms"}, the TAPP prefix rather than a
    # technique. Prefer the sidecar's $MethodDefinition path per item, keeping any in-workbook
    # column for the legacy workbooks that still have one.
    if sp_col is None:
        side = schemapath_io.csv_path(bt.XLSX)
        if os.path.exists(side):
            for row in schemapath_io.read(side):
                it, p = (row.get("Metadata Item") or "").strip(), (row.get("Schema Path") or "").strip()
                if it in sp_by_item and p.startswith("$MethodDefinition") and not sp_by_item[it]:
                    sp_by_item[it] = p

    # canonical schema paths (full sidecar map, all items) — authoritative for detail-key
    # placement so example keys match the build_pathdriven schema (which derives from these paths).
    # md_items = items that have a $MethodDefinition (procedure-level) home; an item with only a
    # $Dataset path is analysis-level and must NOT be emitted as a TAPP (procedure) method parameter
    # even if its Procedure tier routes it there.
    canon_sp = {}
    md_items = set()
    _side = schemapath_io.csv_path(bt.XLSX)
    if os.path.exists(_side):
        for _row in schemapath_io.read(_side):
            _it = (_row.get("Metadata Item") or "").strip()
            _p = (_row.get("Schema Path") or "").strip()
            if _it:
                canon_sp[_it] = _p
                if _p.startswith("$MethodDefinition"):
                    md_items.add(_it)

    inherited_items = {it for it, sp in sp_by_item.items()
                       if sp.startswith("$MethodDefinition") and ".ada:" not in sp
                       and "additionalProperty" not in sp and "schema:description" not in sp}
    # instance-bound tool descriptions (role=description rows targeting a named computational tool)
    tool_desc_items = {it: sel for it, sp in sp_by_item.items()
                       if (sel := tool_desc_selector(sp)) is not None}
    acols = []
    for b in R["analyte_cols"]:
        for c in b["cols"]:
            if c not in acols:
                acols.append(c)

    TAPP_DIR = bt.TAPP_DIR
    PARAM_BASE = bt.PARAM_BASE
    # controlled technique codes, read off the composed schema so the cell prose can be reduced to
    # whatever this TAPP actually admits rather than a list hard-coded here
    # The property map keeps the first definition of a key it meets, which for measurementTechnique
    # is the permissive base anyOf; the technique overlay's narrowed copy carries the enum. Search
    # the composed document for it directly.
    _codes = []
    _rs = os.path.join(TAPP_DIR, "resolvedSchema.json")
    if os.path.exists(_rs):
        with open(_rs, encoding="utf-8") as _f:
            _doc = json.load(_f)

        def _find_codes(n):
            if isinstance(n, dict):
                sub = (((n.get("properties") or {}).get("schema:measurementTechnique") or {})
                       .get("items") or {})
                enum = ((sub.get("properties") or {}).get("schema:termCode") or {}).get("enum")
                if enum and not _codes:
                    _codes.extend(enum)
                for v in n.values():
                    _find_codes(v)
            elif isinstance(n, list):
                for v in n:
                    _find_codes(v)
        _find_codes(_doc)
    technique_enum = tuple(_codes)
    DETAIL_DIR = bt.DETAIL_DIR
    detail_name = os.path.basename(DETAIL_DIR)
    component_types = bt.CFG.get("component_types") or []
    os.makedirs(DETAIL_DIR, exist_ok=True)
    _res_path = os.path.join(TAPP_DIR, "resolvedSchema.json")
    tapp_res = json.load(open(_res_path, encoding="utf-8")) if os.path.exists(_res_path) else None
    _dres_path = os.path.join(DETAIL_DIR, "resolvedSchema.json")
    detail_res = json.load(open(_dres_path, encoding="utf-8")) if os.path.exists(_dres_path) else None
    written, detail_written = [], []
    for idx, pc in enumerate(pub_cols):
        hdr_txt = norm(hdr[pc])
        code = short_code(hdr_txt, idx)
        # de-dup codes
        base = code; k = 1
        while code in [w[0] for w in written]:
            k += 1; code = f"{base}-{k}"
        # PATH-DRIVEN placement: every reported cell is placed at its canonical sidecar path by the
        # shared nested interpreter, so instrument models, hasPart component params, workflow-step
        # params, target material, funding, references and the procedure name all land at their real
        # nested homes — no tier-based ada:<name> flattening, and schema + example stay identical.
        values = {it: cell(pubval[it].get(pc)) for it in pubval if cell(pubval[it].get(pc))}
        # a publication that lists Reported Variables populates schema:variableMeasured from the
        # 'reported property' rows; otherwise those rows defer to their non-reported counterparts.
        emit_rp = bool(cell(pubval.get("Reported Variables and Units", {}).get(pc)))
        # Keep BOTH roots. The ["Dataset"] half was being discarded and build_detail hand-rolled a
        # flat replacement for it, which is what the comment above promises this call avoids.
        built = ex.build_example(tapp, values=values, emit_reported_property=emit_rp)
        md = built["MethodDefinition"]
        md.pop("@type", None)                          # the envelope owns the TAPP @type
        name = md.pop("schema:name", "") or f"{short} protocol — {code}"
        inst = {"@context": CTX, "@id": f"ex:{tapp}-{code}",
                "@type": list(ex._TAPP_TYPE),
                "schema:name": name,
                "schema:description":
                    f"{tapp} instance derived from {hdr_txt} (publication column of {os.path.basename(bt.XLSX)}).",
                **md}
        if "schema:measurementTechnique" not in inst:
            inst["schema:measurementTechnique"] = [{"@type": ["schema:DefinedTerm"],
                                                    "schema:name": short, "schema:termCode": short}]
        conform_enums(inst, TAPP_DIR, technique_enum)
        struct_sp = structural_paths(sp_by_item)
        ensure_required_steps(inst, struct_sp)
        ensure_required_instruments(inst, struct_sp)
        ensure_required_hasparts(inst, struct_sp)
        type_instrument_tree(inst)
        if tapp_res is not None:
            populate_template_columns(inst, tapp_res)
            populate_collector_config(inst, tapp_res, values)
            populate_reported_properties(inst, tapp_res, values)
        # complete what a schema path cannot carry — @type discriminators on nested nodes, the
        # instrument's Wikidata term / placeholder name, array cardinality — read off the resolved
        # schema; then sentinel every still-absent required field.
        if tapp_res is not None:
            conform_nested_enums(inst, tapp_res)     # snap nested controlled values before wrapping
            ex.fill_required_types(inst, tapp_res)
            ex.fill_structural_gaps(inst, tapp_res)
        fill_required_sentinels(inst, TAPP_DIR)
        if tapp_res is not None:
            # root-level sentinels first, then everything nested inside instruments, howto steps
            # and variableMeasured entries that the root pass cannot see
            fill_nested_required(inst, tapp_res, JTYPE_BY_PROP)
            sentinel_pinned_members(inst, tapp_res)
            # objects the fill just created have no @type yet, and JSON-LD typing is structural
            # rather than a transcription gap. normalize_instrument_tree already knows the two the
            # validator cannot infer -- schema:manufacturer is an Organization, schema:model a
            # ProductModel -- so re-run it, then let the validator-driven pass take the rest.
            type_instrument_tree(inst)
            ex.fill_required_types(inst, tapp_res)
        # Identity last: after every fill, so an instrument a fill created still gets one and a
        # sentinel written into a required @id is replaced; before idify_uri_values, which wraps an
        # IRI-shaped schema:additionalType and would hide the type token the id derives from.
        ex.assign_instrument_ids(inst)
        ex.label_defined_terms(inst)
        ex.type_material_samples(inst)
        idify_uri_values(inst)
        # After the fills, for the reason name_unnamed_howtos documents: the HowTo that needs a
        # name is often one fill_nested_required just created. build_pathdriven does this for the
        # -P0 pair; the publication examples are written here and were getting no such pass, which
        # left 149 of them with a schema:HowTo carrying no schema:name at all.
        name_unnamed_howtos(inst, workflow_name(tapp))
        fp = os.path.join(TAPP_DIR, f"example{tapp}-{code}.json")
        with open(fp, "w", encoding="utf-8", newline="\n") as f:
            json.dump(inst, f, indent=2, ensure_ascii=False)
            f.write("\n")
        written.append((code, hdr_txt))
        # paired analysis-level detail-block example — apply the same structural completion the TAPP
        # example gets: type the instrument tree, fill @type/structural gaps, then sentinel every
        # still-absent required analysis field (ada:stepSize et al.).
        # THE DATASET HALF OF THE SAME CALL, not a second construction of it. build_detail minted
        # `ada:` + camelCase(item) for every row whose authored path was not a single-segment
        # $Dataset leaf -- nested path, selector path or $MethodDefinition path alike -- so 31 of the
        # 48 flat root keys that no schema declared were authored placements being bypassed:
        # ada:sessionIdentifier against $Dataset.prov:wasGeneratedBy.schema:identifier,
        # ada:samplingUnitName against Module_Core's variableMeasured[schema:name='Sampling Unit
        # Name'], and so on. Measured on aivaTAPP: 10 paths with 8 flat keys becomes 42 placed ones.
        #
        # It also fixes the SHAPE. detail/schema.yaml is a DATASET-ROOT block -- allOf over the
        # modules' AnalysisIdentification plus a prov:wasGeneratedBy overlay -- and these examples
        # were typed ["ada:quickLook"] with an ada:componentType the block never declares, i.e. a
        # hasPart component demonstrating a schema that describes a Dataset. It validated only
        # because that schema requires nothing and leaves additionalProperties unset. Dataset-level
        # facts have nowhere to go in a component, which is WHY they were being flattened onto it.
        # CLAUDE.md's detail-placement rule says the dataset-root form is the correct design and the
        # descriptions calling these hasPart-item blocks are the error.
        #
        # The TAPP pairing build_detail carried as schema:measurementTechnique {@id} now lives in
        # the @id itself, ex:{tapp}-detail-{code}, which names both the technique and the column;
        # overwriting the emitter's own authored schema:measurementTechnique would re-introduce
        # exactly the hand-rolled-over-authored precedence this change removes.
        dinst = {"@context": CTX, "@id": f"ex:{tapp}-{detail_name}-{code}",
                 "@type": ["schema:Dataset", "schema:Product"],
                 **built["Dataset"]}
        # ...and re-add the UNPLACED rows only. build_example places an item at its canonical
        # path; a row with no authored path has no path to be placed at, and the flat fallback is
        # the only thing carrying its transcribed content. setdefault, not assignment: anything
        # build_example placed wins, so an authored home is never overwritten by a flat key.
        for _k, _v in build_detail(tapp, code, pc, R, pubval, PARAM_BASE, detail_name,
                                   component_types, canon_sp, unplaced_only=True,
                                   placed=_placed_scalars(built["Dataset"])).items():
            dinst.setdefault(_k, _v)
        type_instrument_tree(dinst)
        if detail_res is not None:
            conform_nested_enums(dinst, detail_res)
            ex.fill_required_types(dinst, detail_res)
            ex.fill_structural_gaps(dinst, detail_res)
        fill_required_sentinels(dinst, DETAIL_DIR)
        if detail_res is not None:
            fill_nested_required(dinst, detail_res, JTYPE_BY_PROP)
            sentinel_pinned_members(dinst, detail_res)
            type_instrument_tree(dinst)
            ex.fill_required_types(dinst, detail_res)
        ex.assign_instrument_ids(dinst)
        ex.label_defined_terms(dinst)
        ex.type_material_samples(dinst)
        idify_uri_values(dinst)
        name_unnamed_howtos(dinst, workflow_name(tapp))
        with open(os.path.join(DETAIL_DIR, f"example{detail_name}-{code}.json"),
                  "w", encoding="utf-8", newline="\n") as f:
            json.dump(dinst, f, indent=2, ensure_ascii=False)
            f.write("\n")
        detail_written.append((code, hdr_txt))

    # examples.yaml
    import yaml
    entries = [{"title": f"{tapp} example {code}",
                "content": f"{tapp} instance derived from {lbl}.",
                "prefixes": CTX,
                "snippets": [{"language": "json", "ref": f"example{tapp}-{code}.json"}]}
               for code, lbl in written]
    with open(os.path.join(TAPP_DIR, "examples.yaml"), "w", encoding="utf-8", newline="\n") as f:
        yaml.safe_dump(entries, f, sort_keys=False, allow_unicode=True, default_flow_style=False, width=1000)
    print(f"wrote {len(written)} {tapp} examples: {[c for c, _ in written]}")
    _prune(TAPP_DIR, tapp, {c for c, _ in written})

    dentries = [{"title": f"{detail_name} example {code}",
                 "content": f"{detail_name} instance derived from {lbl}.",
                 "prefixes": {"schema": "http://schema.org/", "ada": "https://ada.astromat.org/metadata/"},
                 "snippets": [{"language": "json", "ref": f"example{detail_name}-{code}.json"}]}
                for code, lbl in detail_written]
    with open(os.path.join(DETAIL_DIR, "examples.yaml"), "w", encoding="utf-8", newline="\n") as f:
        yaml.safe_dump(dentries, f, sort_keys=False, allow_unicode=True, default_flow_style=False, width=1000)
    print(f"wrote {len(detail_written)} {detail_name} examples")
    _prune(DETAIL_DIR, detail_name, {c for c, _ in detail_written})


if __name__ == "__main__":
    main()
