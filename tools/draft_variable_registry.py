#!/usr/bin/env python
"""PROTOTYPE: factor the per-technique parameter registries into shared properties and variables.

Writes `docs/variable_registry_draft.json`, as JSON-LD. Report-only -- NOTHING consumes it, no
schema changes, no generator is wired to it, and no identifier in it resolves. It exists to
answer "is this feasible, and what does it cost" with measurements instead of estimates.

WHAT THE REGISTRIES LOOK LIKE TODAY. Six collections under `_sources/registry/` hold 2077 `$defs`
between them (re-measured 2026-12-30), every one minted per consuming technique: the `$def` key
carries a technique prefix (`epma_detectionLimitDefault`) and the `@id` const is
`ada:parameter/<tapp>TAPP/<name>`. What is shared is neither of those -- it is the `schema:name`
const, the TAPP workbook's Metadata Item. 2037 defs are still carried by the technique whose def
names them (see _live_labels), under 275 distinct labels. So `Pre-Analysis Imaging and Screening`
exists 116 times over, once per technique and side that consumes it.

THE MODEL (Stephen, 2026-12-30). Three things, where the first draft of this tool had one:

  property   a `skos:Concept`: WHAT is specified -- `electronBeamAcceleratingVoltage`. Shared by
             every technique that means the same thing by it.
  variable   a `cdi:RepresentedVariable`, in CDIF's vendored `cdifDataType/cdifRepresentedVariable`
             shape: the property (`cdif:usesConcept`), a unit type (`cdif:measures`), and what
             fixes its values (see QUANTITY KIND).
  usage      each existing registry def. A procedure-side `schema:PropertyValueSpecification`
             DEFINES a variable and names its property with `cdif:usesConcept`; an analysis-side
             `schema:PropertyValue` names it with `schema:propertyID`. The two partition cleanly
             -- 705 defs carry `schema:valueName` and no `propertyID`, 1372 the reverse, 0 both,
             0 neither -- and schema.org gives `propertyID` to PropertyValue only, which is why
             the specification needs the other link.

The first draft typed the shared thing `cdi:RepresentedVariable` at `ada:variable/<name>`. That
was one layer off: what the techniques share is the property, and a variable is a property WITH
a unit type and a value domain.

A VALUE'S `@id` IS NOT ITS PROPERTY. Today the schemas pin `@id` and `schema:propertyID` to the
same IRI, so every record reporting accelerating voltage carries a node with one identifier.
Across the committed examples 218 such identifiers sit on more than one record with different
values; loaded into one graph each is a single node. The target is `@id` OPTIONAL on a value and,
where present, derived from the identifier of the node the value sits on. NOT IMPLEMENTED: no
emitter writes it. `TARGET_SHAPE` records it, with an example of each form.

IDENTIFIERS have the base `https://w3id.org/geochem/variable/` -- `property/<name>`,
`representedVariable/<name>`, `unitType/<name>`. Nothing resolves there yet. No technique goes
into a name unless two techniques use ONE name for DIFFERENT properties, and then only on the
property confined to a single technique: today that is `property/xrd/stepSize`, XRD's angular
increment, beside `property/stepSize`, the distance between map points.

QUANTITY KIND. A data type does not state one: `number` is the type of a voltage and of a current
alike. value_domain() reads what does, from the workbook row: a number with a unit gets a QUDT
quantity kind through `UNITS`; a controlled list gets its term set as the value domain and the
scale class `qudt:NominalScale`; anything else gets a data type and neither. One variable has
exactly one of the three.

QUDT has no quantity kind for a categorical value, by design: a kind is the kind of a MEASURABLE
quantity. What it has instead is its levels of measurement -- `qudt:NominalScale`, `OrdinalScale`,
`IntervalScale`, `RatioScale` -- so a term-list variable states that (Stephen, 2026-12-30). It is
written in `cdif:unitOfMeasureKind`, the one slot that says what kind of values the variable takes,
which is a STRETCH of a slot CDIF describes as a kind of unit of measure: CDIF's represented
variable has no slot for a scale. Every term list is called nominal; none has been checked for
being ordinal.

UNIT TYPE. Every variable here is given `unitType/analysis`: these are parameters and columns of a
PROCEDURE, so they describe the analysis, where the variables a dataset reports describe the
material (`draft_measured_represented_variables.py`). 13 labels sit in the workbooks' section
`2. Samples` -- `Sample Mass`, `Sample Persistent Identifier`, `Digestion Temperature` -- and may
belong to the material or to its preparation instead. They carry `unitTypeReview`; nobody has
ruled on them.

THE REAL COST IS DEFINITIONAL, NOT MECHANICAL. 24 of the 275 labels carry more than one
definition WITHIN a side (two descriptions of one concept, one per side, is correct and is not
counted). `Detection Limit` has 5 across 23 defs -- a procedure-typical estimate, a session value
in ug/g, a method detection limit at 99% confidence. That is not wording drift, and each is a
decision nobody can automate: ONE property whose definition is chosen, or SEVERAL because the
label is overloaded.

The decisions live in `docs/variable_registry_decisions.json`, and this tool now READS them:

  one-of   one property, under the decided name. The decision says which wording wins in PROSE
           ("variant 2, plus variant 1's zero convention"), so the tool does not pick: it carries
           every wording under `definitionVariants` and the instruction under `decision`.
  split    several properties. Defs are assigned by the TECHNIQUES the decision lists, never by
           its `takes_variants` indices, which are positional and renumber when a def is excluded.
           `Accelerating Voltage` becomes `electronBeamAcceleratingVoltage` (seven techniques) and
           `xRayTubeVoltage` (lab XCT).

A label with several definitions and NO decision mints nothing and is emitted under `conflicts`.
Four are in that state, and `--group-conflicts` classes all four as wording only.

NOT DONE, deliberately. The term sets are still `ada:vocab/...` identifiers. Volts carry the kind
`EnergyPerElectricCharge`, the only one checked (see UNITS). `variable_similarity.py` still labels
its nodes `ada:variable/<name>`.

Usage:
    python tools/draft_variable_registry.py                    # measure and report
    python tools/draft_variable_registry.py --write            # write docs/variable_registry_draft.json
                                                               # and the same graph as .ttl beside it
    python tools/draft_variable_registry.py --group-conflicts  # triage every conflict, decided or not
"""
import argparse
import collections
import io
import json
import os
import re
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "variable_registry_draft.json")
OUT_TTL = os.path.join(ROOT, "docs", "variable_registry_draft.ttl")
DECISIONS = os.path.join(ROOT, "docs", "variable_registry_decisions.json")

# Where the registry is to be served. NOTHING RESOLVES HERE YET: w3id.org has no `geochem`
# redirect, and adding one is a separate, deliberate step.
BASE = "https://w3id.org/geochem/variable/"

# Every collection build_tapp writes a parameter or column def into. The side is derived PER DEF
# from which identity property it carries, never from the collection: monitoredPropertyColumns
# holds 62 procedure-side defs and 1 analysis-side one, so a per-collection assumption mis-sides
# that one.
COLLECTIONS = ("parameterTemplates", "parameterValues", "targetSpeciesColumns",
               "monitoredPropertyColumns", "targetMaterialColumns", "reportedPropertyColumns")


# The workbooks' own section headers, which are rows carrying a string in `Metadata Item` and
# nothing else. `schema_path_emitter._load_rows` already recognises and skips them
# (`re.match(r"^\d+\.\s", item)`), so they are structure rather than fields.
#
# 252 Purpose texts cite a section by its NUMBER -- "also recorded in the Group 1 coupling
# fields", "documented in Group 3 and Group 4" -- which is meaningless to anyone reading a
# definition outside the workbook it came from. Substituting the section name makes the reference
# say something, which is the point even though it does not become a resolvable link.
#
# Derived from all 61 workbooks on 2026-10-23, not assumed: sections 1-6 are IDENTICAL in every
# one. Section 7 exists in exactly two (`EBSD Acquisition and Indexing`, `STEM Acquisition`) and
# is therefore technique-specific, which is why it is absent here -- and no definition cites a
# Group 7, nor a Group 5, so every one of the 252 references resolves against this map alone.
# Re-derive with: for each TAPP, scan tapp_source.rows() for `Metadata Item` matching ^(\d+)\.\s
_SECTIONS = {
    "1": "Procedure Identification",
    "2": "Samples",
    "3": "Instrument & Software",
    "4": "Measurement Information",
    "5": "Data Processing",
    "6": "Quality Control & Uncertainty",
}


def resolve_group_refs(text):
    """Replace `Group N` with the workbook section name N refers to. See _SECTIONS."""
    return re.sub(r"\bGroup\s+(\d+)\b",
                  lambda m: _SECTIONS.get(m.group(1), m.group(0)), text or "")


# Label names that still contain `Analyte` and are PROTECTED from the sweep below. A definition
# citing one of these is citing a name, and rewriting a name invents a reference. Three of them
# have no current workbook row at all -- `Analyte Estimation Method` is `Target Species Estimation
# Method` today and `Mass Resolution per Analyte` is `Mass Resolution Assignment` -- so their defs
# look like residue from an earlier delivery, but a full regeneration reproduces them, so they are
# derived from something not yet located. Protected either way: the sweep is not the place to
# resolve that.
# British/American spelling, as an EXPLICIT word list derived from the corpus rather than a
# generic suffix rule. American chosen (Stephen, 2026-10-23, "use volatilization");
# `volatilisation` vs `volatilization` was the whole of the difference between the SEM and EPMA
# readings of Time-Dependent Intensity Correction.
#
# A generic `ising -> izing` rule stood here first and was WRONG: it rewrites `arising` to
# `arizing`. That did no visible damage while these patterns only fed the equality test, but it
# would have corrupted emitted text the moment the sweep began applying them. Only three words in
# the whole corpus carry the -isation/-ised/-ising axis -- characterisation x118, volatilisation
# x6, linearisation x1 -- so enumerating them is both safe and auditable.
#
# `metres -> meter` and `centre -> center` stood here too and are deliberately absent: those are
# unit names (micrometres x19, nanometres x6, millimetres x4) and a term of art
# (`centre-to-centre`), a different axis from a spelling convention, and nobody has ruled on them.
_SPELLING = (
    (r"\bvolatilisation\b", "volatilization"),
    (r"\bcharacterisation\b", "characterization"),
    (r"\blinearisation\b", "linearization"),
)

_PROTECTED = (
    "Per-Analyte Calibration Strategy",
    "Mass Resolution per Analyte",
    "Analyte Estimation Method",
    "Technique per Analyte",
)


def canonicalise(text):
    """Definition text with `analyte` swept to `target species`, and section numbers resolved.

    `target species` REPLACED `analyte` in recent TAPP updates (Stephen, 2026-10-23), so this
    applies the surviving term to the text a consumer reads. It is a CONSUMER-SIDE sweep by
    necessity: the definitions come from the TAPP workbooks (`build_tapp` takes `desc` straight
    from the row) and those are read-only to this repo, so the only alternative is upstream.
    The sidecars cannot carry it either -- they have no text column at all.

    Two things it deliberately does NOT do. It does not touch label NAMES, only prose: 16
    definitions cite `the Analyte field`, which has no row today, and sweeping the prose repoints
    those to `the Target Species field` -- but rewriting a name that still exists would invent a
    dangling reference, which is why _PROTECTED is masked out first. And it preserves case, so a
    mid-sentence `analyte` and a cited `Analyte` both land correctly.
    """
    text = text or ""
    masks = {}
    for i, name in enumerate(_PROTECTED):
        if name in text:
            key = "\x00%d\x00" % i
            masks[key] = name
            text = text.replace(name, key)

    def sub(m):
        w = m.group(0)
        return "Target Species" if w[:1].isupper() else "target species"

    text = re.sub(r"\bAnalytes?\b|\banalytes?\b", sub, text)
    for key, name in masks.items():
        text = text.replace(key, name)

    # American spelling, decided for `volatilization` (Stephen, 2026-10-23) and applied to the
    # whole -isation axis for consistency: leaving `normalization` x62 beside `characterisation`
    # x118 in one registry is the inconsistency this exists to remove. Only the three words
    # enumerated in _SPELLING are touched -- see the note there on why a generic suffix rule is
    # not safe, and why the metre/centre axis is excluded.
    for pat, rep in _SPELLING:
        text = re.sub(pat, rep, text)
    return resolve_group_refs(text)


def _camel(label):
    """A stable @id token from a workbook label. Lower camel, per the repo's naming decision.

    A trailing optional-plural `(s)` is dropped rather than folded in: four labels carry one
    (`Data Processing Software(s)`, `Background Position(s)`, `EDS Calibration Standard(s)`,
    `Spectroscopic Detector(s)`) and keeping it yields `dataProcessingSoftwareS`, which reads as
    a typo. Verified not to collide with any other label's token after stripping. Parentheses
    elsewhere hold an acronym or a qualifier and ARE folded in, which is why this is a suffix
    rule and not a general paren rule.
    """
    label = re.sub(r"\(s\)\s*$", "", label, flags=re.I)
    parts = [p for p in re.split(r"[^0-9A-Za-z]+", label) if p]
    if not parts:
        return "unnamed"
    head = parts[0]
    head = head.lower() if head.isupper() and len(head) > 1 else head[:1].lower() + head[1:]
    return head + "".join(p[:1].upper() + p[1:] for p in parts[1:])


def _live_labels():
    """`is_live(tapp, label)` -- does this technique still carry this Metadata Item?

    PER TECHNIQUE, which is the whole of the question. One pooled set of labels across all 61
    workbooks answers "does any technique still carry this", and a def belongs to exactly one
    technique, so the pooled answer keeps a def alive on the strength of a DIFFERENT technique's
    row. Measured 2026-11-22: 3 defs read live that way -- `Dwell Time per Mass` in laMcicpmsTAPP
    and laMcicpmsUPbTAPP, `Beam Current` in semFibsemTAPP -- each absent from its own workbook and
    present in others'. `Dwell Time per Mass` appears in exactly 6 workbooks, every one of them
    single-collector (la/solution Q and SF ICP-MS), so its absence from the multi-collector tables
    is a property of the instrument rather than a gap: a multi-collector measures all masses at
    once and has no per-mass dwell. Pooling asserted the opposite.

    `registry/` is `isTypeLibrary`, so a def whose row has been renamed away is not removed -- it
    simply stops being referenced. Measured 2026-10-23: 37 of the 1893 defs (2.0%) carry a label
    present in neither the current workbooks nor the module sidecars, and nothing outside
    `registry/` references any of them -- 0 hits across every tapp/, detail/ and profile/ schema,
    resolved or otherwise. They are inert, which is why no gate notices them.

    They are NOT inert to this prototype, though, which counted them as variables. They produced
    3 phantom conflicts and 4 phantom "duplicate label pairs" -- every pair turning out to be a
    retired label sitting beside its replacement (`Analyte Estimation Method` beside `Target
    Species Estimation Method`, `Isobaric Interference Corrections Applied` beside `Spectral
    Interference Corrections Applied`). So the filter exists to keep the measurement honest, not
    to fix anything in the schemas.

    Module sidecar labels stay POOLED, deliberately: a module composes into many techniques, so a
    label a module places is live wherever it lands, and narrowing it would need the per-technique
    module membership rather than the label alone. Neither of the two labels above appears in any
    module sidecar, so the pooled fallback does not reach them.

    Matched case- and space-insensitively: checked for re-casing drift and found none, but an
    exact match would report a re-cased label as retired, which is a failure mode worth not
    having.

    FAILS OPEN for a technique whose workbook could not be read. Pooling masked an unreadable
    workbook behind the other 60; per-technique, an empty label set would mark every one of that
    technique's defs retired -- a load failure reported as a measurement, which is the shape
    docs/SILENT_SUCCESS.md exists to break. An unreadable technique is named on stderr instead.
    """
    def key(s):
        return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()

    import csv
    import glob
    import build_tapp as bt
    import tapp_source

    per_tapp, pooled, facts = {}, {}, {}
    for tapp in sorted(bt.TAPP_CONFIGS):
        try:
            bt.configure(tapp)
            rows = tapp_source.rows(bt.XLSX)
        except Exception as exc:
            sys.stderr.write("WARN  %s: workbook unreadable (%s); its defs fail OPEN\n"
                             % (tapp, exc))
            continue
        labels = per_tapp.setdefault(tapp, {})
        header = [bt.norm(c).lower() for c in rows[0]]
        dcol = header.index("data type") if "data type" in header else None
        section = None
        for r in rows[1:]:
            item = bt.norm(r[0]) if r else ""
            m = re.match(r"^(\d+)\.\s", item)
            if m:
                section = m.group(1)
            elif item:
                labels.setdefault(key(item), item)
                # What the technique's own row says, for the value domain and the unit type.
                # The registry def does not carry either: see value_domain() and unit_type().
                facts.setdefault((tapp, key(item)), {
                    "dataTypeText": (bt.norm(r[dcol]) if dcol is not None and len(r) > dcol
                                     else ""),
                    "section": section})
    for f in glob.glob(os.path.join(ROOT, "docs", "modules", "Module_*.schemapaths.csv")):
        for r in csv.DictReader(io.open(f, encoding="utf-8-sig")):
            item = (r.get("Metadata Item") or "").strip()
            if item:
                pooled.setdefault(key(item), item)

    def is_live(tapp, label):
        k = key(label)
        return k in pooled or tapp not in per_tapp or k in per_tapp[tapp]

    def row_facts(tapp, label):
        return facts.get((tapp, key(label)), {})

    return is_live, row_facts


def load_defs():
    """Every registry $def, with the fields a variable registry would need from it."""
    is_live, row_facts = _live_labels()
    out = []
    for coll in COLLECTIONS:
        path = os.path.join(ROOT, "_sources", "registry", coll, "schema.yaml")
        doc = yaml.safe_load(io.open(path, encoding="utf-8")) or {}
        for key, sub in (doc.get("$defs") or {}).items():
            props = sub.get("properties") or {}

            def const(name, _p=props):
                return (_p.get(name) or {}).get("const")

            tapp = (const("@id") or "//").split("/")[1]
            row = row_facts(tapp, const("schema:name"))
            out.append({
                "collection": coll,
                "def": key,
                # The side is the identity property, measured per def. See COLLECTIONS.
                "side": "analysis" if "schema:propertyID" in props else "procedure",
                "id": const("@id"),
                # Every @id in these six collections is `<ns>/<tapp>/<name>` -- 1906 of 1906, and
                # the 61 technique segments are exactly TAPP_CONFIGS, so this is the def's own
                # technique and not a guess. The $def key prefix agrees, but the @id is the
                # generated identity, so it is the one to read.
                "tapp": tapp,
                # The technique without the generator's `TAPP` suffix, which is how
                # docs/variable_registry_decisions.json names one.
                "technique": re.sub(r"TAPP$", "", tapp),
                "name": const("schema:name"),
                # Canonicalised here, so every consumer of a definition -- the conflict triage as
                # well as the emitted registry -- sees the same text.
                "definition": canonicalise((sub.get("description") or "").strip()),
                "dataType": const("ada:dataType"),
                "unitText": const("schema:unitText"),
                "termSet": (const("schema:inDefinedTermSet") or {}).get("@id"),
                # The workbook row's Data Type cell and section number, for this technique.
                "dataTypeText": row.get("dataTypeText") or "",
                "section": row.get("section"),
                # Does THIS TECHNIQUE still carry a row with this label? See _live_labels.
                "live": is_live(tapp, const("schema:name")),
            })
    return out


# Unit text, as the workbooks' Data Type column writes it, to (QUDT unit, QUDT quantity kind).
# Every pair was checked on 2026-12-30: the unit against the QUDT unit list cached in
# CDIF4EOSC/cdif-repository-integrator (`cli/qudt_units_cache.json`), the kind against I-ADOPT's
# unit-to-property lookup (`terminologies/data/unit2property/qudt.csv`). A unit text that is not
# here keeps its text and gets no kind -- report() lists them.
#
# Volts read `EnergyPerElectricCharge` because that is the only kind the lookup gives for
# unit:V and unit:KiloV. QUDT may well have a `Voltage` kind; it was not verified, so it is not
# asserted.
#
# The last two rows state a CHOICE of units of one kind. The kind is known and no single unit is,
# which is the case this table exists to show: the kind does not depend on the unit chosen.
UNITS = {
    "s": ("SEC", "Time"),
    "ms": ("MilliSEC", "Time"),
    "ns": ("NanoSEC", "Time"),
    "L/min": ("L-PER-MIN", "VolumeFlowRate"),
    "mL/min": ("MilliL-PER-MIN", "VolumeFlowRate"),
    "\u00b5m": ("MicroM", "Length"),
    "mm": ("MilliM", "Length"),
    "nm": ("NanoM", "Length"),
    "nA": ("NanoA", "ElectricCurrent"),
    "\u00b5A": ("MicroA", "ElectricCurrent"),
    "kV": ("KiloV", "EnergyPerElectricCharge"),
    "V": ("V", "EnergyPerElectricCharge"),
    "W": ("W", "Power"),
    "mJ": ("MilliJ", "Energy"),
    "Hz": ("HZ", "Frequency"),
    "degrees": ("DEG", "Angle"),
    "deg": ("DEG", "Angle"),
    "\u00b0": ("DEG", "Angle"),
    "mrad": ("MilliRAD", "Angle"),
    "\u00b0C": ("DEG_C", "Temperature"),
    "K": ("K", "Temperature"),
    "%": ("PERCENT", "DimensionlessRatio"),
    "g": ("GM", "Mass"),
    "mbar": ("MilliBAR", "ForcePerArea"),
    "\u00b5g/L": ("MicroGM-PER-L", "MassDensity"),
    "J cm\u207b\u00b2": ("J-PER-CentiM2", "EnergyPerArea"),
    "pA or nA": (None, "ElectricCurrent"),
    "\u00b5L/min or mL/min": (None, "VolumeFlowRate"),
}


def value_domain(d):
    """(class, unit text) for one def: WHICH of three things fixes the values it can take.

    This is the answer to "what states the quantity kind". A data type does not: `number` is
    the type of a voltage and of a current alike. Three different things do the job, and a
    variable has exactly one of them:

      quantity     a number WITH A UNIT. The unit fixes the quantity kind (kV -> a potential),
                   so the kind goes in `cdif:unitOfMeasureKind` and the unit beside it.
      terms        a controlled list. The list is the value domain, so it goes in
                   `cdif:takesSubstantiveValuesFrom`. There is no quantity kind to state, so
                   the variable states its SCALE instead: `qudt:NominalScale`.
      everything   else -- a bare number, text, an identifier -- has neither. Only
                   `cdif:hasIntendedDataType` is written and no kind is claimed.

    Read from the technique's own workbook row, because the registry def carries a unit on 53
    of 2077 defs and the Data Type column carries one on every numeric row that has one. A
    label's Data Type text is identical in every technique that carries it (measured
    2026-12-30: 0 of 275 labels differ), so this is a property of the label in practice.
    """
    text = d.get("dataTypeText") or ""
    base = re.sub(r"\s*\(.*", "", text).strip().lower()
    m = re.search(r"\(([^)]*)\)", text)
    unit = m.group(1).strip().replace("\u03bc", "\u00b5") if m else None
    if base.startswith(("numeric", "integer")):
        if unit or "unit" in base:
            return "quantity", unit
        return "number", None
    if base.startswith("controlled list") or d.get("termSet"):
        return "terms", None
    if base.startswith("uri"):
        return "identifier", None
    if base.startswith("text"):
        return "text", None
    return "unstated", None


def load_decisions():
    """{workbook label: decision} from docs/variable_registry_decisions.json.

    The decisions are what make "no technique in an identifier unless two techniques use one
    name for different properties" something a tool can apply: which labels ARE two properties
    is a ruling, recorded there, and nothing derives it.
    """
    doc = json.load(io.open(DECISIONS, encoding="utf-8"))
    return {d["conflict"]: d for d in doc["decisions"]}


def _label_from_token(token):
    """`electronBeamAcceleratingVoltage` -> `Electron Beam Accelerating Voltage`."""
    words = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", token)
    return words[:1].upper() + words[1:]


def build(defs, decisions):
    """(properties, variables, conflicts), grouped on the workbook label.

    `properties` and `variables` are ordered {IRI: node}. A property is the shared concept; a
    variable is that property with a unit type and a value domain. `conflicts` are the labels
    that carry more than one definition and have no decision recorded: they mint nothing.
    """
    import draft_measured_represented_variables as dmrv

    by_name = collections.defaultdict(list)
    for d in defs:
        # Retired usages are EXCLUDED, not silently dropped: main() reports them under
        # `retired_usages` with their def counts and techniques. A silent skip is lost coverage,
        # which is the habit docs/SILENT_SUCCESS.md exists to break.
        if d["name"] and d.get("live", True):
            by_name[d["name"]].append(d)

    properties, variables, conflicts = collections.OrderedDict(), collections.OrderedDict(), []
    pending = []
    for name in sorted(by_name):
        rows = by_name[name]
        variants = collections.defaultdict(list)
        for r in rows:
            variants[r["definition"]].append(r["def"])

        # Does the divergence reduce to the side split? Two descriptions of one concept, one per
        # side, is CORRECT -- it is the level distinction, not a disagreement. Anything beyond
        # that is a genuine conflict.
        per_side = {s: {r["definition"] for r in rows if r["side"] == s}
                    for s in ("procedure", "analysis")}
        side_only = all(len(v) <= 1 for v in per_side.values())
        contested = len(variants) > 1 and not side_only
        decision = decisions.get(name)

        def conflict(why, rows=rows, variants=variants):
            conflicts.append({
                "proposed@id": BASE + "property/" + _camel(name),
                "schema:name": name,
                "defs": len(rows),
                "why": why,
                "variants": [{"definition": d, "defs": sorted(ks)}
                             for d, ks in sorted(variants.items(), key=lambda kv: -len(kv[1]))],
            })

        # One group per property this label resolves to: (token, rows, decided variable or None).
        if decision and len(decision["variables"]) > 1:
            # SPLIT: the label names several properties. Assigned by TECHNIQUE, which the
            # decision records and which is stable; its `takes_variants` indices are positional
            # and renumber whenever a def is excluded.
            groups, taken = [], set()
            for v in decision["variables"]:
                mine = [r for r in rows if r["technique"] in (v.get("techniques") or ())]
                taken.update(id(r) for r in mine)
                if mine:
                    groups.append((v["@id"].rsplit("/", 1)[-1], mine, v))
            left = [r for r in rows if id(r) not in taken]
            if left:
                # A technique the decision does not name. Reported, never guessed into a group.
                lv = collections.defaultdict(list)
                for r in left:
                    lv[r["definition"]].append(r["def"])
                conflict("a SPLIT is decided for this label, but these defs belong to a technique "
                         "the decision does not name", left, lv)
        elif decision:
            groups = [(decision["variables"][0]["@id"].rsplit("/", 1)[-1], rows,
                       decision["variables"][0])]
        elif contested:
            # Emitted as a QUESTION, not a property. Taking the most common definition here would
            # bury four other readings of `Detection Limit` behind a majority vote.
            conflict("more than one definition within a single side and no decision recorded, so "
                     "this label is either several properties or needs one definition chosen")
            continue
        else:
            groups = [(_camel(name), rows, None)]

        pending.extend((name, token, grows, decided, decision, len(groups) > 1)
                       for token, grows, decided in groups)

    # TWO LABELS, ONE NAME. `Step Size` is XRD's angular increment in degrees 2-theta, and the
    # decided name for `Step Size / Pixel Size` is also `stepSize`, the distance between map
    # points in EPMA and SEM. Different properties, so this is the one case where a technique
    # goes into an identifier -- and only on the property confined to a single technique, because
    # that is the only one a technique can name. Two multi-technique properties colliding is a
    # naming decision nobody has made, and is refused.
    by_token = collections.defaultdict(list)
    for g in pending:
        by_token[g[1]].append(g)
    scoped = {}
    for token, same in by_token.items():
        if len(same) > 1:
            wide = [g for g in same if len({r["technique"] for r in g[2]}) > 1]
            if len(wide) > 1:
                raise SystemExit("two properties in several techniques each resolve to `%s`: %s. "
                                 "Record a name for one in %s" % (
                                     token, ", ".join(g[0] for g in wide), DECISIONS))
            for g in same:
                if g not in wide:
                    scoped[id(g)] = (g[2][0]["technique"],
                                     sorted(o[0] for o in same if o is not g))

    for g in pending:
        name, token, grows, decided, decision, split = g
        if id(g) in scoped:
            token = "%s/%s" % (scoped[id(g)][0], token)
        pid = BASE + "property/" + token
        if pid in properties:
            raise SystemExit("two labels resolve to one property identifier: %s" % pid)
        prop = {
            "@id": pid,
            "@type": ["skos:Concept"],
            "skos:inScheme": {"@id": BASE + "properties"},
            # A split label cannot be the preferred label of both halves. The label is then
            # derived from the decided token and the workbook's label kept as an alternative.
            "skos:prefLabel": _label_from_token(token) if split else name,
        }
        # The same label again for a reader that looks for rdfs:label and not SKOS, and an
        # EMPTY note: a slot for content a person adds later. Nothing fills it here.
        prop["rdfs:label"] = prop["skos:prefLabel"]
        prop["skos:note"] = ""
        if split:
            prop["skos:altLabel"] = name
        if id(g) in scoped:
            prop["scopedToTechnique"] = ("%s also resolves to this name, and is a different "
                                         "property" % ", ".join(scoped[id(g)][1]))
        texts = collections.Counter(r["definition"] for r in grows if r["definition"])
        sides = {s: sorted({r["definition"] for r in grows if r["side"] == s and r["definition"]})
                 for s in ("procedure", "analysis")}
        if len(texts) == 1:
            prop["skos:definition"] = next(iter(texts))
        elif all(len(v) <= 1 for v in sides.values()):
            # The only divergence is the side split. Both readings are kept, keyed by side,
            # and no one of them is written as THE definition.
            prop["definitionBySide"] = {s: v[0] for s, v in sides.items() if v}
        elif texts:
            # Several wordings and a decision that says which one in PROSE. The tool does not
            # turn that prose into a pick; it carries the wordings and the instruction.
            prop["definitionVariants"] = [{"definition": t, "defs": n}
                                          for t, n in texts.most_common()]
        if decided:
            prop["decision"] = {k: v for k, v in (
                ("decision", decision["decision"]),
                ("decided_by", decision.get("decided_by")),
                ("definition_from", decided.get("definition_from")),
                ("blocked_on", decision.get("blocked_on"))) if v}
        properties[pid] = prop

        # ---- the variable: this property, a unit type, a value domain ----
        domains = collections.Counter(value_domain(r) for r in grows)
        (klass, unit), _ = domains.most_common(1)[0]
        vid = BASE + "representedVariable/" + token
        var = {
            "@id": vid,
            "@type": ["cdi:RepresentedVariable"],
            "schema:name": prop["skos:prefLabel"],
            "cdif:usesConcept": [{"@id": pid}],
            # Every def here is a parameter or a column of a PROCEDURE, so it describes the
            # analysis. See UNIT TYPE in the module docstring for the 14 labels this may be
            # wrong for.
            "cdif:measures": {"@id": BASE + "unitType/analysis"},
            "valueDomain": klass,
            "usageCount": len(grows),
            "usages": [{"currentId": r["id"], "def": r["def"], "collection": r["collection"],
                        "side": r["side"], "technique": r["technique"]}
                       for r in sorted(grows, key=lambda r: r["def"])],
        }
        if len(domains) > 1:
            var["valueDomainDisagrees"] = sorted("%s %s" % (k, u or "") for k, u in domains)
        if klass == "quantity":
            qunit, kind = UNITS.get(unit, (None, None))
            if kind:
                var["cdif:unitOfMeasureKind"] = {"@id": "quantitykind:" + kind}
            if qunit:
                var["cdif:describedUnitOfMeasure"] = {"@id": "unit:" + qunit}
            if unit:
                var["cdif:simpleUnitOfMeasure"] = unit
        elif klass == "terms":
            # Not a quantity, so no quantity kind: the level of measurement instead. See
            # QUANTITY KIND in the module docstring for why it sits in this slot.
            var["cdif:unitOfMeasureKind"] = {"@id": "qudt:NominalScale"}
            # CDIF's slot takes ONE value domain. No label names two term sets today (measured
            # 2026-12-30); if one ever does, it is reported and the slot is left empty.
            sets = sorted({r["termSet"] for r in grows if r["termSet"]})
            if len(sets) == 1:
                var["cdif:takesSubstantiveValuesFrom"] = {"@id": sets[0]}
            elif sets:
                var["termSets"] = sets
        # Likewise one data type. Where the procedure-side defs disagree the types are
        # reported and none is asserted.
        dtypes = sorted({r["dataType"] for r in grows if r["dataType"]})
        if len(dtypes) == 1:
            var["cdif:hasIntendedDataType"] = dtypes[0]
        elif dtypes:
            var["dataTypes"] = dtypes
        if any(r["section"] == "2" for r in grows):
            var["unitTypeReview"] = "the workbook files this under 2. Samples"
        variables[vid] = var

    unit_types = [{"@id": BASE + "unitType/" + key, "@type": ["cdi:UnitType"], "schema:name": nm,
                   "cdif:definition": definition, "rdfs:seeAlso": {"@id": see}}
                  for key, (nm, definition, see) in sorted(dmrv.UNIT_TYPES.items())
                  if key == "analysis"]
    return properties, variables, conflicts, unit_types


# ---------------------------------------------------------------------------
# Conflict triage
#
# The 29 within-side conflicts are not one kind of problem, and treating them as one would put a
# spelling difference in the same queue as two different physical measurands. The classes below
# are ordered by how much judgement they need, and the first two need NONE.
#
# This is TRIAGE, not a verdict: it narrows what a person has to read, and the hardest classes are
# deliberately the ones it refuses to resolve.
# ---------------------------------------------------------------------------

# Applied to both definitions before comparing them. If two definitions become equal under
# normalisation, they never disagreed -- the vocabulary did.
_NORMALISERS = _SPELLING + (
    # The analyte / target-species axis. These name the same set -- several sidecar rows say so
    # outright ("one per analyte, these being the same set"). It is the entire difference for
    # Calibration Factor and Determination Method (59 defs, the largest conflict in the registry)
    # and for Mass Resolution Assignment.
    #
    # NORMALISE TOWARD `target species`: it REPLACED `analyte` in recent TAPP updates (Stephen,
    # 2026-10-23), so `analyte` is the retired term. The direction does not change WHICH conflicts
    # are detected -- this normaliser only answers "does the difference vanish", which is symmetric
    # -- but it records which term survives, and the first version of this list pointed the wrong
    # way. That matters when the normalisation is applied to the sidecars, and it matters for
    # choosing a surviving wording, because MAJORITY COUNT GETS IT BACKWARDS here: Calibration
    # Factor's `analyte` variant has 45 defs against `target species`' 14, since the 45 are the
    # un-migrated long tail of techniques and the 14 are the migrated core. Measured 2026-10-23:
    # 155 defs say target species, 73 say analyte, and 45 of those 73 are that one row.
    (r"\banalytes?\b", "target species"), (r"\btarget-species\b", "target species"),
)

_SIGNALS = (
    # A different physical measurand or signal chain -- the strongest case for SPLITTING a label
    # into several RepresentedVariables rather than reconciling one definition.
    ("different measurand",
     {"bremsstrahlung", "polychromatic", "tube", "ion-beam", "fib-sem", "milling",
      "d-stem", "stem-eels"}),
     # `magnet` and `sector` were here and are NOT measurand signals: a sector-field magnet is the
     # instrument performing the SAME measurement. Including them mis-split Mass Resolution per
     # Analyte, whose variants differ only in how much mechanism they describe.
    # A different statistic for the same quantity. Genuinely contested: a method detection limit
    # at 99% confidence is not a procedure-typical estimate, and no normalisation reconciles them.
    ("different statistic",
     {"confidence", "reproducibility", "deviation", "sd", "se", "ci", "statistics"}),
    # Same quantity, different unit convention. Units belong on the USAGE
    # (cdif:describedUnitOfMeasure), not in the shared definition.
    ("unit convention",
     {"kev", "kv", "kilovolts", "nanoamperes", "microseconds", "milliseconds", "ms",
      "micrometres", "micrometers", "nanometres", "wt%", "ng", "g/g", "g/l", "percent"}),
    # An applicability restriction rather than a different concept -- also usage-level.
    ("scope conditional", {"applicable", "mandatory", "required", "n/a", "unless"}),
)

_STOP = set("""a an and are as at be been both but by can each either for from had has have how
if in into is it its may more must no none not of on one only or other over per rather same see
so some such than that the their then there these they this those to under use used using was
were what when where whether which while who with would""".split())


def classify(variants):
    """(class, note) for one conflict's variants. See _SIGNALS for what each class means."""
    def norm(t):
        t = t.lower()
        for pat, rep in _NORMALISERS:
            t = re.sub(pat, rep, t)
        # Hyphens are KEPT. Stripping them split `mc-icp-ms` into `mc icp ms`, and the
        # stray `ms` matched the millisecond unit signal -- so Interfering Species and Isobaric
        # Interference Corrections Applied were both triaged as a unit-convention difference on
        # the strength of a mass-spectrometer acronym.
        return re.sub(r"[^a-z0-9%/ -]+", " ", t)

    def words(t):
        return set(re.findall(r"[a-z0-9][a-z0-9%/-]*", norm(t)))

    texts = [v["definition"] for v in variants]
    # Equal after normalisation? Then the definitions never disagreed.
    if len({re.sub(r"\s+", " ", norm(t)).strip() for t in texts}) == 1:
        return "terminology drift", "identical once spelling and analyte/target-species are normalised"

    sets = [words(t) for t in texts]
    common = set.intersection(*sets)
    differing = (set.union(*sets) - common) - _STOP
    if not differing:
        return "wording only", "no content word distinguishes them"
    for name, signal in _SIGNALS:
        hit = sorted(differing & signal)
        if hit:
            return name, "distinguished by: " + ", ".join(hit[:6])
    # One variant's content is a superset of the others': the same concept, said at more length.
    if any(all(s <= big for s in sets) for big in sets):
        return "elaboration", "one variant's wording contains the others'"
    return "unclassified", "differs in substantive wording with no signal term"


def group_conflicts(conflicts):
    """Conflicts bucketed by class, worst-to-triage last."""
    order = ["terminology drift", "wording only", "elaboration", "unit convention",
             "scope conditional", "different statistic", "different measurand", "unclassified"]
    out = collections.OrderedDict((k, []) for k in order)
    for c in conflicts:
        cls, note = classify(c["variants"])
        c = dict(c, triage=cls, triage_note=note)
        out[cls].append(c)
    return collections.OrderedDict((k, v) for k, v in out.items() if v)


_VERDICT = {
    "terminology drift": "ONE variable, no decision needed -- normalise the wording in the sidecars",
    "wording only": "ONE variable, no decision needed -- keep the fullest definition",
    "elaboration": "ONE variable -- keep the fullest definition, move technique detail to the usage",
    "unit convention": "ONE variable -- units belong on the usage, not the definition",
    "scope conditional": "ONE variable -- the restriction belongs on the usage",
    "different statistic": "DECISION NEEDED -- these are different quantities under one label",
    "different measurand": "SPLIT -- a different device or signal chain, so several variables",
    "unclassified": "READ IT -- no signal term; a person has to judge",
}


def retired_usages(defs):
    """{label: {"defs": n, "techniques": [...], "live_elsewhere": bool}} for the excluded defs.

    A USAGE is excluded, not a label: liveness is per technique (see _live_labels), so a label can
    be retired for laMcicpmsTAPP and current everywhere else. `live_elsewhere` is that distinction
    and it is the only actionable part -- a label no workbook carries is residue from an earlier
    delivery, whereas one that is live elsewhere is a def minted for a technique whose table does
    not have the row.
    """
    out = {}
    live_names = {d["name"] for d in defs if d["name"] and d.get("live", True)}
    for d in defs:
        if d["name"] and not d.get("live", True):
            e = out.setdefault(d["name"], {"defs": 0, "techniques": set(),
                                           "live_elsewhere": d["name"] in live_names})
            e["defs"] += 1
            e["techniques"].add(d["tapp"])
    return collections.OrderedDict(
        (n, {"defs": e["defs"], "techniques": sorted(e["techniques"]),
             "live_elsewhere": e["live_elsewhere"]})
        for n, e in sorted(out.items(), key=lambda kv: (-kv[1]["defs"], kv[0])))


def report(defs, properties, variables, conflicts):
    sides = collections.Counter(d["side"] for d in defs)
    retired = retired_usages(defs)
    names = {d["name"] for d in defs if d["name"] and d.get("live", True)}
    if retired:
        print("retired USAGES excluded               : %d defs across %d label(s)"
              % (sum(e["defs"] for e in retired.values()), len(retired)))
        for n, e in retired.items():
            where = (", ".join(e["techniques"]) if e["live_elsewhere"]
                     else "no workbook carries it")
            print("    %-46s %d defs  (%s)" % (n[:46], e["defs"], where[:64]))
        print()
    live = sum(1 for d in defs if d["name"] and d.get("live", True))
    used = sum(v["usageCount"] for v in variables.values())
    decided = [p for p in properties.values() if "decision" in p]
    print("registry $defs                       : %d (%d live)" % (len(defs), live))
    print("  procedure side (schema:valueName)  : %d" % sides["procedure"])
    print("  analysis side  (schema:propertyID) : %d" % sides["analysis"])
    print("distinct workbook labels             : %d" % len(names))
    print("properties minted                    : %d" % len(properties))
    print("  named by a recorded decision       : %d (%d from a split label)"
          % (len(decided), sum(1 for p in decided if "skos:altLabel" in p)))
    print("  with several wordings, none picked : %d"
          % sum(1 for p in properties.values() if "definitionVariants" in p))
    print("labels blocked, no decision recorded : %d" % len(conflicts))
    print("\nlive defs placed under a minted property : %d of %d (%.0f%%); the rest sit under "
          "the blocked labels" % (used, live, 100.0 * used / max(live, 1)))

    print("\nrepresented variables                : %d, all with unit type Analysis"
          % len(variables))
    klass = collections.Counter(v["valueDomain"] for v in variables.values())
    for k, n in klass.most_common():
        print("    %-12s %4d" % (k, n))
    quant = [v for v in variables.values() if v["valueDomain"] == "quantity"]
    print("  a quantity, with a quantity kind   : %d of %d"
          % (sum(1 for v in quant if "cdif:unitOfMeasureKind" in v), len(quant)))
    kinds = collections.Counter(v["cdif:unitOfMeasureKind"]["@id"].split(":")[1]
                                for v in quant if "cdif:unitOfMeasureKind" in v)
    print("    " + ", ".join("%s %d" % kv for kv in kinds.most_common()))
    nounit = sorted(v["schema:name"] for v in quant if "cdif:simpleUnitOfMeasure" not in v)
    unmapped = collections.Counter(v["cdif:simpleUnitOfMeasure"] for v in quant
                                   if "cdif:simpleUnitOfMeasure" in v
                                   and "cdif:unitOfMeasureKind" not in v)
    print("  a quantity whose row names no unit : %d" % len(nounit))
    print("  unit text with no kind in UNITS    : %s"
          % (", ".join("%s (%d)" % kv for kv in unmapped.most_common()) or "none"))
    terms = [v for v in variables.values() if v["valueDomain"] == "terms"]
    print("  a term list, naming its term set   : %d of %d"
          % (sum(1 for v in terms if "cdif:takesSubstantiveValuesFrom" in v), len(terms)))
    print("  a term list, on qudt:NominalScale  : %d of %d"
          % (sum(1 for v in terms
                 if v.get("cdif:unitOfMeasureKind") == {"@id": "qudt:NominalScale"}), len(terms)))
    print("  value domain differs among usages  : %d"
          % sum(1 for v in variables.values() if "valueDomainDisagrees" in v))
    review = sorted(v["schema:name"] for v in variables.values() if "unitTypeReview" in v)
    print("  unit type to review (2. Samples)   : %d" % len(review))

    print("\nmost-reused properties:")
    for vid, n in sorted(((v["cdif:usesConcept"][0]["@id"][len(BASE):], v["usageCount"])
                          for v in variables.values()), key=lambda kv: -kv[1])[:8]:
        print("   %-52s %d usages" % (vid[:52], n))
    if conflicts:
        print("\nblocked -- each needs a decision in %s, worst first:"
              % os.path.relpath(DECISIONS, ROOT).replace(os.sep, "/"))
        for c in sorted(conflicts, key=lambda c: -len(c["variants"]))[:10]:
            print("   %-46s %d variants, %d defs"
                  % (c["schema:name"][:46], len(c["variants"]), c["defs"]))


CONTEXT = collections.OrderedDict((
    ("cdi", "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/"),
    ("cdif", "https://w3id.org/cdif/"),
    ("skos", "http://www.w3.org/2004/02/skos/core#"),
    ("schema", "http://schema.org/"),
    ("rdfs", "http://www.w3.org/2000/01/rdf-schema#"),
    ("unit", "http://qudt.org/vocab/unit/"),
    ("quantitykind", "http://qudt.org/vocab/quantitykind/"),
    ("qudt", "http://qudt.org/schema/qudt/"),
))

# What an instance would carry once the schemas follow this registry. NOT IMPLEMENTED: no emitter
# writes either form today. Both pin `@id` and the property to one `ada:parameter/<TAPP>/<name>`.
TARGET_SHAPE = collections.OrderedDict((
    ("property", "a skos:Concept at %sproperty/<name>. No technique in the name: a label that "
                 "means two things in two techniques becomes two properties, each with its own "
                 "name, by a decision recorded in docs/variable_registry_decisions.json." % BASE),
    ("variable", "a cdi:RepresentedVariable in CDIF's cdifRepresentedVariable shape: the property "
                 "(cdif:usesConcept), a unit type (cdif:measures) and ONE of a quantity kind "
                 "(cdif:unitOfMeasureKind), a term set (cdif:takesSubstantiveValuesFrom, with "
                 "qudt:NominalScale in cdif:unitOfMeasureKind) or neither. See value_domain()."),
    ("specification", collections.OrderedDict((
        ("rule", "a schema:PropertyValueSpecification in a procedure DEFINES a variable. It "
                 "names its property with cdif:usesConcept, because schema.org gives "
                 "schema:propertyID to PropertyValue only. Its own @id stays its own."),
        ("example", collections.OrderedDict((
            ("@id", "ada:parameter/epmaTAPP/acceleratingVoltageDefault"),
            ("@type", ["schema:PropertyValueSpecification"]),
            ("cdif:usesConcept", [{"@id": BASE + "property/electronBeamAcceleratingVoltage"}]),
            ("schema:valueName", "acceleratingVoltageDefault"),
            ("schema:name", "Accelerating Voltage"),
        ))),
    ))),
    ("value", collections.OrderedDict((
        ("rule", "a schema:PropertyValue in a record names its property with schema:propertyID. "
                 "@id is OPTIONAL and is never the property's identifier. Where present it is "
                 "derived from the identifier of the node the value sits on, so two instruments "
                 "or two analysis events reporting one property cannot collide."),
        ("example", collections.OrderedDict((
            ("@id", "ex:instrument/EPMA/electronBeamAcceleratingVoltage"),
            ("@type", ["schema:PropertyValue"]),
            ("schema:propertyID", [{"@id": BASE + "property/electronBeamAcceleratingVoltage"}]),
            ("schema:name", "Accelerating Voltage"),
            ("schema:value", 20),
            ("schema:unitText", "kV"),
        ))),
    ))),
    ("report_keys", "keys with no prefix (usages, usageCount, valueDomain, decision, "
                    "definitionBySide, definitionVariants, unitTypeReview, scopedToTechnique, "
                    "termSets, dataTypes) are this draft's own "
                    "bookkeeping. They are not in the @context, so a JSON-LD processor drops them."),
))


def turtle(graph):
    """The `@graph` as Turtle: the same triples a JSON-LD processor reads from the draft.

    Only keys the @context maps are written, so the draft's own bookkeeping (valueDomain,
    usages, decision, definitionVariants ...) is left out here exactly as a processor drops it
    there. The header and layout follow `draft_measured_represented_variables.py`, whose
    Turtle shares this base, so the two files read as one graph.
    """
    def iri(v):
        if v.startswith(BASE):
            return "<%s>" % v[len(BASE):]
        if ":" in v and v.split(":", 1)[0] in CONTEXT and not v.startswith("http"):
            return v                                    # already prefix:local
        for prefix, ns in CONTEXT.items():
            if v.startswith(ns) and re.match(r"^[A-Za-z_][\w\-]*$", v[len(ns):]):
                return "%s:%s" % (prefix, v[len(ns):])
        return "<%s>" % v

    def obj(v):
        if isinstance(v, dict):
            return iri(v["@id"])
        return '"%s"' % v.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")

    w = ["# GENERATED by tools/draft_variable_registry.py --write, beside the JSON-LD draft. "
         "A DRAFT.\n# Every IRI under the base is minted nowhere and nothing resolves there.\n"
         "@base <%s> .\n%s\n" % (BASE, "\n".join("@prefix %s: <%s> ." % kv
                                                for kv in CONTEXT.items()))]
    for node in graph:
        pairs = [("a", ", ".join(node["@type"]))]
        for k, v in node.items():
            if ":" in k and k.split(":", 1)[0] in CONTEXT:
                pairs.append((k, ", ".join(obj(x) for x in (v if isinstance(v, list) else [v]))))
        w.append("<%s>\n%s .\n" % (node["@id"][len(BASE):],
                                    " ;\n".join("    %s %s" % p for p in pairs)))
    return "\n".join(w)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true",
                    help="write %s and the same graph as Turtle beside it"
                         % os.path.relpath(OUT, ROOT).replace(os.sep, "/"))
    ap.add_argument("--group-conflicts", action="store_true",
                    help="triage EVERY within-side conflict by what actually differs, "
                         "decided or not")
    args = ap.parse_args()

    defs = load_defs()

    if args.group_conflicts:
        # Against NO decisions, deliberately: this is the run a decision's `takes_variants`
        # indices are read from, so it has to show the conflicts the decisions were taken on.
        conflicts = build(defs, {})[2]
        groups = group_conflicts(conflicts)
        print("%d within-side conflicts, %d defs behind them\n"
              % (len(conflicts), sum(c["defs"] for c in conflicts)))
        for cls, items in groups.items():
            print("%s  (%d conflict%s, %d defs)"
                  % (cls.upper(), len(items), "" if len(items) == 1 else "s",
                     sum(c["defs"] for c in items)))
            print("    -> %s" % _VERDICT[cls])
            for c in sorted(items, key=lambda c: -c["defs"]):
                print("       %-48s %2d variants, %3d defs"
                      % (c["schema:name"][:48], len(c["variants"]), c["defs"]))
                print("         %s" % c["triage_note"][:110])
            print()
        need = sum(len(v) for k, v in groups.items()
                   if k in ("different statistic", "different measurand", "unclassified"))
        print("needing a human decision : %d of %d" % (need, len(conflicts)))
        print("resolvable mechanically  : %d" % (len(conflicts) - need))
        return 0

    properties, variables, conflicts, unit_types = build(defs, load_decisions())
    report(defs, properties, variables, conflicts)

    scheme = {"@id": BASE + "properties", "@type": ["skos:ConceptScheme"],
              "skos:prefLabel": "Properties of geochemical analytical procedures"}
    doc = collections.OrderedDict((
        ("@context", CONTEXT),
        ("generator", "tools/draft_variable_registry.py"),
        ("status", "DRAFT / PROTOTYPE. Nothing reads this, no schema references it, and no "
                   "generator emits from it. No identifier in it resolves."),
        ("base", BASE),
        ("target_shape", TARGET_SHAPE),
        ("counts", collections.OrderedDict((
            ("registry_defs", len(defs)),
            ("registry_defs_live", sum(1 for d in defs if d["name"] and d.get("live", True))),
            ("workbook_labels", len({d["name"] for d in defs
                                     if d["name"] and d.get("live", True)})),
            ("properties", len(properties)),
            ("represented_variables", len(variables)),
            ("labels_blocked_no_decision", len(conflicts)),
        ))),
        # Reported, not silently dropped. See _live_labels for why they exist and why nothing in
        # the schemas is affected by them. Keyed by label, but each entry names the TECHNIQUES the
        # excluded defs belong to, because liveness is per technique.
        ("retired_usages", retired_usages(defs)),
        ("conflicts", sorted(conflicts, key=lambda c: (-len(c["variants"]), c["schema:name"]))),
        ("@graph", [scheme] + unit_types + list(properties.values()) + list(variables.values())),
    ))
    if args.write:
        io.open(OUT, "w", encoding="utf-8", newline="\n").write(
            json.dumps(doc, indent=2, ensure_ascii=False) + "\n")
        io.open(OUT_TTL, "w", encoding="utf-8", newline="\n").write(turtle(doc["@graph"]))
        print("\nwrote %s and %s" % tuple(os.path.relpath(p, ROOT).replace(os.sep, "/")
                                          for p in (OUT, OUT_TTL)))
    else:
        print("\ndry run; --write to emit %s" % os.path.relpath(OUT, ROOT).replace(os.sep, "/"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
