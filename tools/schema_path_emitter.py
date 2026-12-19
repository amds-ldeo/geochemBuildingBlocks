"""Phase 2/3 of the nested-interpreter work: EMITTER (schema side first).

Turns a set of parsed schema paths (Phase 1) + per-row workbook metadata into a nested JSON
Schema overlay, by folding every row into one tree via a generic MERGER. The merger is the
reusable keystone: Phase 3 (this file, schema leaves) and Phase 2 (example instance leaves)
share the same walk; only the leaf differs.

Intermediate representation (IR), built by insert(), serialized by to_schema():
    Obj  - an object node: {prop -> child}, plus recorded @type consts (for Phase 2)
    Arr  - an array node: selector branches {value -> Obj} and/or a bare-append item; the
           selector values that must be present become an allOf/contains constraint
    Leaf - a terminal: the JSON-Schema fragment for a scalar field (or scalar list item)

Scope: the CLEAN families (everything whose path does not descend into schema:instrument).
Instrument nesting is deferred until the 33 instrument canonical cells land.

    python tools/schema_path_emitter.py            # self-test: emit laicpms clean-family schema
    python tools/schema_path_emitter.py <tapp>     # e.g. laicpmsTAPP
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_tapp as b
import tapp_source
import schema_path_parser as spp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# ---------- intermediate representation ----------
class Obj:
    __slots__ = ("props", "types", "required")

    def __init__(self):
        self.props = {}   # curie -> Obj | Arr | Leaf
        self.types = []   # @type consts asserted by UpperCamel segments (used by Phase 2)
        self.required = set()  # property names a Basic field lands on — see insert()'s `require`


class Arr:
    __slots__ = ("selkey", "branches", "append", "required", "extra_items", "min_items")

    def __init__(self):
        self.min_items = None   # 1 when a Basic field lands ON this array itself; see insert().
                                # `required` alone is satisfied by [], which asserts nothing, so
                                # the two are set together or not at all. Measured across the tapp
                                # blocks: 2135 required arrays already carry minItems and 279 do
                                # not, so the pairing is the convention and the 279 are the anomaly.
        self.selkey = None      # selector key curie, e.g. "schema:name"
        self.branches = {}      # (selector key, value) -> Obj — keyed by BOTH so one array can
                                # hold items discriminated by different keys (see insert())
        self.append = None      # Obj | Leaf for a bare "[]" append (no selector)
        self.required = set()   # selector values that must be present (=> contains)
        self.extra_items = []   # item schemas permitted alongside the branches, but not `contains`ed
                                # (the base's analyte-identifier column)


class Leaf:
    __slots__ = ("schema",)

    def __init__(self, schema):
        self.schema = schema


# keys whose value is always a JSON array (schema.org additionalType on a Thing). A selector on
# such a key is modeled uniformly as an array that CONTAINS the token — never a scalar const — so
# selector branches and any terminal on the same key compose (e.g. instrument ICP-MS Type appends).
#
# dqv:isMeasurementOf IS NOT ONE OF THEM, and belongs here only as the reason not to add it.
# Upstream cdifQualityMeasure made it an array (type: array, minItems: 1, required) at the
# snapshot-2026-12-15 pin, so adding it here was the obvious mechanical fix and it was briefly
# made. It was WRONG: the array was an upstream error, confirmed by its author 2026-12-15, and
# a measurement is of ONE quality measure, which is what pairs it with the single dqv:value.
# snapshot-2026-12-16 restored the single value, so nothing here is red any more -- but DO NOT
# add the key on the strength of a future pin either. gBB held three gates red for a day rather
# than push 542 occurrences across 129 example files into a shape already known to be wrong and
# then push them back, and that was the right trade: see docs/RELEASE_LINES.md. The repo's rule
# is that the corpus moves first and only toward where the model is actually going.
ARRAY_VALUED = {"schema:additionalType", "@type"}


# Properties whose value upstream CDIF accepts as a string, an @id reference, a schema:DefinedTerm
# or an inline skos:Concept, and NEVER as a number (the cdifConceptOrTermOrString union; dqv:value
# since snapshot-2026-12-15, "Not a number (review S49)").
#
# The SCHEMA needs no narrowing: leaf_for emits anyOf[number, string] for a numeric Data Type, and
# allOf-intersecting that with the upstream union already leaves the string branch as the only
# satisfiable one. What has to change is the EMITTED VALUE, which both emitters derive from the
# same Data Type cell. gBB has never carried a measured number at dqv:value -- all 25 occurrences
# at the -12-08 pin were this generator's own placeholders (1.0) and numeric sentinels (-9999),
# across EBSD Indexing Rate, EBSD Mean Angular Deviation and Noise Uncertainty -- so nothing is
# lost by rendering them as text, and no modelling decision is being made here.
STRING_ONLY_VALUE = {"dqv:value"}


def string_only_value(prop, value):
    """`value` rendered for `prop`, as text when `prop` admits no number upstream.

    A numeric sentinel becomes the TEXT sentinel rather than its own digits: a string-only property
    is string-typed as far as every consumer is concerned, and "-9999" is a fifth spelling of an
    absence that the vocabulary filters already have four of.
    """
    if prop not in STRING_ONLY_VALUE or isinstance(value, (dict, list, bool)) or value is None:
        return value
    if isinstance(value, (int, float)):
        return SENTINEL if value == -9999 else str(value)
    return value

# schema.org / PROV properties whose value is always a JSON array. A plain nav into one yields an
# array-of-objects container; a bare terminal on one asserts array cardinality without constraining
# the item shape (adaProduct owns it). Selector-keyed arrays (contributor, additionalProperty, …)
# are handled separately via branches.
KNOWN_ARRAY = {"prov:wasGeneratedBy", "schema:measurementTechnique", "schema:funding"}

# What an activity, a plan or a step used is ONE array, schema:instrument (CDIF 2026-11-11): its
# items are instruments, computational tools and reagents, told apart in a sidecar path by the
# selector key -- schema:additionalType for an instrument, ada:toolRole for a tool, ada:reagentRole
# for a reagent -- and in the instance by the Wikidata kind term in schema:additionalType. An
# ordinary selector array, so insert() needs no special case for it; the role-keyed prov:used
# wrapper that did (`_WRAPPER`) is gone. The item SHAPE per kind is pinned by the base schemas
# (geochemBaseProfile for the activity, tappDefinition's PlanResource for the plan and its
# steps), keyed on the kind term, so a technique overlay adds no $ref per item: it could not, as
# one array now holds three kinds.

# Roles that discriminate members of an OPTIONAL collection. Tools and reagents are optional -- a
# TAPP need not own software or reference materials -- so a required row selecting on one of these
# means "record the role of what you list", never "you must possess one of these". The role itself
# is required on each member OF THAT KIND that is listed.
ROLE_KEYS = {"ada:toolRole", "ada:reagentRole"}

# The kind each role key selects, as the `if` that recognises an item of that kind. Mirrors
# tappDefinition's $defs/KindSoftware / KindReagent; restated rather than $ref'd because a
# generated overlay's conditional should not depend on a fragment of a sibling block resolving.
WIKIDATA_ENTITY = "https://www.wikidata.org/entity/"
KIND_TERM = {"ada:toolRole": "Q7397", "ada:reagentRole": "Q2356542"}


# The Dataset-side shape of each kind, as the base pins it (geochemBaseProfile). A technique
# DETAIL block is validated on its own, without the base product composed in, so it restates the
# kind pins on the activity's schema:instrument -- the successor of the per-wrapper $ref the
# prov:used model carried here (WRAPPER_ITEM_REF), and what lets the example fills read a required
# schema:name or @type off the detail schema. The procedure side needs none: the tapp overlay is
# composed over tappDefinition, whose PlanResource already pins the kinds.
_KIND_PIN = [
    ("KindInstrument", "../../../../BaseSchema/instrument/schema.yaml"),
    ("KindSoftware", "../../../../BaseSchema/geochemBaseProfile/schema.yaml#/$defs/UsedComputationalTool"),
    ("KindReagent", "../../../../BaseSchema/geochemBaseProfile/schema.yaml#/$defs/UsedReagent"),
]


def pin_used_kinds(dataset_overlay):
    """Add the constraint-only kind pins to prov:wasGeneratedBy[].schema:instrument items (in place)."""
    try:
        arr = (dataset_overlay["properties"]["prov:wasGeneratedBy"]["items"]["properties"]
               ["schema:instrument"])
    except (KeyError, TypeError):
        return dataset_overlay
    items = arr.setdefault("items", {"type": "object"})
    pins = [{"if": {"$ref": "../../../../BaseSchema/tappDefinition/schema.yaml#/$defs/" + k},
             "then": {"$ref": ref}} for k, ref in _KIND_PIN]
    items["allOf"] = pins + list(items.get("allOf", []))
    return dataset_overlay


def kind_test(role_key):
    q = KIND_TERM[role_key]
    return {"type": "object", "required": ["schema:additionalType"],
            "properties": {"schema:additionalType": {"type": "array", "contains": {
                "type": "object", "required": ["@id"],
                "properties": {"@id": {"enum": [WIKIDATA_ENTITY + q, "wd:" + q]}}}}}}


# Array properties whose ITEMS are a rich object defined elsewhere, keyed by PROPERTY name. Same reasoning, and the same symptom it cures: a sidecar row places a parameter at
# schema:step[schema:name='Data processing'], so the emitter builds the container from that selector
# and emits a name-keyed if/then carrying no structural typing. Nothing then says a step IS a
# WorkflowStep, so @type was neither required nor supplied -- 80 generated -P0 steps shipped with
# no @type at all and validated clean, because the only rule reaching them keyed on schema:name,
# which they had. The $ref is inserted as the FIRST allOf member so the selector conditionals the
# sidecar asked for still apply after it.
ITEM_REF_BY_PROP = {
    "schema:step": "../../../../BaseSchema/tappDefinition/schema.yaml#/$defs/WorkflowStep",
}

# base-owned array properties whose items are rich objects defined in tappDefinition
# (PlanResource: an instrument, computational tool or reagent). A bare "[]" append leaves items as {type:object} so the base's object shape
# applies instead of a spurious string-item constraint from the path leaf.
#
# ada:targetSpeciesColumns used to be listed here too, which silently dropped every technique's analyte
# columns. Each such row ends at "…ada:targetSpeciesColumns[]" carrying a SCALAR Data Type (the column's
# value type), so falling through to Leaf(leaf_schema) would emit items:{type:string} — wrong,
# since items are TargetSpeciesColumn objects — and with every row writing the same append, last-one-wins.
# It is now handled by ANALYTE_COLUMN_ARRAY below, which turns each row into a generated column def
# rather than consuming the row's leaf.
# ada:combinedResults holds ROW OBJECTS (the base requires schema:name on each), so a row
# ending at its bare `[]` must not override that with its own scalar Data Type: three
# Module_Aggregation rows do exactly that against the definer's
# ada:combinedResults[].schema:name, which is one allOf asserting both object and string.
BASE_OWNED_OBJECT_ARRAY = {"schema:instrument", "ada:combinedResults"}

# ada:defaultTargetSpecies and ada:defaultMonitoredProperties hold the template's DEFAULT ROWS: a
# list of identifiers, each a bare string, a schema:DefinedTerm, OR a row object keyed by the
# columns' schema:valueName. Whether the sidecar row targets the property directly or with a bare
# "[]", the array's item shape is this anyOf, not the row's scalar Data Type.
#
# The row-object branch has to be HERE as well as in tappDefinition. The base admits it and this
# overlay narrows the same array, and allOf intersects -- so an overlay that stops at
# string|DefinedTerm makes the base's row object unsatisfiable, and every mapped row fails with
# "{'monitoredProperty': '11B'} is not valid under any of the given schemas" while the base reads
# as though it allows exactly that.
# The set itself is DERIVED from KEYED_TABLES, immediately after that dict -- one home.
# Referenced only from inside functions, so defining it below its first mention is safe.
DEFAULT_ROW_ITEMS = {"anyOf": [{"type": "string"},
                               {"$ref": "../../../../BaseSchema/tappDefinition/schema.yaml#/$defs/DefinedTerm"},
                               {"type": "object"}]}

# The per-analyte column array. Each row targeting it names one column; the emitter generates a
# column def per row and narrows the array to those columns plus the base's identifier column.
ANALYTE_COLUMN_ARRAY = "ada:targetSpeciesColumns"

# tappDefinition's mandatory analyte-identifier column, which must stay permissible once the
# overlay narrows `items` to the technique's own columns.
TARGET_SPECIES_IDENTIFIER_REF = {
    "$ref": "../../../../BaseSchema/tappDefinition/schema.yaml#/$defs/TargetSpeciesIdentifierColumn"
}

# Keyed tables: one row per member of a domain, one column per field whose value repeats over it
# (the TAPP workbook's `Keyed By` column). Every domain has the same three parts — a template
# object, a columns array, a default-ROW array, a shared-registry name, a human label, and a
# base-owned identifier column that must stay permissible once the overlay narrows `items` to the
# technique's own columns. Only the names differ, so they are table-driven rather than
# special-cased per domain.
#
# `identifier_ref` is ONE ref, or a LIST of them where the key is a CROSS-PRODUCT: a row of the
# standards table is a (standard, reported property) pair and a row of the calibration-assignment
# table is a (target material, target species) pair, so each half needs its own key column and
# both must stay permissible.
KEYED_TABLES = {
    "ada:targetSpeciesColumns": {
        "template": "ada:targetSpeciesTemplate",
        "registry": "targetSpeciesColumns",
        "rows": "ada:defaultTargetSpecies",
        "domain": "target species",
        "identifier_ref": TARGET_SPECIES_IDENTIFIER_REF,
    },
    "ada:monitoredPropertyColumns": {
        "template": "ada:monitoredPropertyTemplate",
        "registry": "monitoredPropertyColumns",
        "rows": "ada:defaultMonitoredProperties",
        "domain": "monitored property",
        "identifier_ref": {
            "$ref": "../../../../BaseSchema/tappDefinition/schema.yaml"
                    "#/$defs/MonitoredPropertyIdentifierColumn"
        },
    },
    "ada:targetMaterialColumns": {
        "template": "ada:targetMaterialTemplate",
        "registry": "targetMaterialColumns",
        "rows": "ada:defaultTargetMaterials",
        "domain": "target material",
        "identifier_ref": {
            "$ref": "../../../../BaseSchema/tappDefinition/schema.yaml"
                    "#/$defs/TargetMaterialIdentifierColumn"
        },
    },
    "ada:reportedPropertyColumns": {
        "template": "ada:reportedPropertyTemplate",
        "registry": "reportedPropertyColumns",
        "rows": "ada:defaultReportedProperties",
        "domain": "reported property",
        "identifier_ref": {
            "$ref": "../../../../BaseSchema/tappDefinition/schema.yaml"
                    "#/$defs/ReportedPropertyIdentifierColumn"
        },
    },
    # Standards. The one keyed domain whose rows are PAIRS -- a standard by the thing it
    # standardizes -- so its identifier column is deliberately not unique per row. Shape from the
    # Standards worksheet of metadata/EPMA-templates20261031.xlsx.
    "ada:standardColumns": {
        "template": "ada:standardTemplate",
        "registry": "standardColumns",
        "rows": "ada:defaultStandards",
        "domain": "standard",
        # A CROSS-PRODUCT key, so two key columns. The reported-property half was missing until
        # 2026-12-17: the description asserted rows are (standard, reported property) pairs and the
        # workbook keys them that way, but only `standard` was declared, so the pair's other half
        # was recorded nowhere and a certified value was unanchored -- "BHVO-2g has reference value
        # 49.9" without saying 49.9 of WHAT. The column is the EXISTING
        # ReportedPropertyIdentifierColumn, not a new shape, so a standards row joins to the
        # reported-property table on the name that table already uses. extra_items PERMITS without
        # `contains`ing, so this WIDENS items and cannot fail the 12 generated tables, none of which
        # declares the column.
        "identifier_ref": [
            {
                "$ref": "../../../../BaseSchema/tappDefinition/schema.yaml"
                        "#/$defs/StandardIdentifierColumn"
            },
            {
                "$ref": "../../../../BaseSchema/tappDefinition/schema.yaml"
                        "#/$defs/ReportedPropertyIdentifierColumn"
            },
        ],
    },
    # The calibration assignment -- which standard calibrates which target species, in which target
    # material, in what role. The one domain whose key is a CROSS-PRODUCT in BOTH halves, so it has
    # TWO key columns, reused from the domains they name rather than redeclared. There is no role
    # column: the role is the COLUMN IDENTITY (calibrationStandard = primary calibration,
    # qualityControlStandards = secondary/QC), agreed on amds-ldeo/tapp#22 and delivered in tapp
    # `2a96259`. `Interference Correction Standard` and `delta or epsilon Value Reference Standard`
    # are keyed by BARE target species, so they are columns of ada:targetSpeciesTemplate, not of
    # this table -- one table per key.
    #
    # No _sources/registry/calibrationAssignmentColumns/ exists, so build_pathdriven's publisher
    # skips it, exactly as it already skips standardColumns (the only other registry with no
    # schema.yaml). The `registry` name is still required: it is what mints the column @id prefix,
    # ada:calibrationAssignmentColumn/, the same way ada:standardColumn/ is minted today without a
    # registry directory. Publishing either is a separate decision.
    "ada:calibrationAssignmentColumns": {
        "template": "ada:calibrationAssignmentTemplate",
        "rows": "ada:defaultCalibrationAssignments",
        "registry": "calibrationAssignmentColumns",
        "domain": "calibration assignment",
        # Its rows are DERIVED -- the cross-product of the target-material and target-species tables
        # -- so no workbook item defines them and no sidecar row can land on
        # ada:defaultCalibrationAssignments. Every other keyed domain has such an item (standards
        # have `Reference Materials`), and the path interpreter creating the template is what puts
        # the table in an example at all. This flag tells build_tapp_examples to create it instead.
        # It is NOT inferable from the shape: ada:standardColumns also has two key columns, but it
        # has a row source, so flagging on key-column count would wrongly catch it.
        "rows_derived": True,
        "identifier_ref": [
            {
                "$ref": "../../../../BaseSchema/tappDefinition/schema.yaml"
                        "#/$defs/TargetMaterialIdentifierColumn"
            },
            {
                "$ref": "../../../../BaseSchema/tappDefinition/schema.yaml"
                        "#/$defs/TargetSpeciesIdentifierColumn"
            },
        ],
    },
    # ada:collectorConfiguration is deliberately NOT here. It used to serve as the
    # monitored-property column array directly, which made it the container for eight unrelated
    # items and contradicted its own declared Data Type of Text (free). It is now what the sidecar
    # always said it was -- the collector assignment as the source states it, a string -- and the
    # per-position table beside it is ada:collectors on the instrument component (E1). The seven
    # items that used to ride inside it are ordinary schema:additionalProperty entries on the
    # Collector part, the shape two of them already used.
}

# KEYED_TABLES IS THE SINGLE HOME for what the keyed domains are, and everything else derives from
# it. Twelve sites across five files used to enumerate them independently -- two here, three in
# schema_path_example_emitter, two in build_tapp_examples, four in build_pathdriven and one in
# build_html_views -- so adding a domain took twelve edits and a missed one was a SILENT partial
# addition. They had ALREADY drifted: build_html_views listed four domains and omitted the
# standards table outright, so a procedure's standards table rendered nowhere. Add a domain by
# adding an entry here; the derivations live beside the consumers that need them.
DEFAULT_ROW_ARRAYS = {cfg["rows"] for cfg in KEYED_TABLES.values()}

# Ordered views, for consumers whose output order matters. Taken from the dict (insertion-ordered)
# rather than from the set above: set iteration order varies with PYTHONHASHSEED between processes,
# which would make a generated artifact differ run to run and turn `Regenerate twice and compare`
# red for a reason no diff explains.
KEYED_COLUMN_ARRAYS = tuple(KEYED_TABLES)
KEYED_TEMPLATES = tuple(cfg["template"] for cfg in KEYED_TABLES.values())
KEYED_ROW_ARRAYS = tuple(cfg["rows"] for cfg in KEYED_TABLES.values())
KEYED_REGISTRIES = tuple(cfg["registry"] for cfg in KEYED_TABLES.values())


def identifier_refs(columns_key):
    """The key column refs for a keyed domain, always a list -- one entry, or one per cross-product
    half. Callers must not assume a single ref: `ada:standardColumns` has two."""
    ref = KEYED_TABLES[columns_key]["identifier_ref"]
    return list(ref) if isinstance(ref, list) else [ref]


def normalize_path(p):
    """Collapse sidecar addressing forms onto the shape actually emitted.

    `…collectorConfiguration.ada:defaultMonitoredProperties` becomes a SIBLING of
    ada:collectorConfiguration on the Collector: an array cannot also hold a defaults key, and
    since E1 ada:collectorConfiguration is a string, which certainly cannot.

    Also collapse a trailing `[]` on a default-ROW array (ada:defaultTargetSpecies[]/ada:defaultMonitoredProperties[]):
    the emitter carries the transcribed member list as a single scalar leaf on the template (the way
    the reference LA-MC-ICPMS sidecar addresses it — no brackets), whereas the array-segment form
    routes into the append leaf and would emit the raw items schema instead of the members. The
    schema side keys off the property NAME, so both grammars still emit the same array constraint."""
    out = p.replace(".ada:collectorConfiguration.ada:defaultMonitoredProperties",
                    ".ada:defaultMonitoredProperties")
    # DERIVED from DEFAULT_ROW_ARRAYS rather than listed axis by axis. The list form named three of
    # the five and silently excluded the rest: a path ending `ada:defaultReportedProperties[]` kept
    # its array segment, insert() took the branch above that sets `append = Leaf(DEFAULT_ROW_ITEMS)`
    # -- which ignores the value passed to it -- and to_instance then rendered that SCHEMA as the
    # array's content. 195 of 657 examples carried {"anyOf": [...]} where their reported properties
    # should have been, and the parse that produced the members ran correctly the whole time.
    # One set, one behaviour: an axis added to DEFAULT_ROW_ARRAYS is collapsed here automatically.
    for _axis in DEFAULT_ROW_ARRAYS:
        out = out.replace(".%s[]" % _axis, ".%s" % _axis)
    return out


class AddlType:
    """An array-valued key (schema:additionalType): required selector token(s) + an optional finer
    terminal value. to_schema -> array whose items are the token consts (+ terminal leaf) and that
    CONTAINS each token; to_instance -> the list of tokens (+ terminal value)."""
    __slots__ = ("consts", "item_leaf", "key")

    def __init__(self, const_val, key=None):
        self.consts = [const_val]
        self.item_leaf = None       # mode-specific (schema fragment | placeholder value) or None
        # Which property these tokens sit on. Needed because the serialization rule differs by
        # key, not by token: see POLICY_KEYS.
        self.key = key


def _sel_key_node(key, val):
    return AddlType(val, key) if key in ARRAY_VALUED else Leaf({"const": val})


# ---------- merger: fold one path into the tree ----------
def insert(root: Obj, parsed: spp.ParsedPath, leaf_schema=None, require=False, element=None,
           branch_key=None, require_array=True):
    """Fold one path into the tree. `leaf_schema` sets a scalar terminal field; `element`
    (an Obj|Leaf) is placed as the selected array element when the path ends at a selector
    (used for registry-$ref additionalProperty entries). `branch_key` places `element` as a
    named branch of a bare "[]" array — the analyte-column case, where the array has no
    selector but each row still contributes one distinct permitted item.

    `require_array` is the KEYED-ROW escape, and it is separate from `require` on purpose. A row
    carrying a `Key by` describes a field per key INSTANCE -- one per target-species column, per
    combined result -- and says nothing about whether any instances exist, so its container must
    not become unconditionally required even though its tier is Basic. Pass False for such a row.
    It gates ONLY the terminal-array requiredness: `require` still drives ancestor and leaf
    requiredness along the path, which was correct before this flag existed and must not change.
    Default True so a caller that forgets it produces an over-tight schema, which the example
    suite catches, rather than silently dropping a requirement -- which is the defect this flag
    was added alongside, and which no gate can see."""
    node = root
    segs = parsed.segments
    for i, seg in enumerate(segs):
        is_last = i == len(segs) - 1
        if seg.is_type:                       # UpperCamel: @type of the current object, not a nav
            if isinstance(node, Obj) and seg.prop not in node.types:
                node.types.append(seg.prop)
            continue
        curie = seg.prop
        if seg.is_array or seg.selector:      # array container (selected element or append)
            arr = node.props.get(curie)
            if not isinstance(arr, Arr):
                arr = Arr(); node.props[curie] = arr
            if seg.selector:
                key, val = seg.selector
                # Branches are keyed by (selector key, value), not value alone: ONE array can hold
                # elements discriminated by DIFFERENT keys. schema:instrument is the case that
                # forces this — its items are instruments (schema:additionalType), computational
                # tools (ada:toolRole) or reagents (ada:reagentRole); prov:used was, before it. A
                # single Arr.selkey made the last path win, so every branch was emitted against
                # the wrong key.
                arr.selkey = key                        # last key seen; kept for bare-append callers
                if require and key not in ROLE_KEYS:
                    arr.required.add((key, val))
                if is_last:
                    if element is not None:
                        arr.branches[(key, val)] = element   # provided element (e.g. a $ref Leaf)
                    elif (key, val) not in arr.branches:
                        o = Obj(); o.props[key] = _sel_key_node(key, val)
                        arr.branches[(key, val)] = o
                    return                     # value IS the selected element
                item = arr.branches.get((key, val))
                if item is None:
                    item = Obj(); item.props[key] = _sel_key_node(key, val)
                    arr.branches[(key, val)] = item
                node = item
            else:                              # bare "[]"
                if is_last:
                    # A Basic field whose path ENDS at a bare "[]" is required here, exactly as
                    # the plain-property terminal below records it. This branch used to set
                    # `arr.append` and return without ever reaching a `required` call, so 9
                    # fields with 178 declarations repo-wide produced 0 requirements -- every one
                    # of them carrying a Basic tier, ada:analyticalMode and ada:reportedProperties
                    # among them. The declaration existed and asserted nothing.
                    #
                    # minItems travels WITH it. `required` on an array property is satisfied by
                    # `[]`, so requiring the property alone would have replaced "says nothing"
                    # with "says nothing, loudly" -- the vacuous-validation shape this repo keeps
                    # circling. The pair is the claim.
                    #
                    # `require` is already the tier decision and already side-aware (Basic on the
                    # P column for a $MethodDefinition path, on the A column for a $Dataset one),
                    # so nothing here widens WHICH fields are required -- only whether the ones
                    # already chosen are emitted.
                    if require and require_array:
                        node.required.add(curie)
                        arr.min_items = 1
                    if branch_key is not None and element is not None:
                        # one named permitted item (analyte column) rather than an item-shape leaf
                        arr.branches[(None, branch_key)] = element
                    elif curie in DEFAULT_ROW_ARRAYS:
                        arr.append = Leaf(DEFAULT_ROW_ITEMS)   # string | DefinedTerm rows
                    elif curie in BASE_OWNED_OBJECT_ARRAY:
                        arr.append = Obj()     # base-owned object array -> items:{object}, defer shape to base
                    else:
                        arr.append = Leaf(leaf_schema) if leaf_schema is not None else Obj()
                    return
                if not isinstance(arr.append, Obj):
                    arr.append = Obj()
                node = arr.append
        else:                                  # plain property
            if is_last:
                existing = node.props.get(curie)
                if isinstance(existing, AddlType):
                    # a terminal on an array-valued key (e.g. instrument ICP-MS Type) -> a finer
                    # value appended alongside the selector token(s).
                    existing.item_leaf = leaf_schema
                elif curie in KNOWN_ARRAY:
                    node.props[curie] = Arr()   # assert array cardinality only (base owns the shape)
                else:
                    node.props[curie] = Leaf(leaf_schema)
                # A Basic field is one the tier columns say MUST be supplied. Marking the branch
                # required (above) only makes the selected element exist; without this the leaf
                # inside it stays optional, so an analyst Role with no name validated. Recorded on
                # the containing object and emitted by to_schema.
                if require:
                    node.required.add(curie)
                return
            if curie in KNOWN_ARRAY:            # nav into an always-array property -> array of objects
                arr = node.props.get(curie)
                if not isinstance(arr, Arr):
                    arr = Arr(); node.props[curie] = arr
                if not isinstance(arr.append, Obj):
                    arr.append = Obj()
                node = arr.append
            else:
                child = node.props.get(curie)
                if not isinstance(child, Obj):
                    child = Obj(); node.props[curie] = child
                # A Basic field's whole path has to exist, not just its leaf. Requiring the leaf
                # while leaving the object that holds it optional says "if the analyst Role has a
                # nested Person then that Person needs a name" — which an analyst Role carrying no
                # Person at all satisfies vacuously.
                #
                # TRUE ON THE PROCEDURE SIDE, WRONG ON THE DATASET SIDE, and split here on
                # 2026-10-18. A $MethodDefinition is an authored PLAN: it is written once,
                # deliberately, and demanding that its structure exist is reasonable. A $Dataset
                # record describes what actually happened to one dataset, and may legitimately
                # lack a whole subtree.
                #
                # Unconditionally requiring the ancestors made every container on a Basic leaf's
                # path mandatory on every conforming record. `schema:actionProcess` is the case
                # that surfaced it: no sidecar row declares it, but 69 authored rows place leaves
                # beneath `$Dataset.prov:wasGeneratedBy.schema:actionProcess.schema:step[…]`, so
                # it became required on the activity of every record — and 725 ADA records that
                # describe no procedure failed there. There are 24 such ancestor-only containers
                # on the $Dataset side (prov:wasGeneratedBy, schema:additionalProperty,
                # schema:object, schema:instrument, schema:step, …).
                #
                # Dropping the ancestor from `required` does NOT drop the constraint. The leaf
                # requirement stays on the container's own schema, so JSON Schema applies it
                # exactly when the container is present: absent subtree, nothing fires; present
                # subtree, its Basic leaves are still demanded. That is the behaviour the tier
                # columns describe for a record.
                #
                # The illustration above is not a live row -- `schema:person` appears in 0 sidecar
                # paths -- so nothing currently relies on the $Dataset half of it. The procedure
                # half is untouched.
                if require and parsed.root != "Dataset":
                    node.required.add(curie)
                node = child


def _jsonld_card(sch):
    """A scalar-typed property in JSON-LD may appear as the value OR an array of it. When
    materializing a nested leaf as a constraint, tolerate both so real instances (e.g.
    schema:identifier as ['igsn:...']) validate. Non-scalar schemas pass through unchanged."""
    if isinstance(sch, dict) and sch.get("type") in ("string", "integer", "number", "boolean"):
        desc = sch.get("description")
        base = {k: v for k, v in sch.items() if k != "description"}
        out = {"anyOf": [base, {"type": "array", "items": base}]}
        return {"description": desc, **out} if desc else out
    return sch


# A dataset variable that is not one of the TAPP's declared reported properties: any object typed
# as a CDIF instance variable or a schema:PropertyValue. Kept deliberately loose - the surrounding
# base schema already constrains the variable's shape; this branch only has to stop the overlay's
# anyOf from excluding genuine variables.
CDI_VARIABLE = "cdi:InstanceVariable"

GENERIC_VARIABLE = {
    "title": "Dataset variable",
    "description": ("A measured variable of this dataset that is not one of the procedure's declared "
                    "reported properties. schema:variableMeasured carries the dataset's actual "
                    "variables; the reported-property branches above are permitted members of it, "
                    "not the whole of it."),
    "type": "object",
    "required": ["@type"],
    "properties": {"@type": {"type": "array",
                             "contains": {"enum": ["cdi:InstanceVariable", "schema:PropertyValue"]}}},
}


def _vm_array(root, truncated):
    """The Arr node the reported-property branch was just inserted into."""
    node = root
    for seg in truncated.segments:
        if seg.is_type or not isinstance(node, (Obj, Arr)):
            continue
        node = node.props.get(seg.prop) if isinstance(node, Obj) else None
        if node is None:
            return None
    return node


_TERM_SCHEME_CACHE = {}


def _term_scheme(consts):
    """The ada:vocab ConceptScheme a set of selector tokens belongs to, or None.

    The selector token on schema:additionalType is now a controlled term (see
    tools/build_instrument_codelist.py): the instrument-type and instrument-component-type schemes
    are generated from these very sidecars. Annotating the emitted constraint with
    schema:inDefinedTermSet is the convention this repo already uses for componentType - the
    vocabulary is discoverable and SHACL-checkable without hard-enumerating it in JSON Schema.

    The two schemes are disjoint, so the scheme is identified from the token itself and no extra
    context has to be threaded through the tree builder. @type tokens (prov:Plan, ...) match neither
    and are left unannotated.
    """
    if not _TERM_SCHEME_CACHE:
        import json as _json
        for fn, sid in (("adaInstrumentType.json", "ada:vocab/instrumentType"),
                        ("adaInstrumentComponentType.json", "ada:vocab/instrumentComponentType")):
            f = os.path.join(ROOT, "_sources", "registry", "vocab", fn)
            try:
                doc = _json.load(open(f, encoding="utf-8"))
            except Exception:
                continue
            for c in doc.get("skos:hasTopConcept") or []:
                n = c.get("skos:notation")
                if n:
                    _TERM_SCHEME_CACHE[n] = sid
    found = {_TERM_SCHEME_CACHE.get(c) for c in consts}
    found.discard(None)
    return found.pop() if len(found) == 1 else None


def _vocab_scheme(prop, dtype):
    """The consolidated ada:vocab scheme a property's VALUES come from, or None.

    Sibling of _term_scheme above: that one resolves an instrument SELECTOR TOKEN to its scheme,
    this one resolves a PROPERTY NAME to the scheme of the values that property takes. Both
    resolve against the catalog on disk and both return None rather than guessing, so neither can
    emit a reference that resolves nowhere.

    WHY THIS DID NOT EXIST BEFORE 2026-10-28, which is worth recording because the obvious
    diagnosis is wrong. The vocabularies were being generated all along; nothing pointed at them.
    The annotation reached this repo exactly once, on four EPMA target-species columns
    (05da... 05d0bc4d4b, 2026-09-14), and 8c601ccb4f removed all four nineteen days later. I first
    attributed that to a literal `None` passed for `enum_vname` at build_tapp.route()'s
    analyteColumn branch -- and that is false: measured across all 36 TAPP_CONFIGS entries, that
    branch yields ZERO columns, because its impl-notes tag is never present (and TAG_RE still
    spelled it `analyteColumn` after the 2026-09 rename to `targetSpeciesColumn`). Column
    generation had MOVED here, to a function that never had a vocabulary parameter at all. So this
    is a feature arriving, not an argument being restored.

    It is only now expressible. Until the 2026-10-28 consolidation a scheme was
    `ada:vocab/<TAPP>/<field>`, one per technique, so the reference a shared column needed did not
    have a single stable target -- and both segments of that IRI had already moved once
    (empaTAPP -> epmaTAPP, analyteEstimationMethod -> targetSpeciesEstimationMethod). One scheme
    per property is what makes the annotation worth minting.

    DELEGATES to _tapp_lib.vocab_scheme_for, which is now the single home. It moved there when
    the parameter emitters needed the same resolution: they live in build_tapp, this module
    imports build_tapp, so a resolver here could not be reached from there without inverting the
    import. Same reason vocab_slug itself lives in _tapp_lib.
    """
    # Imported locally, like build_tapp's own `import _tapp_lib as L`: build_tapp imports
    # _tapp_lib only inside functions, and this module imports build_tapp.
    import _tapp_lib as _L
    return _L.vocab_scheme_for(prop, dtype)


# ---------- serialize IR -> JSON Schema ----------
# A selector token that is an IDENTIFIER has to be pinned as an IRI reference as well as a
# string, per docs/ADDITIONALTYPE_POLICY.md clause 1 and the regex the CDIF additionalProperty
# SHACL uses to tell the two apart. Every token until now was a free label -- "SEM", "ICPMS",
# "EPMA" -- which correctly stays a bare string; the policy names 'MaterialSample' as exactly
# that case. Seeding a synchrotron beamline introduces the first identifier token,
# nxs:base_classes/NXinstrument.html, and a bare const of it is a Rule A violation:
# check_additionaltype_policy.py decides by VALUE, Rule A carries no allowlist, and it gates CI.
#
# The dual form is the one the policy document prescribes, and it is not cosmetic. A record
# serializes the token as {"@id": ...} so that it participates in RDF entailment as a resource
# rather than as a literal that merely looks like a URI; a `contains` pinned to the string alone
# then stops matching the moment the value is converted -- the constraint stays present and
# biting, just no longer on the thing it was written for. That is the bios:LabProcess failure
# the policy was written after.
_IRI_LIKE_TOKEN = re.compile(r'^[A-Za-z][A-Za-z0-9+.\-]*:[^\s"]+$')


# The policy governs schema:additionalType and schema:propertyID. It does NOT govern @type, whose
# values are bare IRI strings by JSON-LD definition -- {"@id": ...} is not a legal @type member,
# so the dual form would be wrong there rather than merely unnecessary.
#
# Keying this on the VALUE alone, as the first version did, converts the wrong set -- and the
# measurement behind that is NOT static, so re-measure before quoting it. When this rule was
# written, schema:additionalType had 661 selector occurrences and not one was identifier-shaped,
# while @type had 127 and every one was (prov:Plan, the isamples materialsampleobjecttype IRIs).
# Moving the iSamples object-type IRI to schema:additionalType on 2026-11-23 moved 141 of those
# across the line, so today it is: schema:additionalType 910 (143 identifier-shaped), @type 1
# (1 identifier-shaped, the one surviving `ada:image`).
#
# The RULE does not depend on those numbers and has not changed: {"@id": ...} is not a legal @type
# member by JSON-LD definition, so the dual form would be WRONG there rather than merely
# unnecessary. What the numbers showed was only that a value-only test would convert @type too.
POLICY_KEYS = {"schema:additionalType", "schema:propertyID"}


def _token_const(val, key=None):
    """The pin for one selector token: a bare const for a label, string-or-{@id} for an identifier.

    Widening to {type: object} instead would match ANY member and satisfy the discriminator
    silently, which the policy calls out as worse than the narrow form because it fails nothing.
    """
    if key not in POLICY_KEYS or not (isinstance(val, str) and _IRI_LIKE_TOKEN.match(val)):
        return {"const": val}
    return {"anyOf": [{"const": val},
                      {"type": "object", "required": ["@id"],
                       "properties": {"@id": {"const": val}}}]}


# A required property that a SUBSTITUTE may satisfy instead, keyed by the property whose value
# the holding object is. `schema:name` on an analysed sample is the case: ADA records identify the
# sample by `schema:identifier` ("OREX-803031-101") and carry no separate laboratory name, so
# requiring the name outright rejects records that do say which sample was analysed -- measured
# 2026-10-15, every record of all 8 legacy cids with a TAPP replacement, and for XANES, XRD, QRIS
# and RAMAN (322 records) it was the ONLY thing they failed on.
#
# The scope is the point. `schema:name` is required at ~48 other nodes -- a TAPP definition, a
# person, an instrument, a parameter -- where an identifier is NOT an acceptable substitute, and a
# global relaxation would quietly void all of them. `docs/counterexamples.json`'s
# `tappdef-requires-name` is the check that holds that line: it drops `schema:name` from a TAPP
# definition and must still be REJECTED.
#
# A substitute is only honoured when it is itself a placed property of the same object, so the
# relaxation never points at a property the schema does not otherwise describe.
SUBSTITUTES = {
    "schema:object": {"schema:name": ("schema:identifier",)},
}


def _require(names, props, scope):
    """The `required` fragment for an object, honouring SUBSTITUTES for this scope.

    Returns {} for nothing required, {"required": [...]} normally, and for a substitutable name
    an `anyOf` of the alternatives alongside the names that stay unconditionally required.
    """
    names = list(names)
    if not names:
        return {}
    subs = SUBSTITUTES.get(scope) or {}
    alts, firm = [], []
    for n in names:
        usable = [a for a in subs.get(n, ()) if a in props]
        if usable:
            alts.append([n] + usable)
        else:
            firm.append(n)
    out = {}
    if firm:
        out["required"] = firm
    for group in alts:
        # one anyOf per substitutable name; several would need nesting, which no case wants yet
        out.setdefault("anyOf", []).extend({"required": [g]} for g in group)
    return out


def to_schema(node, scope=None):
    if isinstance(node, Leaf):
        return node.schema
    if isinstance(node, AddlType):
        opts = ([_token_const(c, node.key) for c in node.consts]
                + ([node.item_leaf] if node.item_leaf else [{"type": "string"}]))
        out = {"type": "array",
               "items": {"anyOf": opts} if len(opts) > 1 else opts[0],
               "allOf": [{"contains": _token_const(c, node.key)} for c in node.consts]}
        scheme = _term_scheme(node.consts)
        if scheme:
            out["schema:inDefinedTermSet"] = scheme
        return out
    if isinstance(node, Obj):
        props = {}
        for k, v in node.props.items():
            sch = to_schema(v, scope=k)
            ref = ITEM_REF_BY_PROP.get(k)
            if ref and sch.get("type") == "array":
                items = sch.setdefault("items", {"type": "object"})
                if isinstance(items, dict):
                    items["allOf"] = [{"$ref": ref}] + list(items.pop("allOf", []))
            props[k] = sch
        out = {"type": "object", "properties": props}
        out.update(_require(sorted(n for n in node.required if n in node.props), props, scope))
        return out
    if isinstance(node, Arr):
        if node.branches:
            vals = list(node.branches.values())
            # items: strict anyOf of the registry $ref branches; but if any branch is an object
            # (e.g. schema:contributor selected by roleName), keep items OPEN so other members
            # (a principalInvestigator contributor, extra additionalProperty entries) are allowed.
            if all(isinstance(v, Leaf) for v in vals):
                opts = list(node.extra_items) + [v.schema for v in vals]
                items = {"anyOf": opts} if len(opts) > 1 else opts[0]
            else:
                # MATERIALIZE nested structure: for each object branch that carries content beyond its
                # selector (e.g. schema:instrument[ICPMS] -> hasPart[ICP Source] -> additionalProperty),
                # emit `if <member matches this selector> then <the branch's nested properties>`. The
                # nested props are OPTIONAL (no `required`), so the array stays open and a minimal
                # instance that omits the tree still validates — while an instance that DOES carry an
                # ICPMS instrument has its hasPart/additionalProperty shape enforced (recursively).
                cond = []
                for (skey, val), br in node.branches.items():
                    if not isinstance(br, Obj):
                        continue
                    skey = skey or node.selkey
                    nested = {k: _jsonld_card(to_schema(v, scope=k)) for k, v in br.props.items() if k != skey}
                    if nested:
                        sel = ({"contains": _token_const(val, skey)} if skey in ARRAY_VALUED
                               else _token_const(val, skey))
                        # the discriminating token is a controlled term (instrument type /
                        # instrument component type); annotate the scheme it comes from, the way
                        # componentType is annotated, so the vocabulary behind the const is
                        # discoverable rather than an undocumented magic string.
                        _sch = _term_scheme([val])
                        if _sch:
                            sel = dict(sel, **{"schema:inDefinedTermSet": _sch})
                        # Basic fields inside the branch are required THERE, not on the item as a
                        # whole: "if this is the analyst Role, it must carry the analyst's name".
                        # Without it the branch only described the leaf's shape, so a matching
                        # element that omitted the leaf entirely still validated.
                        then = {"properties": nested}
                        then.update(_require(sorted(n for n in br.required if n in nested),
                                             nested, scope))
                        cond.append({"if": {"properties": {skey: sel}, "required": [skey]},
                                     "then": then})
                # Tools and reagents are optional collections -- a TAPP need not own software or
                # reference materials in every role the workbook enumerates. What is NOT optional
                # is saying which role a member plays, so the role key is required on every member
                # OF ITS KIND instead of each role being required to exist. (The role's value is
                # held to the enum by tappDefinition / geochemBaseProfile.)
                #
                # Per kind, keyed on the Wikidata term, since 2026-11-11. Tools, reagents and
                # instruments now share schema:instrument, so the earlier form -- `required` on
                # every item, emitted when the array's only selector was a role key -- would have
                # demanded ada:toolRole of an instrument the moment a block placed tools and no
                # instrument in that array, as a module block does.
                for rk in sorted({sk for sk, _ in node.branches if sk in ROLE_KEYS}):
                    cond.append({"if": kind_test(rk), "then": {"required": [rk]}})
                items = {"type": "object", "allOf": cond} if cond else {"type": "object"}
            out = {"type": "array", "items": items}
            # per-branch presence: a $ref branch is optional-and-at-most-one; a required object
            # branch must be CONTAINED (selector key = the token/name).
            allof = []
            for (skey, val), br in node.branches.items():
                skey = skey or node.selkey
                if isinstance(br, Leaf):
                    allof.append({"contains": br.schema, "minContains": 0, "maxContains": 1})
                elif (skey, val) in node.required:
                    key_c = ({"contains": _token_const(val, skey)} if skey in ARRAY_VALUED
                             else _token_const(val, skey))
                    _sch = _term_scheme([val])
                    if _sch:
                        key_c = dict(key_c, **{"schema:inDefinedTermSet": _sch})
                    allof.append({"contains": {"properties": {skey: key_c},
                                               "required": [skey]}})
            if allof:
                out["allOf"] = allof
            # Also here, not only on the bare-append tail below. An analyte-column array populates
            # `branches`, so it returns through THIS path -- and emitting the cardinality only on
            # the other one produced `required` without `minItems` for 16 blocks (8 ICPMS
            # techniques x tapp + profile), which is the vacuous pairing this fix exists to remove:
            # `required` alone is satisfied by [].
            if node.min_items is not None:
                out["minItems"] = node.min_items
            return out
        if isinstance(node.append, Leaf):
            out = {"type": "array", "items": node.append.schema}
        elif isinstance(node.append, Obj):
            out = {"type": "array", "items": to_schema(node.append, scope=scope)}
        else:
            out = {"type": "array"}
        if node.min_items is not None:
            out["minItems"] = node.min_items
        return out
    raise TypeError(node)


# ---------- serialize IR -> JSON-LD instance (Phase 2, same merger) ----------
def to_instance(node):
    if isinstance(node, Leaf):
        s = node.schema
        if isinstance(s, dict) and set(s.keys()) == {"const"}:   # a selector key -> its literal value
            return s["const"]
        return s                                                  # a placeholder value or built element
    if isinstance(node, AddlType):                               # array-valued key: [tokens, +row value]
        return list(node.consts) + ([node.item_leaf] if node.item_leaf is not None else [])
    if isinstance(node, Obj):
        out = {}
        if node.types:
            out["@type"] = list(node.types)
        for k, v in node.props.items():
            out[k] = to_instance(v)
        return out
    if isinstance(node, Arr):
        # Emit BOTH selector branches and a bare "[]" append when they coexist: schema:object can
        # carry a selector-keyed materialsample (Sample Form) AND a bare target-material DefinedTerm
        # (Target Material) — dropping the append lost the latter entirely.
        out = [to_instance(v) for v in node.branches.values()]
        if node.append is not None:
            out.append(to_instance(node.append))
        return out
    raise TypeError(node)


# ---------- leaf schema from workbook Data Type ----------
# A transcriber records "missing" when the source -- typically the publication being transcribed --
# does not state a controlled field. Omitting the key instead would lose the distinction between
# "checked, not reported" and "nobody looked", so every controlled enum admits the sentinel. It is
# not published as a vocabulary concept (build_vocab_catalog filters it with
# _tapp_lib.is_sentinel_value): it marks the absence of a value, not one of them.
SENTINEL = "missing"


def with_sentinel(values):
    out = list(values)
    if SENTINEL not in out:
        out.append(SENTINEL)
    return out


# A Data Type that means schema:QuantitativeValue -- a number WITH its unit, as an object, not a
# bare scalar. Every other Data Type maps to a scalar JSON type, which is why a pixel count came
# out as anyOf[integer, string] while the base blocks declared schema:width as a QuantitativeValue
# object: a value satisfying either violated the other, and nothing caught it because the two
# blocks validate separately.
#
# THE DECIDING REASON IS SCHEMA.ORG ITSELF: the expected range of schema:width and schema:height is
# schema:QuantitativeValue (or schema:Distance). A bare integer is not merely ambiguous there, it is
# off-range for the property -- so a generator that can only emit scalars cannot express these two
# properties correctly at all. The unit argument that geochemProduct already records ("the same
# property carries physical dimensions elsewhere, so the unit has to be stated") is the second
# reason, not the first.
#
# Matched as a SUFFIX token so it composes with the existing vocabulary rather than replacing it:
# "Integer (QuantitativeValue)" and "Numeric (nm) (QuantitativeValue)" both work, and the unit named
# in the cell still reaches schema:unitText.
QV_TOKEN = "quantitativevalue"


def is_quantitative(dtype):
    """True when a Data Type cell asks for a QuantitativeValue object.

    A separate predicate rather than a new jtype() return value, deliberately: jtype feeds
    ada:dataType as a const and a dozen `in ("number", "integer")` tests across five tools, so a
    new token there would change emitted schemas far from this property. The scalar type a cell
    also names stays available for schema:value inside the object.
    """
    return QV_TOKEN in (dtype or "").lower().replace(" ", "")


def quantitative_leaf(desc, dtype):
    """A schema:QuantitativeValue object, shaped exactly as BaseSchema/image $defs/PixelDimension.

    Kept in step with that declaration on purpose. The two are not $ref-linked -- this emitter
    writes technique overlays and cannot reference a base block by pointer from here -- so the only
    thing holding them together is that they are the same shape.

    ONE DIFFERENCE IS INTENDED, and it is named here so a reader comparing the two does not try to
    reconcile it: schema:value is `integer` when the cell says Integer, where PixelDimension says
    `number`. That narrows rather than conflicts -- every integer is a number, so the two compose
    to `integer` under allOf and a pixel count is correctly refused a fractional value. Everything
    else, @type included, is byte-identical; a sweep that finds any OTHER difference has found
    drift.
    """
    inner = "number" if ("integer" not in (dtype or "").lower()) else "integer"
    s = {
        "type": "object",
        "properties": {
            "@type": {"type": "array", "items": {"type": "string"},
                      "contains": {"const": "schema:QuantitativeValue"}, "minItems": 1},
            "schema:value": {"type": inner},
            "schema:unitText": {"type": "string"},
        },
    }
    # Ask for the unit with the QV token REMOVED. build_tapp.unit takes the first parenthetical, so
    # "Integer (QuantitativeValue)" handed it back "QuantitativeValue" and pinned
    # schema:unitText: {const: "QuantitativeValue"} -- a nonsense unit, on a shape that otherwise
    # looked exactly right. The pipeline exited 0 and the emitted object passed every check, because
    # nothing validates that a unit string names a unit.
    bare = re.sub(r"\(\s*quantitativevalue\s*\)", "", dtype or "", flags=re.I)
    unit = b.unit(bare) if hasattr(b, "unit") else None
    # The cell named the unit, so pin it; a cell that only says a unit EXISTS leaves it free. The
    # UNIT_UNNAMED test mirrors build_tapp.param_template_def rather than restating it, because
    # omitting it pinned schema:unitText to the literal "<unnamed unit>" -- a const no instance can
    # ever satisfy, which turns "unit not fixed here" into "this property is unsatisfiable".
    if unit and unit != b.UNIT_UNNAMED:
        s["properties"]["schema:unitText"] = {"const": unit}
    if desc:
        s = {"description": desc, **s}
    return s


def leaf_for(desc, dtype, enum=None, default=None):
    dl = (dtype or "").lower()
    # Checked before the scalar branches, because a QuantitativeValue cell also names a scalar type
    # ("Integer (QuantitativeValue)") and would otherwise be caught by the integer branch below.
    if is_quantitative(dtype) and not enum:
        return quantitative_leaf(desc, dtype)
    # Also before the scalar branches: a pair cell names a scalar type too
    # ("Numeric pair") and would otherwise be caught by the numeric branch below.
    # b.is_pair / b.pair_leaf, not local copies: build_tapp is the one home for Data Type
    # parsing, and param_template_def needs the same predicate for the matrix route.
    if b.is_pair(dtype) and not enum:
        return b.pair_leaf(desc)
    if enum:
        strict = {"type": "string", "enum": with_sentinel(enum)}
        # "Controlled list / Text": the controlled vocabulary is guidance, but free text is
        # also admitted (publications routinely report these fields as prose or as several
        # values joined together). Emit anyOf[enum, string] so a controlled term validates on
        # the enum branch and a free-text description validates on the string branch.
        s = {"anyOf": [strict, {"type": "string"}]} if "text" in dl else strict
    elif dl.startswith("bool"):
        s = {"type": "boolean"}
    elif "integer" in dl:
        s = {"anyOf": [{"type": "integer"}, {"type": "string"}]}
    elif "numeric" in dl or "number" in dl:
        s = {"anyOf": [{"type": "number"}, {"type": "string"}]}
    else:
        s = {"type": "string"}
    if desc:
        s = {"description": desc, **s}
    if default is not None:
        s["default"] = default
    return s


# ---------- drive from a workbook + its schemapaths.json ----------
def _load_rows(tapp):
    """{item -> {desc, P, A, dtype}} from the workbook (mirrors build_tapp column detection)."""
    # Local, like `import _tapp_lib as _L` below: build_tapp imports _tapp_lib only inside
    # functions and THIS module imports build_tapp, so a module-level import inverts the cycle.
    import _tapp_lib as _L
    b.configure(tapp)
    rows = tapp_source.rows(b.XLSX)        # .csv or .xlsx
    H = [b.norm(v).lower() for v in rows[0]]
    # "Procedure-Level Tier" since the 2026-08 delivery; "Protocol-Level Tier" before it. Both are
    # accepted because a missed tier column is SILENT — g() yields "", every row reads as neither
    # Basic nor Advanced, and the schema quietly loses its required-branch constraints instead of
    # failing. (bootstrap_schemapaths.load_rows already accepted both spellings.)
    ci = {"P": next((i for i, v in enumerate(H) if v.startswith(("procedure", "protocol"))), None),
          "A": next((i for i, v in enumerate(H) if v.startswith("analysis")), None),
          "dt": next((i for i, v in enumerate(H) if v == "data type"), None),
          "ex": next((i for i, v in enumerate(H) if v.startswith("example")), None),
          # Column K, added upstream in tapp b6af32d. NOTE the "procedure" prefix on "P"
          # above ALSO matches "Procedure Value"; it is correct only because
          # "Procedure-Level Tier" sits at a lower index and next() takes the first match.
          "pv": next((i for i, v in enumerate(H) if v == "procedure value"), None)}
    out = {}
    for r in rows[1:]:
        item = b.norm(r[0])
        if not item or re.match(r"^\d+\.\s", item):
            continue
        g = lambda k: b.norm(r[ci[k]]) if ci[k] is not None and ci[k] < len(r) else ""
        # The tier vocabulary SPLIT upstream (tapp b6af32d): Column D keeps obligation and the
        # new Column K carries where the value comes from. Derive the legacy value, because
        # read_only below tests `A not in ("Editable", "Basic", "Advanced")` -- so an
        # ex-Read-Only row arriving as "Basic" emits schema:readonlyValue FALSE and a fixed
        # protocol value becomes session-editable. Measured when this site was missed:
        # 248 keyed-table columns flipped true -> false with every example still passing.
        out[item] = {"desc": b.norm(r[1]), "P": g("P"),
                     "A": _L._derive_analysis_tier(g("P"), g("A"), g("pv"), item),
                     "dt": g("dt"), "ex": g("ex")}
    # Per-field dtype overrides in docs/<workbook>.overrides.json (ours, not Ruolin's delivery):
    # lets us retype a field to "Controlled list / Text" (enum guidance + free text) without editing
    # the Drive-synced workbook, for fields publications report as prose or several joined values.
    ovp = os.path.join(b.ROOT, "docs",
                       os.path.splitext(os.path.basename(b.XLSX))[0] + ".overrides.json")
    if os.path.exists(ovp):
        for item, o in json.load(open(ovp, encoding="utf-8")).items():
            if isinstance(o, dict) and o.get("dtype") and item in out:
                out[item]["dt"] = o["dtype"]
    return out


# registry-ref path prefix per artifact root (from the artifact's own directory)
_REG_PREFIX = {"MethodDefinition": "../../../../registry", "Dataset": "../../../../registry"}


def _is_addl_param(p: spp.ParsedPath) -> bool:
    """True for a `…<container>[schema:name='X'].schema:(value|defaultValue)` path — an ADA
    parameter resolving to a registry PropertyValue(Spec) $ref. The container is schema:additional-
    Property (method/analysis parameters) or schema:variableMeasured (reported properties: a reported
    variable is likewise a PropertyValueSpecification default / PropertyValue measured value)."""
    s = p.segments
    return (len(s) >= 2 and not s[-1].is_array and s[-1].selector is None
            and s[-1].prop in ("schema:value", "schema:defaultValue")
            and s[-2].prop in ("schema:additionalProperty", "schema:variableMeasured")
            and s[-2].selector is not None)


def analyte_column_def(name, item, desc, jtype, read_only, ptier="", atier="", prefix="ada:targetSpeciesColumn", as_value=False, scheme=None, dtype=""):
    """One generated TargetSpeciesColumn $def, mirroring build_tapp.param_template_def.

    `scheme` is the ada:vocab ConceptScheme this column's values are drawn from, or None. It is
    resolved by _vocab_scheme() against the catalog ON DISK, so a column whose property has no
    scheme is simply not annotated -- the reference can never dangle. See that function for why
    this annotation did not exist until 2026-10-28 despite the vocabularies being generated all
    along.

    Built here rather than via _tapp_lib.analyte_column_obj: that helper keys its @id off a
    module-global TAPP_NAME (which stays 'epmaTAPP' unless the legacy matrix route configured it,
    so LA-ICP-MS columns came out with epmaTAPP @ids) and returns OrderedDicts that
    yaml.safe_dump cannot represent. b.PARAM_BASE is configured per TAPP by b.configure().
    """
    base = (b.PARAM_BASE or "ada:parameter/unknownTAPP").replace("ada:parameter/", prefix + "/")
    col_id = f"{base}/{name}"
    # ada:tier is M/R/O (Mandatory/Recommended/Optional) and follows the PROCEDURE-level tier: a
    # Basic column is one the procedure must state, Advanced is recommended. It was hardcoded "M",
    # which marked every column mandatory regardless of what the workbook said. Only the base's
    # analyte-identifier column is unconditionally M, and that one lives in tappDefinition.
    tier = {"Basic": "M", "Advanced": "R"}.get(ptier, "O")
    # `dtype` is the RAW Data Type cell, carried alongside the derived `jtype` for one reason:
    # jtype() collapses "Numeric pair (um x um)" to "number", so a two-component column is
    # indistinguishable from a plain numeric one once derived. b.is_pair reads the word.
    #
    # One valtype serves both this column's schema:defaultValue (specification form) and its
    # schema:value (the $Dataset form), so the two cannot disagree about the value space. Wiring
    # it here is the other half of the same gap as param_value_def's: EPMA's *Beam Raster
    # Dimensions* is placed BOTH as an additionalProperty parameter and as a targetMaterialColumn,
    # and #328 reached only the first -- so one plan-side home of that one quantity accepted
    # [100, 100] and the other did not.
    valtype = (b.pair_leaf() if b.is_pair(dtype)
               else {"anyOf": [{"type": "number"}, {"type": "string"}]}
               if jtype in ("number", "integer") else {"type": "string"})
    # The unit the Data Type cell NAMES, pinned as a const exactly as param_template_def pins it
    # for a parameter: the workbook states the column's unit, so the schema says so too. Measured
    # 2026-12-17 and again 2026-12-18: 0 of 219 generated keyed-table column defs carried
    # schema:unitText, so a column whose cell said "Numeric (nA)" published no unit at all while
    # the same quantity placed as a PARAMETER published `{"const": "nA"}` -- one fact, two shapes,
    # decided by which slot the sidecar happened to route the row to. 18 column instances over 6
    # metadata items (Background/Peak Counting Time, Beam Current, Beam Diameter, Beam Raster
    # Dimensions, Dwell Time per Mass) across 8 wired techniques.
    #
    # NOT required, mirroring param_template_def: a column DEFINITION is a specification, and the
    # reviewer decision of 2026-08-21 requires the unit be PRESENT on the value side, which for a
    # parameter is param_value_def. Appending it to `required` here would demand every instance
    # restate a unit the column already fixes.
    #
    # UNIT_UNNAMED is deliberately NOT pinned, and this is the half of the gap that stays open:
    # the certified-value columns (`Reference Value`, `Reference Value Uncertainty`) are typed
    # "Numeric + unit / Text", and their rows span reported properties with DIFFERENT units --
    # wt% for SiO2, ppm for Pb -- so no const on the column can be right. That needs a sibling
    # unit column in the workbook (amds-ldeo/tapp#25), not a const here. See tappDefinition's
    # ada:standardTemplate description.
    _unit = b.unit(dtype)
    _unit = _unit if _unit and _unit != b.UNIT_UNNAMED else None
    if "monitoredPropertyColumn" in prefix or "channelColumn" in prefix:
        # A monitored-property value may be a delimited list (e.g. Interfering Species reports
        # several species) — allow an array of the base type alongside the literal. This is the ONLY
        # place a property value is permitted to be either a literal or a list; a deliberate
        # exception.
        #
        # The test read `channelColumn` alone, which the channel -> monitoredProperty rename made
        # unreachable: prefix is now `ada:monitoredPropertyColumn`, so the exception stopped firing
        # while build_tapp_examples._channel_value went on splitting Interfering Species on ';'.
        # Generator and schema disagreed, and exactly one example failed for it --
        # examplelaMcicpmsTAPP-Zhang2022, whose cell lists five interferences. `channelColumn` is
        # kept in the test so a legacy prefix, if one is ever passed, still behaves.
        valtype = {"anyOf": [valtype, {"type": "array", "items": valtype}]}
    if as_value:
        # A recorded column value -> schema:PropertyValue (schema:value), mirroring param_value_def.
        # $Dataset side only: the analysis records the value it actually used, never a default. A
        # procedure-side column is always a specification, however tightly it is fixed.
        props = {
            "@id": {"const": col_id},
            "@type": {"const": ["schema:PropertyValue"]},
            "schema:propertyID": {"const": [{"@id": col_id}]},
            "schema:name": {"const": item},
            "ada:dataType": {"const": jtype},
            "ada:tier": {"const": tier},
        }
        required = ["@id", "@type", "schema:propertyID", "schema:name", "ada:dataType"]
        if scheme:
            props["schema:inDefinedTermSet"] = {"const": {"@id": scheme}}
        if _unit:
            props["schema:unitText"] = {"const": _unit}
        if ptier in ("Basic", "Advanced") or atier in ("Basic", "Editable", "Advanced"):
            props["schema:value"] = valtype
            if ptier == "Basic" or atier == "Basic":
                required.append("schema:value")
        return {"title": item, "description": desc, "type": "object",
                "properties": props, "required": required}
    props = {
        "@id": {"const": col_id},
        "@type": {"const": ["schema:PropertyValueSpecification"]},
        "schema:valueName": {"const": name},
        "schema:name": {"const": item},
        "ada:dataType": {"const": jtype},
        "schema:readonlyValue": {"const": bool(read_only)},
        "ada:tier": {"const": tier},
    }
    required = ["@id", "@type", "schema:valueName", "schema:name", "ada:dataType"]
    if scheme:
        props["schema:inDefinedTermSet"] = {"const": {"@id": scheme}}
    if _unit:
        props["schema:unitText"] = {"const": _unit}
    # The column's protocol-level default, mirroring param_template_def: a column the analysis can
    # vary per analyte still has one value the procedure registers. Declared only where the
    # procedure specifies the column at all (C != N/A), and REQUIRED at Basic — the procedure must
    # state it. Without this the default had nowhere to live and no type.
    if ptier in ("Basic", "Advanced"):
        props["schema:defaultValue"] = valtype
        if ptier == "Basic":
            required.append("schema:defaultValue")
    # No `$id`: these defs are INLINED into the overlay, and an inlined $id would re-base $ref
    # resolution for that subschema. Identity lives in the @id const, matching param_template_def.
    return {"title": item, "description": desc, "type": "object",
            "properties": props, "required": required}


def _is_analyte_column(p: spp.ParsedPath) -> bool:
    """True for a `…ada:targetSpeciesTemplate.ada:targetSpeciesColumns[]` path — one per-analyte column of the
    technique's element table. The row's Data Type describes the COLUMN'S VALUE, not the array
    item, so the leaf is used to type the generated column def rather than the array's items."""
    s = p.segments
    return bool(s) and s[-1].prop in KEYED_TABLES and s[-1].is_array and s[-1].selector is None


def build(tapp):
    """Return ({root -> JSON-Schema overlay}, {registry -> {$defs}}) for one TAPP, driven entirely
    by its canonical schema paths — including instrument nesting. additionalProperty parameters
    (at any depth) resolve to registry PropertyValue / PropertyValueSpecification $defs (reusing
    build_tapp), referenced by $ref from the overlay."""
    meta = _load_rows(tapp)   # configures b.XLSX / PARAM_BASE
    sidecar = b.load_sidecar()
    import schemapath_io
    spec = schemapath_io.load_spec(schemapath_io.csv_path(b.XLSX))
    roots = {"MethodDefinition": Obj(), "Dataset": Obj()}
    registries = {"parameterTemplates": {}, "parameterValues": {}, "targetSpeciesColumns": {}}
    required = {"MethodDefinition": [], "Dataset": []}
    # Rows a composed module already supplies. They are dropped from this overlay so a shared field
    # is defined once — otherwise the technique's copy sits alongside the module's and silently wins
    # wherever the two differ, which is the drift composition exists to end. module_composition only
    # reports a row as covered when a module $def demonstrably provides it on that root.
    import module_composition as mc
    _, _covered = mc.plan(b.XLSX)
    # A module publishes its PARAMETERS as separate Param_<Side>_<name> $defs rather than inside its
    # root $def, because a module cannot constrain schema:additionalProperty - it can only offer a
    # branch to union in. So a covered parameter row must be REPLACED by the module's branch, not
    # merely dropped: dropping it removed the parameter from the technique's schema entirely while
    # its instances still carried it.
    _param_refs = mc.param_refs(b.XLSX)
    pt_seen, pv_seen = set(), set()
    for item, rec in spec.items():
        m = meta.get(item, {})
        paths = rec["path"] if isinstance(rec["path"], list) else [rec["path"]]
        # Aligned with `paths` by append order; see schemapath_io.load_spec. A keyed row's
        # container is not unconditionally required -- measured 2026-10-22, 229 of the 249 rows
        # ending at a bare "[]" are keyed, so this is the common case and not an edge one.
        keyed_flags = rec.get("keyed") or []
        for _pi, path in enumerate(paths):   # usually 1; 2 for a dual-homed editable param (TAPP default + detail value)
            keyed = keyed_flags[_pi] if _pi < len(keyed_flags) else False
            require_array = not keyed
            path = normalize_path(path)
            parsed = spp.parse(path)
            _key = mc.ms._norm(mc.ms.rename(item))
            if _key in _covered[parsed.root]:
                continue                  # the module carries this one
            require = (m.get("P") == "Basic") or (m.get("A") == "Basic")
            # A TAPP-definition property is JSON-Schema readOnly unless it is editable at the dataset
            # level (Analysis tier Editable/Basic/Advanced) — i.e. read-only / protocol-only fields are
            # locked, so a UI editing a dataset instance (which uses the TAPP) knows what it may change.
            read_only = (parsed.root == "MethodDefinition"
                         and (m.get("A") or "").strip() not in ("Editable", "Basic", "Advanced"))
            non_type = [s for s in parsed.segments if not s.is_type]
            # `is_array` is NOT excluded here, and that is the second half of one defect rather
            # than a second defect. insert() above now records a bare-"[]" terminal on its
            # parent's required set -- but wrap() keeps only `properties` from the overlay and
            # substitutes THIS list for the root's own, and the Dataset side overwrites it the
            # same way in build_pathdriven. So for a top-level field (which is what every one of
            # the 9 affected fields is -- ada:analyticalMode and ada:reportedProperties among
            # them) the insert() fix alone would have changed nothing at all: minItems would
            # arrive through `properties` and the requirement would be dropped on the floor one
            # layer up. Fixing either site alone ships a no-op.
            if (require and len(non_type) == 1 and non_type[0].selector is None
                    and (require_array or not non_type[0].is_array)):
                if non_type[0].prop not in required[parsed.root]:   # top-level direct prop, Basic tier
                    required[parsed.root].append(non_type[0].prop)
            if _is_addl_param(parsed):
                # PARAMETER COMPOSITION. module_composition._is_composable excludes
                # schema:additionalProperty from allOf composition, and rightly so: two universal
                # constraints on one closed array cannot both hold. But a module parameter does not
                # need allOf - it needs to be a BRANCH of the technique's own anyOf, which is a
                # union, not an intersection. Where a module supplies this parameter, reference its
                # Param_<Side>_<name> $def instead of minting a technique-scoped duplicate. That is
                # what gives a shared parameter ONE identity (ada:parameter/module/<Module>/<name>)
                # rather than one per consuming TAPP.
                _mref = _param_refs.get((_key, parsed.root))
                # Only compose where the technique puts the parameter in the SAME KIND of slot the
                # module does. A module parameter lives on schema:additionalProperty; where a
                # technique instead routes the field to schema:variableMeasured (a reported
                # property), the module's def is the wrong shape for that slot - it lacks the
                # cdi:InstanceVariable typing every dataset variable needs - and the wrong thing
                # semantically. Keep the technique's own def there.
                if _mref is not None and any(x.prop == "schema:variableMeasured"
                                             for x in parsed.segments):
                    _mref = None
                if _mref is not None:
                    insert(roots[parsed.root],
                           spp.ParsedPath(parsed.root, parsed.segments[:-1]),
                           element=Leaf(dict(_mref)),
                           require=(m.get("P") == "Basic") or (m.get("A") == "Basic"))
                    continue
                bd = {"item": item, "name": (sidecar.get(item, {}).get("name") or b.camel(item)),
                      "jtype": b.jtype(m.get("dt", "")), "unit": b.unit(m.get("dt", "")),
                      "desc": m.get("desc", ""), "A": m.get("A", ""),
                      # RAW Data Type, carried alongside the two derived forms: the parameter
                      # emitters annotate schema:inDefinedTermSet from it, and "controlled" is
                      # not recoverable from jtype's "string".
                      "dt": m.get("dt", "")}
                # The workbook's allowed-value list, as the SUBSCHEMA the flat
                # `$MethodDefinition.ada:<name>Default` form used to carry. Built with the same
                # leaf_for() so the two placements cannot disagree about the value space, and
                # consumed by param_template_def for schema:defaultValue. Without it, converting
                # a flat procedure half to the parameter-path form silently dropped the enum:
                # -87 members over 6 techniques, which the constraint census caught.
                # None when the Data Type names no controlled list, and then the emitter's own
                # jtype-based typing stands.
                if "controlled" in (m.get("dt") or "").lower():
                    _terms = b.enum_terms(m.get("ex")) or None
                    if _terms:
                        _dl = leaf_for(None, m.get("dt"), _terms)
                        bd["allowed_leaf"] = _dl
                if parsed.segments[-1].prop == "schema:defaultValue":
                    name, body = b.param_template_def(bd, pt_seen)
                    registries["parameterTemplates"].update(body); pt_seen.add(name)
                    ref = {"$ref": f"{_REG_PREFIX[parsed.root]}/parameterTemplates/schema.yaml#/$defs/{name}"}
                else:
                    name, body = b.param_value_def(bd, pv_seen)
                    # A reported property sitting on schema:variableMeasured is a DATASET VARIABLE as
                    # well as a PropertyValue, and the base shape requires @type to contain
                    # cdi:InstanceVariable. param_value_def pins @type to ["schema:PropertyValue"]
                    # alone - right for an additionalProperty parameter, but unsatisfiable here: no
                    # instance could match both that const and the base's contains.
                    if any(x.prop == "schema:variableMeasured" for x in parsed.segments):
                        # DISTINCT $def. param_value_def keys by TAPP + bare name, so an item placed
                        # BOTH on a workflow step and on schema:variableMeasured shares one def -
                        # and extending @type for the variable placement would impose
                        # cdi:InstanceVariable on the step parameter too, which then matches no
                        # branch. Channel columns solve the same collision with an AnalysisValue
                        # suffix; this is that pattern for reported properties.
                        vm_name = name + "Variable"
                        blk = dict(body[name])
                        blk["properties"] = dict(blk.get("properties") or {})
                        tc = dict((blk["properties"].get("@type") or {}))
                        if isinstance(tc.get("const"), list) and CDI_VARIABLE not in tc["const"]:
                            tc["const"] = tc["const"] + [CDI_VARIABLE]
                        blk["properties"]["@type"] = tc
                        body = {vm_name: blk}
                        name = vm_name
                    registries["parameterValues"].update(body); pv_seen.add(name)
                    ref = {"$ref": f"{_REG_PREFIX[parsed.root]}/parameterValues/schema.yaml#/$defs/{name}"}
                if read_only:
                    ref["readOnly"] = True   # $ref + sibling keyword is valid in JSON Schema 2020-12
                truncated = spp.ParsedPath(parsed.root, parsed.segments[:-1])
                vm = any(s.prop == "schema:variableMeasured" for s in parsed.segments)
                # A Basic-tier reported property IS required, exactly like any other Basic field, so
                # it earns a hard `contains` here too. (This previously suppressed `contains` for
                # every schema:variableMeasured entry, which made a Basic reported property optional.)
                insert(roots[parsed.root], truncated, element=Leaf(ref), require=require,
                       require_array=require_array)
                if vm:
                    # schema:variableMeasured is the CDIF slot for the dataset's ACTUAL measured
                    # variables, which are dataset-specific and arbitrary — not merely the TAPP's
                    # reported properties. Narrowing `items` to the reported-property branches alone
                    # made every real variable (measurement_value, position_x) invalid. Permit the
                    # generic CDIF variable alongside them; the base schema still enforces its shape.
                    arr = _vm_array(roots[parsed.root], truncated)
                    if isinstance(arr, Arr) and GENERIC_VARIABLE not in arr.extra_items:
                        arr.extra_items.append(GENERIC_VARIABLE)
                continue
            if _is_analyte_column(parsed):
                cfg = KEYED_TABLES[parsed.segments[-1].prop]
                # One generated TargetSpeciesColumn def per row, referenced as a permitted item of the
                # array. The defs are INLINED downstream (build_pathdriven) rather than $ref'd to
                # the shared registry: that registry keys defs by bare name, so a column name used
                # by two TAPPs (e.g. detectionLimit) would resolve to the other TAPP's def and its
                # @id const — the same reason parameter defs are inlined.
                bare = sidecar.get(item, {}).get("name") or b.camel(item)
                name = b.def_key(bare)   # TAPP-namespaced: the registry is shared across TAPPs
                # A dual-homed channel column defines TWO shapes under one name — a procedure default
                # (PropertyValueSpecification on $MethodDefinition) and an analysis value
                # (PropertyValue on $Dataset). Keep them as distinct $defs so one does not overwrite
                # the other in the shared registry (which made an editable procedure column adopt its
                # dataset counterpart's PropertyValue form).
                if cfg["registry"] == "monitoredPropertyColumns" and parsed.root == "Dataset":
                    name = name + "AnalysisValue"
                # @id namespace per table: analyteColumns -> ada:targetSpeciesColumn, channelColumns ->
                # ada:monitoredPropertyColumn, reportedPropertyColumns -> ada:reportedPropertyColumn.
                # Channel columns type by tier+root: a read-only procedure column and EVERY dataset
                # column record a fixed value (schema:PropertyValue); an editable procedure column
                # registers a default (schema:PropertyValueSpecification). Analyte columns keep the
                # specification form.
                # A keyed-table COLUMN is a column DEFINITION, and the base (KeyedTableColumn)
                # types every one of them schema:PropertyValueSpecification. Read-only does not make
                # a definition into a measurement - it is a property OF the specification, which is
                # what schema:readonlyValue exists for and which the specification branch already
                # emits. Routing read-only procedure columns to the value branch contradicted the
                # base (allOf: PropertyValue const vs a contains for PropertyValueSpecification -
                # unsatisfiable), and did it only for channels: all 282 analyte columns were already
                # specifications. The value form is right on the $DATASET side alone, where the
                # member is not a column definition but the value the analysis actually recorded.
                as_value = (cfg["registry"] == "monitoredPropertyColumns" and parsed.root == "Dataset")
                registries.setdefault(cfg["registry"], {})[name] = analyte_column_def(
                    bare, item, m.get("desc", "") or "", b.jtype(m.get("dt", "")), read_only,
                    ptier=(m.get("P") or "").strip(), atier=(m.get("A") or "").strip(),
                    prefix="ada:" + cfg["registry"].rstrip("s"), as_value=as_value,
                    # The column's values come from a controlled list -> point at the scheme that
                    # holds it. Resolved against the catalog on disk, so a property with no scheme
                    # is left unannotated rather than given a reference that resolves nowhere.
                    # `bare` is the property name, which is what the consolidated scheme is keyed
                    # on; m["dt"] is the Data Type column, which is what says "controlled".
                    scheme=_vocab_scheme(bare, m.get("dt", "")),
                    # RAW Data Type as well as the derived jtype above: the arity of a
                    # "Numeric pair" cell does not survive jtype().
                    dtype=m.get("dt", ""))
                ref = {"$ref": f"{_REG_PREFIX[parsed.root]}/{cfg['registry']}/schema.yaml"
                                f"#/$defs/{name}"}
                insert(roots[parsed.root], parsed, element=Leaf(ref), branch_key=name, require=require,
                       require_array=require_array)
                # keep the base's identifier column permissible under the narrowed `items`
                arr = roots[parsed.root].props.get(cfg["template"])
                arr = arr.props.get(parsed.segments[-1].prop) if isinstance(arr, Obj) else None
                # One ref per cross-product half, so a (standard, reported property) or
                # (target material, target species) row can name both halves. extra_items PERMITS
                # without `contains`ing, so adding a half widens `items` and cannot fail a
                # technique whose generated table does not declare that column.
                if isinstance(arr, Arr):
                    for _idref in identifier_refs(parsed.segments[-1].prop):
                        if _idref not in arr.extra_items:
                            arr.extra_items.append(_idref)
                continue
            if parsed.segments[-1].prop in DEFAULT_ROW_ARRAYS:
                # a template's default-ROW array (defaultAnalytes/defaultChannels): the leaf is the
                # string|DefinedTerm array, not the row's scalar Data Type. Overriding the base's
                # array constraint with the row's {type:string} otherwise made every list invalid.
                insert(roots[parsed.root], parsed,
                       {"type": "array", "items": DEFAULT_ROW_ITEMS}, require=require,
                       require_array=require_array)
                continue
            enum = None
            dl = (m.get("dt") or "").lower()
            if "controlled" in dl:
                enum = b.enum_terms(m.get("ex")) or None
            leaf = leaf_for(m.get("desc"), m.get("dt"), enum)
            # A controlled list that lands on a bare scalar -- $MethodDefinition.ada:signalCollectionMode,
            # or an instrument component's schema:name inside its hasPart branch -- has no object to
            # hang an instance property on, so the scheme is annotated on the SCHEMA NODE, beside the
            # enum it documents. Bare CURIE, the form to_schema already uses for a selector token's
            # scheme and apply_productType_enum.py for a declaration's; the {"const": {"@id": ...}}
            # form is for the two places the annotation is an instance property (columns, parameters).
            _lsch = _vocab_scheme(sidecar.get(item, {}).get("name") or b.camel(item), m.get("dt", ""))
            if _lsch:
                leaf = {**leaf, "schema:inDefinedTermSet": _lsch}
            if read_only:
                leaf = {**leaf, "readOnly": True}
            insert(roots[parsed.root], parsed, leaf, require=require, require_array=require_array)
    out = {r: to_schema(o) for r, o in roots.items()}
    pin_used_kinds(out["Dataset"])
    return out, registries, required


# base building block each overlay extends via allOf (relative to the artifact's own dir)
_BASE_REF = {"MethodDefinition": "../../../../BaseSchema/tappDefinition/schema.yaml",
             "Dataset": "../../../../BaseSchema/adaProduct/schema.yaml"}


def wrap(root, overlay, required, title=None, description=None, module_refs=()):
    """Wrap an overlay as a full artifact schema: allOf[{$ref base}, *modules, {overlay + required}].

    The module refs sit between the base and this technique's own properties, which is only
    presentation — allOf is unordered — but reads as inherit, then compose, then specialise.
    """
    inner = {"type": "object", "properties": overlay.get("properties", {})}
    if required:
        inner["required"] = required
    out = {"$schema": "https://json-schema.org/draft/2020-12/schema"}
    if title:
        out["title"] = title
    if description:
        out["description"] = description
    out["allOf"] = [{"$ref": _BASE_REF[root]}, *module_refs, inner]
    return out


def full_tapp(tapp):
    """Assemble the complete path-driven TAPP artifact: wrapped schema + registries + Dataset overlay."""
    overlays, registries, required = build(tapp)
    tapp_schema = wrap("MethodDefinition", overlays["MethodDefinition"], required["MethodDefinition"],
                       title=b.CFG.get("title"), description=b.CFG.get("description"))
    return tapp_schema, registries, overlays["Dataset"]


def _ref_names(node, acc):
    if isinstance(node, dict):
        r = node.get("$ref", "")
        m = re.search(r"/(parameterTemplates|parameterValues)/schema\.yaml#/\$defs/(.+)$", r)
        if m:
            acc.setdefault(m.group(1), set()).add(m.group(2))
        for v in node.values():
            _ref_names(v, acc)
    elif isinstance(node, list):
        for v in node:
            _ref_names(v, acc)
    return acc


def _shipped_top_props(tapp):
    import yaml
    p = os.path.join(b.TAPP_DIR, "schema.yaml")
    d = yaml.safe_load(open(p, encoding="utf-8"))
    for blk in d.get("allOf", []):
        if isinstance(blk, dict) and blk.get("type") == "object":
            return set((blk.get("properties") or {}).keys())
    return set()


def _self_test(tapp="laicpmsTAPP", out_dir=None):
    import jsonschema
    tapp_schema, registries, dataset_overlay = full_tapp(tapp)
    print(f"=== {tapp}: path-driven TAPP artifact (base allOf-wrapped) ===")
    # 1. structural validity
    try:
        jsonschema.Draft202012Validator.check_schema(tapp_schema)
        print("check_schema (wrapped TAPP): OK")
    except jsonschema.SchemaError as e:
        print(f"check_schema: FAIL — {e.message}"); return 1
    # 2. $ref consistency: every registry $ref must resolve to a generated $def
    used = _ref_names(tapp_schema, {})
    dangling = {reg: sorted(names - set(registries[reg])) for reg, names in used.items()
                if names - set(registries[reg])}
    print("$ref consistency:", "OK (every ref has a generated $def)" if not dangling else f"DANGLING {dangling}")
    overlay_props = tapp_schema["allOf"][1]["properties"]
    print(f"TAPP overlay: {len(overlay_props)} props, {len(tapp_schema['allOf'][1].get('required', []))} required; "
          f"registries: {len(registries['parameterTemplates'])} templates + {len(registries['parameterValues'])} values; "
          f"Dataset overlay (for detail rework): {len(dataset_overlay.get('properties', {}))} props")
    # 3. diff vs the shipped (tier-matrix) schema
    shipped = _shipped_top_props(tapp)
    gen = set(overlay_props)
    print(f"\n--- top-level property diff vs shipped {tapp}/schema.yaml ---")
    print(f"  added by path-driven ({len(gen - shipped)}): {sorted(gen - shipped)[:12]}")
    print(f"  gone from shipped   ({len(shipped - gen)}): {sorted(shipped - gen)[:12]}")
    print(f"  unchanged           ({len(gen & shipped)})")
    # 4. write the generated artifact to a sandbox for inspection (non-destructive)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, f"{tapp}.schema.json"), "w", encoding="utf-8") as f:
            json.dump(tapp_schema, f, indent=2, ensure_ascii=False)
        with open(os.path.join(out_dir, f"{tapp}.registries.json"), "w", encoding="utf-8") as f:
            json.dump(registries, f, indent=2, ensure_ascii=False)
        print(f"\nwrote generated artifact to {out_dir}")
    return 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    od = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--out=")), None)
    sys.exit(_self_test(args[0] if args else "laicpmsTAPP", out_dir=od))
