"""Phase 2 of the nested-interpreter work: EXAMPLE EMITTER.

Builds a JSON-LD example instance for a TAPP from its canonical schema paths, reusing the SAME
merger as the schema emitter (schema_path_emitter.insert / Obj/Arr/Leaf/Collision) — only the leaf
differs: here a leaf is a placeholder VALUE (or, for additionalProperty parameters, a full
PropertyValue/PropertyValueSpecification instance derived from the registry $def). to_instance()
serializes the shared tree to instance JSON.

The generated example is validated against the path-driven SCHEMA (schema_path_emitter.build) made
self-contained (registry $defs inlined, $refs localised) — proving schema and example are mutually
consistent. This is the last piece needed to flip a TAPP to path-driven and go green end-to-end.

    python tools/schema_path_example_emitter.py            # build + validate laicpms example
    python tools/schema_path_example_emitter.py <tapp> --out=<dir>
"""
import json
import os
import copy
import re
import sys
import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_tapp as b
import schema_path_parser as spp
import schema_path_emitter as e
import _tapp_lib as _sent   # the one definition of the sentinel vocabulary

ROOT = e.ROOT

# a plausible instance @type / @context for the TAPP plan (mirrors the shipped examples).
# schema:HowTo since 2026-11-11, so a bare {@id} link to the TAPP from an analysis event's
# schema:actionProcess is a link to a HowTo; cdi:Activity dropped at the same time.
_TAPP_TYPE = ["prov:Plan", "schema:Action", "ada:TAPPDefinition", "bios:LabProtocol", "schema:HowTo"]
# "ex" is declared because every example this emitter writes USES it -- the root @id is
# f"ex:{tapp}-P0" and assign_instrument_ids mints ex:instrument/<Token> -- and an undeclared
# prefix is not a CURIE: the JSON-LD uplift drops the term instead of expanding it, so the
# identifiers silently vanish from the RDF the SHACL shapes are run against. 537 generated
# examples were in that state. https://example.org/ is the value the 112 examples that DO
# declare it already use (and RFC 2606 reserves it for documentation); one prefix, one IRI.
_CTX = {"schema": "http://schema.org/", "ada": "https://ada.astromat.org/metadata/",
        "ex": "https://example.org/",
        "cdi": "http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/", "prov": "http://www.w3.org/ns/prov#",
        "bios": "https://bioschemas.org/", "dqv": "http://www.w3.org/ns/dqv#"}


def instance_from_def(s):
    """A minimal valid instance satisfying a generated registry $def (const -> its value; typed -> a
    placeholder)."""
    if "const" in s:
        # DEEP COPY, never the const object itself. Returning s["const"] by reference made every
        # generated instance ALIAS the loaded schema: a later in-place edit of the instance (adding
        # a @type, filling a value) mutated the schema's own const, and because one $def serves many
        # examples the damage accumulated across a run - which is how a channel column's
        # @type const grew from ["schema:PropertyValue"] to ["schema:PropertyValue",
        # "schema:PropertyValueSpecification"] while the file on disk stayed correct.
        return copy.deepcopy(s["const"])
    # a resolved column def often nests its shape under allOf (base column shape + pinned consts);
    # merge the members' properties/required so the identifier column instantiates from its consts.
    props, req = dict(s.get("properties") or {}), list(s.get("required") or [])
    for m in (s.get("allOf") or []):
        if isinstance(m, dict):
            props.update(m.get("properties") or {})
            req += (m.get("required") or [])
    if props:
        keys = req or list(props)
        return {k: instance_from_def(props[k]) for k in keys if k in props}
    t = s.get("type")
    if t == "boolean":
        return True
    if t in ("number", "integer"):
        return 1
    if "anyOf" in s:
        return (1 if any(br.get("type") in ("number", "integer") for br in s["anyOf"])
                else _sent.SENTINEL_TEXT_UNNAMED)
    return _sent.SENTINEL_TEXT_UNNAMED


_MODPARAM_CACHE = {}


def _module_param_def(item, root):
    """The module Param_ $def that supplies `item` on `root`, or None.

    Mirrors the composition schema_path_emitter performs, so schema and example agree on which
    parameters are module-owned and therefore carry ada:parameter/module/<Module>/<name>.
    """
    import module_composition as mc
    key = b.XLSX
    if key not in _MODPARAM_CACHE:
        refs = mc.param_refs(b.XLSX)
        loaded = {}
        for k, ref in refs.items():
            path, frag = ref["$ref"].split("#/$defs/")
            f = os.path.normpath(os.path.join(ROOT, "_sources", path.replace("../", "")))
            if f not in loaded:
                try:
                    loaded[f] = (yaml.safe_load(open(f, encoding="utf-8")) or {}).get("$defs") or {}
                except Exception:
                    loaded[f] = {}
            d = loaded[f].get(frag)
            if d:
                _MODPARAM_CACHE.setdefault(key, {})[k] = d
        _MODPARAM_CACHE.setdefault(key, {})
    return _MODPARAM_CACHE[key].get((mc.ms._norm(mc.ms.rename(item)), root))


# The Wikidata kind terms of a schema:instrument item (CDIF cdifProvActivity, 2026-11-11): what an
# activity, a plan or a step used is one array, and the term in each item's schema:additionalType
# says which kind the item is. Written as the ENTITY IRI, never the /wiki/ page URL -- the entity
# names the concept, the page names a web page about it. The page URL was the instrument's term
# until 2026-11-11, and is still recognised below so a node carrying it is migrated, not misread.
WIKIDATA_ENTITY = "https://www.wikidata.org/entity/"
WIKIDATA_INSTRUMENT = WIKIDATA_ENTITY + "Q3099911"
WIKIDATA_SOFTWARE = WIKIDATA_ENTITY + "Q7397"
WIKIDATA_REAGENT = WIKIDATA_ENTITY + "Q2356542"
KIND_TERM = {"instrument": WIKIDATA_INSTRUMENT, "software": WIKIDATA_SOFTWARE,
             "reagent": WIKIDATA_REAGENT}
_KIND_BY_Q = {"Q3099911": "instrument", "Q7397": "software", "Q2356542": "reagent"}
# @type each kind gets when the builder supplied none: the instrument building block's pair, the
# Bioschemas ComputationalTool type, and -- for a reagent, whose @type says what the material IS
# -- DefinedTerm, the registry-entry case and the one the type fill used to choose.
KIND_DEFAULT_TYPE = {"instrument": ["schema:Product", "schema:Thing"],
                     "software": ["schema:SoftwareApplication"],
                     "reagent": ["schema:DefinedTerm"]}


def _kind_q(ref):
    """The Q-number of a Wikidata kind term in any spelling (entity IRI, /wiki/ URL, wd: CURIE)."""
    if not isinstance(ref, str):
        return None
    for pre in (WIKIDATA_ENTITY, "https://www.wikidata.org/wiki/", "http://www.wikidata.org/entity/",
                "wd:"):
        if ref.startswith(pre) and ref[len(pre):] in _KIND_BY_Q:
            return ref[len(pre):]
    return None


def resource_kind(item):
    """'instrument' | 'software' | 'reagent' for one schema:instrument item; None for a bare {@id}.

    The kind term in schema:additionalType decides when there is one. Otherwise the item is read
    the way a sidecar path selects it: ada:toolRole makes it a tool, ada:reagentRole a reagent, and
    anything else -- an item selected by its schema:additionalType token -- an instrument.
    """
    if not isinstance(item, dict) or set(item) <= {"@id"}:
        return None
    for x in item.get("schema:additionalType") or []:
        q = _kind_q(x.get("@id") if isinstance(x, dict) else None)
        if q:
            return _KIND_BY_Q[q]
    if "ada:toolRole" in item or "schema:SoftwareApplication" in (item.get("@type") or []):
        return "software"
    if "ada:reagentRole" in item:
        return "reagent"
    return "instrument"


def set_kind_term(node, kind):
    """Make `node`'s schema:additionalType carry exactly the entity-IRI kind term for `kind`.

    Rewrites a kind term in another spelling in place (keeping its position) rather than
    appending beside it, so a node is never left carrying two kinds -- CDIF requires exactly one.
    """
    at = node.get("schema:additionalType")
    if not isinstance(at, list):
        at = [] if at is None else [at]
        node["schema:additionalType"] = at
    want = KIND_TERM[kind]
    hit = False
    for i, x in enumerate(at):
        if isinstance(x, dict) and _kind_q(x.get("@id")):
            if not hit:
                at[i] = {"@id": want}
                hit = True
            else:
                at[i] = None
    at[:] = [x for x in at if x is not None]
    if not hit:
        at.append({"@id": want})


def _slug(v, fallback):
    return re.sub(r"[^A-Za-z0-9]+", "-", str(v or "")).strip("-") or fallback


def _type_token(node, fallback):
    """The instrument/component type token: the first plain string in schema:additionalType.

    additionalType carries a URI-shaped value as a sealed {"@id": ...} reference and a free label as
    a plain string, so the plain string is the readable type name ('SEM', 'Laser Ablation System').
    """
    t = next((x for x in (node.get("schema:additionalType") or []) if isinstance(x, str)), None)
    return _slug(t, fallback)


def doc_scope(doc):
    """The token that scopes identifiers minted inside `doc`, taken from the document's own @id.

    An instrument is a sub-resource of the document that describes it, so that document's identity
    is what makes the instrument's identity its own. Nothing else available here is unique per
    document: the TYPE token is shared by every example of a technique.
    """
    r = doc.get("@id")
    if not isinstance(r, str) or not r:
        return None
    tail = r.rstrip("/").rsplit("/", 1)[-1] if "/" in r else r.split(":", 1)[-1]
    return _slug(tail, "") or None


def instrument_id(token, scope):
    """The @id of an instrument of type `token`, inside a document scoped by `scope`.

    Derived rather than sequential so it is stable across regenerations: a counter would rewrite
    every example on every run and break `Regenerate twice and compare`.
    """
    return "ex:%s/instrument/%s" % (scope, _slug(token, "instrument"))


def label_defined_terms(doc):
    """Give every inline DefinedTerm and DefinedTermSet in `doc` a schema:name.

    The emitter satisfies the inline branch of `schema:inDefinedTermSet` -- a
    schema:DefinedTermSet of schema:hasDefinedTerm entries -- without naming anything,
    because schema:name is optional there. CDIF's cdifd:CDIFDefinedTermShape requires a
    name or an identifier, and that is the whole of 270 of the 273 distinct findings the
    vendored CDIF shapes report against this corpus.

    A TERM takes its own schema:termCode: for these the code IS the label ("xenon", "SDD",
    "Integral"), so nothing is asserted that the data did not already carry. A SET takes
    the name of the column it annotates plus " vocabulary", which is why the walk carries
    the nearest enclosing schema:name down with it.

    An existing name is never overwritten -- a label a person chose outranks one derived
    from a code. A term with neither name nor termCode is left alone rather than given a
    placeholder: an unnameable term is a real defect and should keep failing.

    Call beside assign_instrument_ids: this needs the built document, and it must run
    BEFORE the sentinel fills, which would otherwise write "missing" into the absent name.
    """

    def types_of(node):
        t = node.get("@type")
        return t if isinstance(t, list) else ([t] if t else [])

    def walk(node, owner):
        if isinstance(node, dict):
            kinds = [str(t) for t in types_of(node)]
            if any(t.endswith("DefinedTermSet") for t in kinds):
                if "schema:name" not in node and owner:
                    node["schema:name"] = "%s vocabulary" % owner
            elif any(t.endswith("DefinedTerm") for t in kinds):
                if "schema:name" not in node and node.get("schema:termCode"):
                    node["schema:name"] = node["schema:termCode"]
            # The name in scope for anything BELOW this node. A column's own name is what
            # its term set is named after, so it has to survive the descent.
            name = node.get("schema:name")
            here = owner
            if isinstance(name, str) and not any(t.endswith("DefinedTerm") for t in kinds):
                here = name
            for v in node.values():
                walk(v, here)
        elif isinstance(node, list):
            for v in node:
                walk(v, owner)

    walk(doc, None)
    return doc


def assign_instrument_ids(doc):
    """Mint the document-scoped @id of every instrument and inline component in `doc`.

    Identity is separate from normalize_instrument_tree's structural work because it needs the whole
    DOCUMENT, and the normalizer runs before the document has one: route() normalizes each root
    instance it builds and build_pathdriven wraps that in the @id afterwards. Minting there could
    only derive an identifier from the TYPE token, and a type is not an identity --
    `ex:instrument/SEM` was ONE JSON-LD node in 85 documents, each giving it a different
    manufacturer, model and name, and `ex:instrument/nxs-BaseClass-NXinstrument` -- the NeXus BASE
    CLASS, a type URI used as an identifier -- was one node in 113.

    Nothing in the repo could see it: an @id is not a constraint, so constraint_census is
    structurally blind to it, and no schema pins uniqueness, so validate_examples passed 657/657
    over it.

    Call AFTER the document's @id exists and BEFORE the sentinel fills, which would otherwise find a
    required @id absent and write "missing" into it.

    Ids are overwritten, because every caller owns the document it passes. An AUTHORED id survives
    because no generator rebuilds the file carrying it; normalize_instrument_tree is what runs over
    those, and it leaves @id alone.
    """
    scope = doc_scope(doc)
    if scope is None:
        # Fail closed and loud. Scoping is the whole point, and the alternative -- falling back to
        # the type token -- is the degenerate identifier this function exists to retire.
        raise ValueError("cannot scope instrument identifiers: the document carries no @id")
    used = set()

    def unique(base):
        cand, n = base, 2
        while cand in used:
            cand, n = "%s-%d" % (base, n), n + 1
        used.add(cand)
        return cand

    n = [0]

    def walk(node):
        if isinstance(node, dict):
            for k, v in node.items():
                if k == "schema:instrument":
                    for i in (v if isinstance(v, list) else [v]):
                        # Instruments only. schema:instrument also holds the computational tools
                        # and reagents (2026-11-11), which are identified by name and role, not by
                        # a minted instrument id -- and a bare {@id} reference already has one.
                        if resource_kind(i) != "instrument":
                            continue
                        i["@id"] = unique(instrument_id(_type_token(i, "instrument"), scope))
                        n[0] += 1
                        for part in (i.get("schema:hasPart") or []):
                            # a component is scoped under its parent, so two instruments may each
                            # carry their own Collector without the identifiers colliding
                            if isinstance(part, dict):
                                part["@id"] = unique("%s/part/%s"
                                                     % (i["@id"], _type_token(part, "component")))
                                n[0] += 1
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)

    walk(doc)
    return n[0]


def normalize_instrument_tree(inst):
    """Supply the structural fields an instrument node needs but a schema path never names.

    THE ONE normalizer for instrument trees. Both example builders call it: build_tapp_examples for
    publication examples, and route() below for the synthetic -P0 ones. They previously had separate
    implementations, which drifted -- the synthetic one supplied @id but typed components
    ["schema:Thing"] alone, so every ICP-MS detail -P0 failed the component branch that requires
    schema:Product too. Two copies of a rule is two chances to be half-right.

    The instrument building block requires, on each node:
      * @type schema:Product -- on the instrument AND every inline component (schema:Thing is
        emitted beside it; allowed, no longer required)
      * the measuring-instrument Wikidata term, Q3099911 as the entity IRI -- on the instrument
        AND every inline component; on the instrument it is also the CDIF KIND term
      * on a component: a schema:name
      * @type on schema:model / schema:manufacturer

    schema:instrument is not only instruments since 2026-11-11: it holds the computational tools
    and reagents too, each told apart by its own kind term. So each item is classified first
    (resource_kind) and given its kind term and default @type; only an instrument gets the
    instrument treatment. A tool or reagent the builder made from an ada:toolRole /
    ada:reagentRole selector carries neither, and nothing else could supply them: the base
    schemas pin each kind's shape with an `if` keyed ON the kind term, so the validator-driven
    fills never see a requirement to read the type off.

    @id is also required -- so a monitored species can name the device, or the PART, that reports
    it -- but it is NOT minted here: an identifier has to be scoped by the document, and this
    function does not have the document at the point it runs. assign_instrument_ids does that. An
    @id already present is left alone, which is what lets a source-derived example name its own
    instruments.

    The path interpreter builds these nodes by nesting from [additionalType=...] selectors and
    carries only the metadata leaves, so the discriminators are supplied here rather than left to
    the validator-driven fills, which cannot resolve them through the instrument $def's deep anyOf.
    """
    def walk(node, is_component):
        if not isinstance(node, dict):
            return
        node.setdefault("@type", list(KIND_DEFAULT_TYPE["instrument"]))
        set_kind_term(node, "instrument")
        if is_component:
            node.setdefault("schema:name", "missing")
        m = node.get("schema:model")
        if isinstance(m, dict):
            m.setdefault("@type", ["schema:ProductModel"])
        mf = node.get("schema:manufacturer")
        if isinstance(mf, dict):
            mf.setdefault("@type", ["schema:Organization"])
        for part in (node.get("schema:hasPart") or []):
            walk(part, True)

    def find(n):
        if isinstance(n, dict):
            for k, v in n.items():
                if k == "schema:instrument":
                    for i in (v if isinstance(v, list) else [v]):
                        kind = resource_kind(i)
                        if kind == "instrument":
                            walk(i, False)
                        elif kind:
                            i.setdefault("@type", list(KIND_DEFAULT_TYPE[kind]))
                            set_kind_term(i, kind)
                find(v)
        elif isinstance(n, list):
            for v in n:
                find(v)

    find(inst)


def strip_annotation(v, m=None):
    """Drop a trailing transcription note from a cell destined for a CONTROLLED slot.

    Publication columns carry curator notes in brackets - "Multi-collector sector-field ICP-MS [all
    columns state \"multi-collector inductively coupled plasma mass spectrometer\"]". Free text can
    keep them, but a value routed to a controlled term (schema:additionalType, a Controlled-list
    row) has to match the vocabulary exactly, so the note has to come off. `meaningful()` already
    strips the [P...] form; this is the general one.
    """
    if not isinstance(v, str):
        return v
    dt = (m or {}).get("dt", "") or ""
    if "controlled" not in dt.lower():
        return v
    return re.sub(r"\s*\[[^\]]*\]\s*$", "", v).strip() or v


def numify(raw, dtype):
    """A numeric field whose source cell carries a number PLUS prose (e.g. "1250 W RF power",
    "~60% of maximum output"): return (number, full_text) so the extracted number becomes the
    value/defaultValue and the full original text is preserved in schema:description. A pure number
    returns (number, None); anything non-numeric returns (raw, None)."""
    if dtype in ("number", "integer") and isinstance(raw, str):
        m = re.search(r"-?\d+(?:\.\d+)?", raw)
        if m:
            n = float(m.group(0)) if "." in m.group(0) else int(m.group(0))
            return n, (raw if m.group(0) != raw.strip() else None)
    return raw, None


# Terminal properties whose value upstream CDIF constrains to an ABSOLUTE IRI
# (`pattern: ^[a-zA-Z][a-zA-Z0-9+.-]*:[^\s]*$`, added at the snapshot-2026-12-16 pin). A text
# sentinel cannot satisfy that, so these take the nil-reason IRI instead -- the same
# _tapp_lib.SENTINEL_URL that fill_structural_gaps and build_tapp_examples already use, not a new
# spelling.
#
# KEYED ON THE TERMINAL PROPERTY, NOT ON THE DATA TYPE, and that distinction is the whole point.
# build_tapp_examples.sentinel_by_jtype keys on the workbook Data Type (`jtype == "uri"`), which is
# right where it is called with the leaf's own schema in hand; reused here it would be far too
# broad. `URI / DOI`, `URI / IGSN` and `URI / DOI / Text` all map to jtype "uri" and cover 499
# sidecar rows, whose terminals include `schema:identifier` (Laboratory ID) and
# `schema:target.schema:name` (Procedure Reference(s)) -- a nil IRI in a NAME slot is simply wrong.
# Exactly ONE row in the whole corpus terminates at a patterned node: Module Core's
# `Coupled Procedure DOI`, at
# `$Dataset.schema:relatedLink[schema:linkRelationship='coupledProcedure'].schema:target.schema:url`.
# schema:contentUrl is listed because upstream patterns it identically and a sidecar could
# terminate there; dcterms:relation and time:hasTRS are patterned too but are reachable by no
# schema path, so they are not guessed at here.
IRI_VALUED_TERMINALS = frozenset({"schema:url", "schema:contentUrl"})


def placeholder(m, item, sidecar, prop=None):
    """A schema-satisfying placeholder value for a direct/scalar terminal.

    `prop` is the terminal property the value is being written to, which the caller already has as
    `parsed.segments[-1].prop`. It is what decides the IRI case above; without it this function
    cannot tell a url slot from a name slot carrying the same Data Type.
    """
    name = sidecar.get(item, {}).get("name") or b.camel(item)
    dl = (m.get("dt") or "").lower()
    if "controlled" in dl:
        parts = [p.strip().strip("'\"") for p in (m.get("ex") or "").split("|")
                 if p.strip() and not p.strip().lower().startswith("e.g") and "specify" not in p.strip().lower()]
        if parts:
            return parts[0]
        # Column F is consumer-owned and can be empty on a row a TAPP inherited from a module
        # without filling in its own half — VNMIR shipped exactly that for Analytical Mode. The
        # `example <name>` fallback below is then not merely unhelpful, it is guaranteed WRONG:
        # where the generator also emits an enum for this property, no placeholder string can
        # satisfy it, and the example fails the very schema it is meant to demonstrate. Prefer
        # the enum the schema is being built from; it is the same list, from the same config.
        enum = (getattr(b, "CFG", None) or {}).get("enum_props", {}).get(name)
        if enum:
            return enum[0]
    if dl.startswith("bool"):
        return True
    # A QuantitativeValue Data Type wants an OBJECT, so it has to be caught before the scalar
    # branches below -- "Integer (QuantitativeValue)" contains "integer" and would otherwise return
    # a bare 1. That is exactly what shipped: the schema emitter learned the shape and this did
    # not, so STEM's -P0 wrote schema:width: 1 against a schema requiring an object and failed its
    # own generated schema. The two emitters read the SAME cell and must agree on what it asks for,
    # which is why the token test is imported from schema_path_emitter rather than restated here.
    if e.is_quantitative(m.get("dt")):
        return quantitative_placeholder(m.get("dt"))
    if "integer" in dl:
        return 1
    if "numeric" in dl or "number" in dl:
        return 1.0
    # An absolute-IRI slot cannot take a text sentinel: the named form is not a URI and fails the
    # pattern, and linkRole's target then satisfies NEITHER branch of its `anyOf` (schema:url or
    # schema:name), so the node fails outright. 62 -P0 examples carried exactly that.
    if prop in IRI_VALUED_TERMINALS:
        return _sent.SENTINEL_URL
    # The fifth spelling of the text sentinel, and the one no consumer was filtering: "example
    # <name>" looked like an illustrative value rather than an absent one. A synthetic -P0 has no
    # source at all, so "no value available" is the honest reading, and sharing the prefix means
    # the vocabulary filters now catch it.
    return _sent.SENTINEL_TEXT_PREFIX + name


_DOI_IN_TEXT = re.compile(r"\bdoi:\s*(10\.\d{4,9}/[^\s,;]+)", re.I)


def _link_url(node):
    """A resolvable URL recovered from a link's OWN name, or None.

    A techniquePublication relatedLink carries its citation as prose -- "Barnes et al. 2025, Nat.
    Astron.; doi:10.1038/s41550-025-02631-6" -- in schema:target.schema:name, while schema:url was
    filled with a placeholder. The DOI was therefore present and resolvable in the data and
    emitted as an absence: measured over the 657 examples, 15 of the 165 placeholder URLs had a
    parseable DOI sitting beside them, all 15 in epmaTAPP (the other 150 are coupledTechnique
    links, which genuinely have no link to recover, so the nil reason is right for those).

    Recovery rather than transcription: the DOI is read back out of the name the sidecar already
    carries, so nothing has to be re-entered and a citation whose prose changes cannot leave the
    URL behind. Trailing sentence punctuation is stripped because a DOI is often written mid-prose.
    """
    if not isinstance(node, dict):
        return None
    tgt = node.get("schema:target")
    names = [node.get("schema:name")]
    if isinstance(tgt, dict):
        names.append(tgt.get("schema:name"))
    for n in names:
        m = _DOI_IN_TEXT.search(str(n or ""))
        if m:
            return "https://doi.org/" + m.group(1).rstrip(".,;)")
    return None


def quantitative_placeholder(dtype):
    """An instance satisfying e.quantitative_leaf for the same Data Type cell.

    The unit is taken from the schema the emitter builds, not re-derived: where that pins a const
    the example must carry exactly that string, and where it leaves unitText free any string will
    do. Reading it back off the schema means a change to how the unit is pinned cannot leave the
    example behind -- which is the failure this function exists to repair.
    """
    leaf = e.quantitative_leaf(None, dtype)
    ut = leaf["properties"]["schema:unitText"]
    inner = leaf["properties"]["schema:value"].get("type")
    return {"@type": ["schema:QuantitativeValue"],
            "schema:value": 1 if inner == "integer" else 1.0,
            "schema:unitText": ut.get("const", "pixel")}


def _split_top_level(v):
    """Split a transcribed list on commas/semicolons at PARENTHESIS DEPTH ZERO, so a member's own
    parenthetical (e.g. '(7 cups monitoring Kr, Rb, Er)') is kept intact rather than shredded."""
    out, buf, depth = [], [], 0
    for ch in v:
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth = max(0, depth - 1)
        if ch in ",;" and depth == 0:
            if "".join(buf).strip():
                out.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
    if "".join(buf).strip():
        out.append("".join(buf).strip())
    return out


NOT_STATED = {"n", "n/a", "na", "none", "not stated", "-"}
# A parenthetical naming where the list came from -- '(Table 1)', '(Table 2a)', '(p.11)'. It is
# evidence FOR the list, never a member OF it, and it is not always set off by a dash.
CITATION = re.compile(r"""\(\s*(?:table|tables|fig|figs|figure|figures|p|pp|page|pages|section|
                                 appendix|supp|supplementary|eq|eqn)\b[^)]*\)""",
                      re.IGNORECASE | re.VERBOSE)


def _split_members(text):
    """Members of already-trimmed text. Used to decide WHICH side of a dash holds the list, so it
    must not strip provenance itself -- _strip_provenance would recurse."""
    out = []
    for group in _split_depth0(text, ";"):
        group = re.sub(r",?\s+and\s+(?=(?:[\d²³¹⁰-₟]|[A-Z][a-z]?(?=[,;)\s]|$)))",
                       ", ", group)
        group = GROUP_LABEL.sub("", group.strip())
        group = LIST_LABEL.sub("", group.strip())
        body, q = _qualifier_of(group)
        for part in _split_depth0(body if q else group, ","):
            if part:
                out.append({"member": _qualifier_of(part)[0] or part, "parent": None})
    return out


def _strip_provenance(v):
    """Keep the list, drop the evidence for it.

    The transcriber's convention throughout these tables is `<list> - <why we believe it>`, where
    the justification is a citation, a quotation from the paper, or both:

        '⁸⁴Sr (L2), ⁸⁵Rb (L1) - Table 2, p.3. ⁸⁵Rb and ⁸⁷Rb serve the target species Rb'
        '⁵⁴Fe, ⁵⁶Fe (Fe); ⁵³Cr, ⁶⁰Ni (interference monitors) - "Ion counter gains were ..."'

    Cutting at the first spaced em/en dash takes the list and leaves the argument. Matching only
    citation-shaped tails ('table', 'p.') was too narrow: a tail that opens with a quotation
    survived, carried 20-72 words into the last group, and the whole cell was then rejected as
    unparseable -- nine examples lost lists that were perfectly good up to the dash.

    But the dash is not the only separator used. Some cells cite in parentheses and then simply
    continue in prose, with no dash anywhere:

        '95Mo, 111Cd, ... 209Bi (Table 1). Cd is determined on 111Cd only: "113Cd was not ..."'

    Eight clean masses, then a sentence. Without cutting at the citation the tail lands inside the
    last member, and the eight are thrown away with it. So a citation parenthetical ALSO ends the
    list: everything from it onward is provenance. A trailing citation with nothing after it is
    dropped for the same reason -- otherwise '(Table 2a)' is read as a qualifier on the whole group
    and silently offered to _classify as if it might name a species or a collector.

    A cell whose list is just a not-stated marker yields nothing. 'N - the paper states "the cup
    configurations are presented in Table S1"' means the masses were NOT given; emitting 'N' as a
    monitored property would turn an explicit absence into a measurement.
    """
    # The dash must be at paren-depth 0. One cell explains itself INSIDE the parenthetical
    # ("Rb, Sr (the paper determines ... - they carry the interference corrections)"), and
    # cutting there left an unclosed "(" that _qualifier_of could no longer strip, so the
    # annotation stayed glued to the last member and the cell was thrown away.
    head, depth = v, 0
    for m in re.finditer(r"\(|\)|\s+[–—]\s+|\s+--\s+", v):
        t = m.group(0)
        if t == "(":
            depth += 1
        elif t == ")":
            depth = max(0, depth - 1)
        elif depth == 0:
            head, tail = v[:m.start()], v[m.end():]
            # The dash usually separates the list from the evidence for it. Sometimes it INTRODUCES
            # the list instead -- "The rare earth elements - La, Ce, Nd, Sm, Eu, Gd, Dy, Er, Yb and
            # Y" -- and cutting there threw ten species away and kept the words "The rare earth
            # elements". Which side is the list is not guessed: whichever side parses as members is.
            # Only when the head does NOT and the tail DOES is the tail taken, so the ordinary
            # `<list> - <citation>` reading is untouched.
            if not _looks_like_members(_split_members(head))                     and _looks_like_members(_split_members(tail)):
                head = tail
            break
    head = head.strip()
    m = CITATION.search(head)
    if m:
        head = head[:m.start()].strip().rstrip(",;.")
    if head.lower().rstrip(".") in NOT_STATED:
        return ""
    return head

COLLECTOR_LABEL = re.compile(r"^(?:L|H|IC)[0-9]{1,2}$|^(?:C|Ax|axial|centre|center)$", re.I)

MEMBER_MAX_WORDS = 2


def _is_member(text):
    """One member's worth of the guard, so a caller can drop a member instead of the whole cell."""
    return len(re.sub(r"\s*\+\s*", "+", text).split()) <= MEMBER_MAX_WORDS


def _looks_like_members(rows):
    """Did this cell parse into members, or into sentence fragments?

    A monitored property is an identifier -- a mass, an isotope, an energy-loss edge. Measured
    across the 141 members the corpus held before this check existed, 98 are one or two words; the
    rest are prose that the old flat splitter shredded out of a paragraph, e.g.

        "N - spectrometer-to-element assignments not stated"
        "p.3. ⁸⁵Rb and ⁸⁷Rb serve the target species Rb"

    Those are not monitored properties. They are what a cell looks like when nobody checked whether
    it was a list. Two words is the ceiling because the annotated forms this parser already strips
    ("⁸⁸Sr (interference monitor...)" -> "⁸⁸Sr") and the awkward case the design notes flag
    ("Fe L2,3 (707 eV)" -> "Fe L2,3") both fall under it.

    A '+' joins two species into ONE member and does not spend the word budget. '⁸⁷Rb + ⁸⁷Sr' is a
    single Faraday cup carrying two unresolved isobars -- one collector, one measured quantity, and
    the very reason ⁸⁸Sr is monitored. Counted naively it is three words, which rejected a cell
    whose five members and five collectors had all parsed perfectly.

    The whole cell is rejected, not the offending member. A half-parsed list is worse than none:
    "here are four of the eight monitored properties" reads as complete and is not, whereas an empty
    table plus the text in ada:collectorConfiguration says exactly what is known. That is the rule --
    when `defines: monitored property per target species` or `Collector Configuration` cannot be
    parsed, the text description in Collector Configuration IS the answer.
    """
    if not rows:
        return False
    return all(len(re.sub(r"\s*\+\s*", "+", r["member"]).split()) <= MEMBER_MAX_WORDS
               for r in rows)

def _qualifier_of(text):
    """(body, qualifier) for a trailing parenthetical, or (text, None)."""
    m = re.search(r"\(([^()]*)\)\s*$", text)
    return (text[:m.start()].strip(), m.group(1).strip()) if m else (text.strip(), None)


def _classify(qualifier, known):
    """A qualifier is the parent species, the collector, or neither.

    Recognised rather than parsed, which is the whole approach here: the target species are
    enumerated by their own definer row, so anything matching one IS the parent. A collector label
    is the other thing a qualifier is ever observed to be. Everything else -- 'interference
    monitor', 'monitors, no target species' -- is an annotation, and the member is an orphan. That
    test is why no syntax for "this one has no parent" is needed.
    """
    if not qualifier:
        return None, None
    if qualifier.lower() in known:
        return qualifier, None
    if COLLECTOR_LABEL.match(qualifier):
        return None, qualifier
    return None, None


# 'L2' in 'Fe L2,3' -- letters then digits, the shape of an energy-loss edge or an X-ray line
# label whose sub-level list continues after a comma. A member that is a bare mass ('90') does NOT
# match, which is what keeps a plain mass list from being glued into one member.
SUBLEVEL_HOST = re.compile(r"^[A-Za-z]+\d+$")
# A leading label the transcriber wrote before the list itself: 'Masses 90, 91, 92'.
LIST_LABEL = re.compile(r"^(?:masses|mass|isotopes|isotope|ions|ion|m/z)\s+(?=[\d²³¹⁰-₟])",
                        re.IGNORECASE)


# A leading label ending in a colon: "48 trace elements:", "Session 1:", "Run 1 (major):".
# No comma or semicolon may precede the colon, so a real member list is never truncated.
GROUP_LABEL = re.compile(r"^[^,;:]{0,40}:\s+")


# `85Rb, 87Rb -> Rb` -- the 2026-10-01 notation for "these members serve that target species".
# The older corpus writes the same thing as `85Rb, 87Rb (Rb)`, so the arrow is rewritten into the
# parenthetical and both notations share one parser. Both ASCII `->` and U+2192 occur.
ARROW_GROUP = re.compile(r"^\s*(?P<members>.+?)\s*(?:\u2192|->)\s*(?P<parent>[^;]+?)\s*$")


def _dearrow(group):
    """`A, B -> C` becomes `A, B (C)`; anything without an arrow is returned unchanged."""
    m = ARROW_GROUP.match(group)
    if not m:
        return group
    parent = m.group("parent").strip().rstrip(".")
    if not parent:
        return m.group("members").strip()
    return f"{m.group('members').strip()} ({parent})"


def _parse_grouped_members(v, known=()):
    """Members of a `defines: <x> per <y>` cell, which is TWO levels, not one.

    Semicolons separate GROUPS; commas separate members WITHIN a group:

        84Sr, 86Sr, 87Sr, 88Sr (Sr); 85Rb (Rb); 83Kr, 167Er2+, 173Yb2+ (monitors, no target species)

    -> eight members, four qualified 'Sr', one 'Rb', three qualified by an annotation that is not a
    species at all. Splitting on commas AND semicolons alike gives nine members and attaches each
    parenthetical to whichever one happened to precede it.

    A parenthetical qualifies the whole group when only the LAST member carries one, and each
    member individually when several do:

        32S (L3), 33S (C), 34S (H3)     -> three members, three different collectors

    Both forms occur in the corpus and they mean different things, so which it is has to be decided
    rather than assumed. Returns [{"member", "parent", "collector"?}, ...].
    """
    norm = {str(k).strip().lower() for k in known}
    out = []
    for gi, group in enumerate(_split_depth0(_strip_provenance(v), ";")):
        # '96 and 98' is two members. The lookahead must include U+00B2/B3/B9: the
        # superscripts 1, 2 and 3 live in Latin-1, NOT in the U+2070 superscript block,
        # and a bare element symbol counts too: 'Fe, Cr and Mg' is three species. Only a
        # capitalised symbol qualifies, so 'Major and trace elements' stays one phrase
        # and is still rejected as the prose it is.
        # so a class of ⁰-₟ alone misses every mass starting 1xx, 2xx or 3xx.
        # That silently dropped the nine-member Os/Re/W cell, whose every mass is 18x. The transcriber ends a list in prose style as often as not,
        # and treating 'and' as ordinary text left a member three words wide that failed the guard
        # and took the other seven masses down with it.
        group = re.sub(r",?\s+and\s+(?=(?:[\d²³¹⁰-₟]|[A-Z][a-z]?(?=[,;)\s]|$)))", ", ", group)
        # A group may open with a label: "48 trace elements: Li, Be, ...", "Session 1: Al,
        # ...", "Run 1 (major): 25Mg, ...". The label is a header for the list, not a member
        # of it, but it sits before the first comma and so became the first member -- and
        # being several words wide it then failed the guard and took the whole list with it.
        group = _dearrow(group)
        group = GROUP_LABEL.sub("", group.strip())
        group = LIST_LABEL.sub("", group.strip())
        body, group_qualifier = _qualifier_of(group)
        members = []
        for part in _split_depth0(body if group_qualifier else group, ","):
            if not part:
                continue
            # A comma inside a member is not a separator: 'Fe L2,3 (707 eV)' is ONE edge, the
            # sub-level list of the L edge. But this must not fire on a plain mass list -- '90, 91,
            # 92' is three masses, and gluing bare numbers onto whatever preceded them turned every
            # numeric list in the corpus into a single member. So the join is allowed only where the
            # PREVIOUS member ends in a label that can carry a sub-level ('L2'), never where it
            # ends in a bare mass.
            prev = members[-1].split()[-1] if members else ""
            if (members and SUBLEVEL_HOST.match(prev)
                    and not any(c.isalpha() for c in _qualifier_of(part)[0])):
                members[-1] = members[-1] + "," + part
            else:
                members.append(part)
        own = [_qualifier_of(m) for m in members]
        per_member = sum(1 for _, q in own if q) > 1
        for (member_body, member_qualifier), raw in zip(own, members):
            qualifier = member_qualifier if per_member else group_qualifier
            text = member_body if per_member else _qualifier_of(raw)[0]
            parent, collector = _classify(qualifier, norm)
            row = {"member": text or raw, "parent": parent, "group": gi}
            if collector:
                row["collector"] = collector
            out.append(row)
    return out

def _split_depth0(v, seps):
    """Split on any character in `seps`, at parenthesis depth zero."""
    out, buf, depth = [], [], 0
    for ch in v:
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth = max(0, depth - 1)
        if ch in seps and depth == 0:
            if "".join(buf).strip():
                out.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
    if "".join(buf).strip():
        out.append("".join(buf).strip())
    return out


def _known_target_species(values):
    """Members of the `defines: target species` cell, the vocabulary a qualifier is tested against."""
    for item, cell in (values or {}).items():
        if item.strip().lower() in ("target species", "analyte", "analytes"):
            if isinstance(cell, str):
                return [m["member"] for m in _parse_grouped_members(cell)]
    return []


_DASH_TAIL = re.compile(r"\s+[\u2014\u2013-]\s+")
# The straight and curly quote marks, as CHARACTERS. Written as the literal text \u2018 once, which
# made every character of that escape -- u, 2, 0, 1, 8, 9, c, d and the backslash -- a quote
# delimiter: 'Na2O, MgO' then opened a quoted run at the 2 and swallowed the comma, so the cell
# silently came back under-split instead of failing.
_QUOTES = "\"'\u2018\u2019\u201c\u201d"


def _split_reported(s, seps):
    """Split on seps, never inside (), [], {} or a quoted run."""
    out, buf, depth, q = [], [], 0, None
    for ch in s:
        if q:
            buf.append(ch)
            if ch == q:
                q = None
            continue
        if ch in _QUOTES:
            q = {"\u2018": "\u2019", "\u201c": "\u201d"}.get(ch, ch)
            buf.append(ch)
            continue
        if ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth = max(0, depth - 1)
        if ch in seps and depth == 0:
            out.append("".join(buf))
            buf = []
        else:
            buf.append(ch)
    out.append("".join(buf))
    return [x.strip().strip(_QUOTES).strip() for x in out if x.strip()]


def _parse_reported_properties(v):
    """A 'Reported Variables and Units' cell -> the property names it lists.

    SEPARATE from _parse_grouped_members, which serves the target-species and monitored-
    property axes, because these cells have two shapes that one does not: a PIPE-separated run
    of literal column headers taken off a data file ('Num | Size_mm | id | size (mm)'), and a
    dash-delimited TAIL carrying the units or the table reference rather than another property.

    Measured over the 143 distinct cells in the corpus (2026-11-02):
        91  semicolon-separated list      25  pipe-separated column headers
        22  comma-separated, dash tail     2  single property, commas inside parentheses
         2  single, no delimiter           1  text sentinel

    The comma rule is what that measurement decided. A comma separates properties ONLY when a
    dash tail was present: both 'comma, no tail' cells in the corpus are ONE property carrying
    a parenthetical list -- 'Phase volumes within the melt inclusion (glass, clinopyroxene,
    spinel, vapour)' and 'Absorbed x-ray dose (~180 Gy, the maximum a Bennu sample would
    receive ...)'. Splitting those yields four fragments and two, none of them a reported
    property. Depth-aware splitting protects the parenthetical case anyway; the tail test is
    the second guard.

    The tail is DISCARDED here and re-attached by the caller as ada:reportedPropertyDeclaration
    -- which is the only reason discarding it is safe: 78 of the 143 have one and they hold the
    units, in a field named "Reported Variables and Units".
    """
    s = (v or "").strip()
    if not s:
        return []
    if _sent.is_text_sentinel(s):
        return [s]
    if "|" in s:                                  # literal column headers off a data file
        m = _split_reported(s, "|")
        return m if len(m) > 1 else [s]
    head, tail = s, None
    parts = _DASH_TAIL.split(s, 1)
    if len(parts) == 2 and parts[0].strip():
        head, tail = parts[0].strip(), parts[1].strip()
    if ";" in head:
        m = _split_reported(head, ";")
        return m if len(m) > 1 else [s]
    if tail is not None and "," in head:
        m = _split_reported(head, ",")
        return m if len(m) > 1 else [head]
    return [head]


def _collector_map(values, members):
    """monitored property -> collector, read out of the Collector Configuration cell.

    The cell is a list of `L2=⁸⁴Sr (Sr)`, and the collector token is not declared anywhere: no
    column says "this part is the cup". It does not need to be. The monitored property and the
    target species are both already enumerated by their own definer rows, so an entry can be
    RECOGNISED rather than parsed -- whatever is left once the known tokens are accounted for is the
    collector. That survives a change of separator, of order, or of spacing, which a syntax-specific
    regex would not.

    Returns {} when nothing recognisable is found, which is the common case: most of these cells are
    prose. An absent mapping is the honest answer, not a guess.
    """
    cell = None
    for item, v in (values or {}).items():
        if item.strip().lower() == "collector configuration" and isinstance(v, str):
            cell = v
            break
    if not cell:
        return {}
    out = {}
    for entry in _split_depth0(_strip_provenance(cell), ";"):
        body = re.sub(r"\(([^()]*)\)\s*$", "", entry).strip()      # drop the qualifier
        # LONGEST match, over a sorted list, not the first match over a set. `members` arrives
        # as a set, and several known members are substrings of one entry -- 'V' and '51V',
        # 'Cr' and '52Cr' -- so `next()` picked whichever the set happened to yield first,
        # which varies per process under string hash randomisation. Three consecutive runs of
        # build_tapp_examples on solutionMcicpmsTAPP produced three different files, and the
        # collector hopped between rows and between the species and monitored axes.
        # Longest-match is also the right answer, not merely a stable one: where both 'Cr' and
        # '52Cr' occur in the entry, '52Cr' is the member actually named. sorted() breaks
        # length ties by name so the pick cannot depend on iteration order at all.
        hit = max(sorted(m for m in members if m and m in body), key=len, default=None)
        if not hit:
            continue
        # Take what PRECEDES the member, not the whole entry: the last entry commonly runs on
        # into prose ("H3=⁸⁸Sr (Sr). Static multi-collection, one configuration throughout"),
        # and everything after the member is that sentence, not a label.
        residue = body.split(hit)[0].strip(" =:" + chr(8212) + "-" + chr(9))
        # It has to LOOK like a cup. COLLECTOR_LABEL is the same test _classify applies to a
        # qualifier, and not applying it here accepted whatever happened to precede the member --
        # so a plain mass list, '... 51V, 52Cr ...', yielded collector '51V,' for member 52Cr.
        # That asserts a cup that does not exist, and it is the mass-onto-the-collector-axis move
        # that Proposal_Monitored_Property Section 10 withdrew: resistor values are attested per
        # MASS, not per cup. An absent mapping is the honest answer here, as the docstring says.
        if residue and len(residue) <= 12 and chr(10) not in residue                 and COLLECTOR_LABEL.match(residue):
            out[hit] = residue
    return out


def build_example(tapp, values=None, emit_reported_property=False):
    """{root -> instance dict} built from the canonical paths, reusing the schema-emitter merger.

    values=None  -> the synthetic minimal example: placeholder leaves, and the base-owned rich MD
        objects (instrument tree, target-material object, workflow steps, …) are SKIPPED because
        placeholders cannot synthesise them and they are optional in tappDefinition.
    values={item: cell}  -> a PUBLICATION example: the transcribed cell value is placed at each
        item's canonical sidecar path, the rich MD objects ARE populated (an instrument model, a
        target material, a workflow-step parameter all land at their real nested homes), and only
        items the publication reports are emitted — empty cells are omitted and required-but-absent
        scalars are back-filled with a sentinel downstream (fill_required_sentinels).

    emit_reported_property -> when a publication lists 'Reported Variables and Units', its reported
        properties are emitted at schema:variableMeasured (the 'reported property' Key-by rows);
        otherwise those rows are skipped in favour of their non-reported-property counterparts."""
    pub = values is not None
    meta = e._load_rows(tapp)
    sidecar = b.load_sidecar()
    import schemapath_io
    spec = schemapath_io.load_spec(schemapath_io.csv_path(b.XLSX))

    # Fields the composed modules contribute. The example must satisfy the COMPOSED schema, and a
    # module can require something the technique's own table never lists: Group1 requires Session
    # Identifier on the activity, which appears in no technique sidecar, so an example built from
    # the technique alone became invalid the moment composition was wired.
    import module_composition as mc
    _refs, _covered = mc.plan(b.XLSX)
    _injected = set()
    for _name, _ in _refs:
        _sc = schemapath_io.csv_path(os.path.join(mc.ts.modules_dir(), f"Module_{_name}.csv"))
        if not os.path.exists(_sc):
            continue
        for _item, _rec in schemapath_io.load_spec(_sc).items():
            # Mirrors module_composition's rule exactly: inject what the module now carries, and
            # never a schema:additionalProperty row. The technique constrains that array as a
            # closed anyOf over the parameters it enumerates, so an element it has never heard of
            # matches no branch and the example fails against its own schema.
            # Filter PER PATH, not per item. A dual-homed module row carries a composable
            # procedure path AND a parameter dataset path; keeping the item on the strength of the
            # first injected the second too, putting an element in the example that the technique's
            # closed anyOf had never enumerated.
            _paths = _rec["path"] if isinstance(_rec["path"], list) else [_rec["path"]]
            _keep = [_p for _p in _paths if _p and mc._is_composable(_p)]
            if not _keep:
                continue
            # WHERE THE MODULE COVERS THE ITEM, THE MODULE OWNS THE PLACEMENT. "A technique's own
            # row wins" was right while modules only added fields, but a covered row is dropped from
            # the technique's overlay -- so letting the technique's row win here emitted a placement
            # the schema no longer has, and suppressed the module's. SEM kept its variableMeasured
            # row for Goodness-of-Fit and so never emitted the module's dqv default, which the
            # module's Basic tier requires.
            _k = mc.ms._norm(mc.ms.rename(_item))
            _owned = any(_k in _covered[_r] for _r in ("MethodDefinition", "Dataset"))
            if _item not in spec or _owned:
                _injected.add(_item)
                spec[_item] = {**_rec, "path": _keep}
            meta.setdefault(_item, {})

    roots = {"MethodDefinition": e.Obj(), "Dataset": e.Obj()}
    pt_seen, pv_seen = set(), set()
    # base-owned rich-object properties (analyteTemplate, workflow steps, the instrument tree --
    # instruments, computational tools and reagents alike -- the plan's target-material schema:object, relatedLink) need objects the
    # placeholder can't synthesise and are all OPTIONAL in tappDefinition — so omit them from the
    # minimal valid TAPP-side example (the schema still constrains them). Dataset-side (detail)
    # sample/relatedLink are kept: the detail is validated standalone, not against the strict base.
    SKIP_MD = ("ada:targetSpeciesTemplate", "ada:reportedPropertyTemplate", "ada:monitoredPropertyTemplate",
               "ada:targetMaterialTemplate", "ada:standardTemplate",
               "schema:actionProcess", "schema:instrument", "schema:object", "schema:relatedLink")
    # Publication mode populates the rich objects from real cells. What still stays out are the
    # keyed-table COLUMN DEFINITIONS (analyteColumns/channelColumns/reportedPropertyColumns) — those
    # are structural, emitted schema-side, never carrying per-publication values — while the default
    # ROWS (defaultAnalytes / defaultChannels) and the collector-configuration data ARE populated.
    COLUMN_DEFS = ("ada:targetSpeciesColumns", "ada:monitoredPropertyColumns", "ada:reportedPropertyColumns",
                   "ada:targetMaterialColumns", "ada:standardColumns", "ada:collectorConfiguration",
                   # reported properties are a conditional template: emitted only when the procedure
                   # enumerates "Reported Variables and Units" (build_tapp_examples gates them),
                   # never by the generic interpreter — otherwise every reported field would appear
                   # both here and on its workflow step.
                   "schema:variableMeasured")
    DEFAULT_ROWS = ("ada:defaultTargetSpecies", "ada:defaultMonitoredProperties",
                    "ada:defaultTargetMaterials", "ada:defaultStandards",
                    "ada:defaultReportedProperties")
    # A module-owned field has no path in the technique sidecar (Source = module), and
    # load_spec drops a path-less row, so the item never reaches the loop below -- whatever the
    # publication reported for it went unemitted, and 20 LA examples lost
    # ada:elementalFractionationCorrection that way while the composed schema still carried it.
    # The module owns the placement in the EXAMPLE as well as the schema, so use the module's.
    # Composable placements only; module_paths filters to those, parameters going via param_refs.
    if pub:
        for _item in list(values):
            if _item in spec:
                continue
            for _mod, _mpath in mc.module_paths(b.XLSX, _item):
                _parsed = spp.parse(e.normalize_path(_mpath))
                e.insert(roots[_parsed.root], _parsed,
                         strip_annotation(values[_item], meta.get(_item, {})))
                break

    for item, rec in spec.items():
        m = meta.get(item, {})
        if pub and item not in values:
            continue                     # publication example: emit only what the source reports
        paths = rec["path"] if isinstance(rec["path"], list) else [rec["path"]]
        for path in paths:   # usually 1; 2 for a dual-homed editable param (TAPP default + detail value)
            path = e.normalize_path(path)
            parsed = spp.parse(path)
            if (item not in _injected
                    and mc.ms._norm(mc.ms.rename(item)) in _covered[parsed.root]
                    and not mc._is_composable(path)):
                # The module carries this field, so the technique's own schema:additionalProperty
                # branch for it is gone -- emitting ada:parameter/<TAPP>/<name> matched no branch.
                # Only the PARAMETER path goes, though: the module's $def still REQUIRES the
                # composable placement (ada:ablationSpotDurationDefault and friends), so dropping
                # the item outright stripped required properties out of the example instead.
                continue
            if any(c in path for c in COLUMN_DEFS):
                continue                 # structural column defs, schema-side only — never a value
            if pub:
                if "schema:variableMeasured" in path and not emit_reported_property:
                    continue             # reported-property row unused when no variables are listed
            elif parsed.root == "MethodDefinition" and any(t in path for t in SKIP_MD):
                # synthetic mode omits the rich base-owned objects (placeholders cannot build them)
                continue
            if pub and parsed.segments[-1].prop in DEFAULT_ROWS:
                # a default-row array. The monitored-property rows are parsed two-level and come out
                # as ROW OBJECTS carrying their parent species and, where the Collector
                # Configuration cell supplies it, the collector each is measured on. Target-species
                # rows keep the flat split they have always had.
                v = strip_annotation(values[item], m)
                if not isinstance(v, str):
                    items = v
                elif parsed.segments[-1].prop == "ada:defaultReportedProperties":
                    # The property NAMES become the rows, and the cell itself goes beside them in
                    # ada:reportedPropertyDeclaration whenever the parse did not keep all of it --
                    # which is what makes dropping the post-dash tail safe, since 78 of the 143
                    # distinct cells carry one and they hold the units.
                    #
                    # The declaration is written HERE rather than by the _DECL block further down:
                    # that block sits inside the target-species `else`, so a branch that returns
                    # before it never reaches it. Written the first time, this emitted rows in 196
                    # examples and the declaration in ZERO -- the units silently gone, which is the
                    # one outcome the sibling exists to prevent.
                    items = _parse_reported_properties(v)
                    if not items:
                        continue
                    _parts = _DASH_TAIL.split(v, 1)
                    if len(_parts) == 2 and _parts[0].strip():
                        # A tail was split off, so the rows no longer carry the units, the scale,
                        # the table or the file format that followed the dash. Record the cell they
                        # were recognised FROM. Keyed on the tail rather than on reconstructing the
                        # string, because the delimiters never survive a split and a reconstruction
                        # test would fire on every cell.
                        _decl = re.sub(r"ada:defaultReportedProperties$",
                                       "ada:reportedPropertyDeclaration", path)
                        if _decl != path:
                            e.insert(roots[parsed.root], spp.parse(_decl), v.strip())
                elif parsed.segments[-1].prop == "ada:defaultMonitoredProperties":
                    known = _known_target_species(values)
                    rows = _parse_grouped_members(v, known)
                    if not _looks_like_members(rows):
                        # Did not parse. Emit NO members rather than fragments; the cell's text is
                        # already carried verbatim by ada:collectorConfiguration, which is the
                        # answer in this case.
                        continue
                    collectors = _collector_map(values, {r["member"] for r in rows})
                    items = []
                    for r in rows:
                        row = {"monitoredProperty": r["member"]}
                        if r["parent"]:
                            row["targetSpecies"] = r["parent"]
                        if r["member"] in collectors:
                            row["collector"] = collectors[r["member"]]
                        items.append(row)
                else:
                    # Target-species rows are flat -- no parent, no collector -- but they are
                    # written in the same style as the monitored ones, so they need the same
                    # treatment: 'Mg, Al, ... Cr (ten elements, collected in two passes)' is TEN
                    # species, not nine and a sentence. A plain split kept the annotation glued to
                    # the last member and emitted 'Cr (ten elements, collected in two passes)' as a
                    # species. Parse, then flatten to the bare names.
                    rows = _parse_grouped_members(v)
                    # Keep per GROUP, not per member. The leading text of a group is where its
                    # category sits, so when the FIRST member fails the test what follows are
                    # fragments of a phrase, not siblings of it -- and keeping them states
                    # something false rather than something partial. Measured 2026-09-29:
                    # "Pb isotopes (204Pb, 206Pb, 207Pb, 208Pb) with mass fractionation monitors
                    # 202Hg, 203Tl, 205Tl" kept ONLY 203Tl and 205Tl, so a Pb procedure declared
                    # thallium as its target species and no Pb at all. A group whose first member
                    # survives is the ordinary trailing-annotation case and keeps the rest.
                    kept = []
                    for gi in sorted({r["group"] for r in rows}):
                        grp = [r for r in rows if r["group"] == gi]
                        if not grp or not _is_member(grp[0]["member"]):
                            continue
                        kept += [r["member"] for r in grp if _is_member(r["member"])]
                    # Unlike the monitored side, rejecting the whole cell here LOSES the data:
                    # ada:targetSpeciesTemplate has no free-text field to fall back on the way
                    # ada:collectorConfiguration catches an unparseable collector string. So keep
                    # the species that were recognised and record the declaration verbatim
                    # alongside them whenever anything was dropped -- a partial list then cannot be
                    # mistaken for a complete one, because the statement it came from sits next to
                    # it. 'Mn (55Mn), ... Pb (207Pb) in seawater' yields eight species plus the
                    # sentence; 'Major and trace elements' yields no species and only the sentence.
                    if (len(kept) != len(rows) or not kept) and isinstance(v, str) and v.strip():
                        # Place it the same way as everything else -- through e.insert on its own
                        # path. The tree here is an e.Obj, not a dict, so walking it by hand to set
                        # a sibling raised AttributeError on five techniques.
                        # normalize_path has already dropped the trailing '[]', so match the
                        # bare segment at the END of the path -- replacing 'ada:defaultTargetSpecies[]'
                        # matched nothing and skipped the declaration without complaining.
                        # Keyed by axis rather than hardcoded to the species one: the target-
                        # material axis has the same exposure and the same remedy, and
                        # ada:targetMaterialDeclaration sits on its template for this.
                        _DECL = {"ada:defaultTargetSpecies": "ada:targetSpeciesDeclaration",
                                 "ada:defaultTargetMaterials": "ada:targetMaterialDeclaration",
                                 "ada:defaultReportedProperties":
                                     "ada:reportedPropertyDeclaration"}
                        decl = path
                        for _axis, _field in _DECL.items():
                            if path.endswith(_axis):
                                decl = re.sub(_axis + r"$", _field, path)
                                break
                        if decl != path:
                            e.insert(roots[parsed.root], spp.parse(decl), v.strip())
                    if not kept:
                        continue
                    items = kept
                e.insert(roots[parsed.root], parsed, items)
                continue
            if e._is_addl_param(parsed):
                # Where a module supplies this parameter, the SCHEMA now references the module's
                # Param_ $def instead of a technique-scoped one (see schema_path_emitter). The
                # example has to follow: minting the technique form here would emit
                # ada:parameter/<TAPP>/<name> against a schema that pins
                # ada:parameter/module/<Module>/<name>, and match no branch.
                _mdef = _module_param_def(item, parsed.root)
                if _mdef is not None and any(x.prop == "schema:variableMeasured"
                                             for x in parsed.segments):
                    _mdef = None      # same carve-out as the schema side
                if _mdef is not None:
                    elem = instance_from_def(_mdef)
                else:
                    bd = {"item": item, "name": (sidecar.get(item, {}).get("name") or b.camel(item)),
                          "jtype": b.jtype(m.get("dt", "")), "unit": b.unit(m.get("dt", "")),
                          "desc": m.get("desc", ""), "A": m.get("A", "")}
                    if parsed.segments[-1].prop == "schema:defaultValue":
                        _, body = b.param_template_def(bd, pt_seen); pt_seen.add(next(iter(body)))
                    else:
                        _, body = b.param_value_def(bd, pv_seen); pv_seen.add(next(iter(body)))
                    elem = instance_from_def(next(iter(body.values())))
                if pub and isinstance(elem, dict):
                    num, desc = numify(values[item], b.jtype(m.get("dt", "")))
                    elem[parsed.segments[-1].prop] = num          # real default/value, not placeholder
                    if desc:
                        elem["schema:description"] = desc          # number extracted; keep the prose
                trunc = spp.ParsedPath(parsed.root, parsed.segments[:-1])
                e.insert(roots[parsed.root], trunc, element=e.Leaf(elem))
                continue
            if not pub:
                e.insert(roots[parsed.root], parsed,
                         e.string_only_value(parsed.segments[-1].prop,
                                             placeholder(m, item, sidecar,
                                                         prop=parsed.segments[-1].prop)))
                continue
            val = strip_annotation(values[item], m)
            # The same ruling placeholder() records above, now for a TRANSCRIBED value. A
            # QuantitativeValue Data Type wants an OBJECT, and this branch was inserting the bare
            # cell: STEM's Image Width / Image Height are "Integer (QuantitativeValue)" and their
            # publication examples wrote schema:width: "2048" against a schema requiring
            # {@type: [schema:QuantitativeValue], schema:value, schema:unitText}, failing their own
            # generated schema. That is the THIRD reader of this one cell to disagree with the
            # other two -- schema emitter, placeholder, values path -- so it uses the same
            # e.is_quantitative token test and the same unit-read-off-the-schema shape rather than
            # restating either.
            #
            # Only when a number was actually extracted: schema:value is typed integer/number, so
            # wrapping non-numeric prose would trade a clear shape failure for a subtler type one.
            if e.is_quantitative(m.get("dt")):
                num, _desc = numify(val, b.jtype(m.get("dt", "")))
                if isinstance(num, (int, float)) and not isinstance(num, bool):
                    qv = quantitative_placeholder(m.get("dt"))
                    qv["schema:value"] = num
                    val = qv
            # dqv:value admits no number upstream; a numeric Data Type there still yields one
            # from numify/placeholder, so it is rendered as text at the point of insertion. One
            # rule, read from schema_path_emitter by both branches.
            e.insert(roots[parsed.root], parsed,
                     e.string_only_value(parsed.segments[-1].prop, val))
    out = {r: e.to_instance(o) for r, o in roots.items()}
    for v in out.values():
        normalize_instrument_tree(v)
    return out


def _selfcontained(overlay, registries):
    """The path-driven overlay as a standalone schema: registry $defs inlined, $refs localised to
    #/$defs/. (Validates the generated constraints; the base tappDefinition allOf is checked at the
    live-switch resolve step.)"""
    defs = {}
    for reg in registries.values():
        defs.update(reg)

    def rewrite(n):
        if isinstance(n, dict):
            if "#/$defs/" in n.get("$ref", ""):
                return {"$ref": "#/$defs/" + n["$ref"].split("#/$defs/")[1]}
            return {k: rewrite(v) for k, v in n.items()}
        if isinstance(n, list):
            return [rewrite(v) for v in n]
        return n

    return {"$schema": "https://json-schema.org/draft/2020-12/schema",
            "allOf": [rewrite({"type": "object", "properties": overlay.get("properties", {})})],
            "$defs": defs}


def _self_test(tapp="laicpmsTAPP", out_dir=None):
    import jsonschema
    examples = build_example(tapp)
    inst = {"@context": _CTX, "@id": f"ex:{tapp}-example", "@type": _TAPP_TYPE,
            "schema:name": f"Example {tapp}", **examples["MethodDefinition"]}
    overlays, registries, _ = e.build(tapp)
    schema = _selfcontained(overlays["MethodDefinition"], registries)
    print(f"=== {tapp}: path-driven example validated against path-driven schema ===")
    errs = sorted(jsonschema.Draft202012Validator(schema).iter_errors(inst),
                  key=lambda x: list(x.path))
    print(f"MethodDefinition instance: {len(inst)} top keys; schema $defs: {len(schema['$defs'])}")
    if errs:
        print(f"VALIDATION: {len(errs)} error(s)")
        for er in errs[:8]:
            print(f"  /{'/'.join(map(str, er.path))}: {er.message[:120]}")
        rc = 1
    else:
        print("VALIDATION: OK — example satisfies the path-driven schema")
        rc = 0
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, f"{tapp}.example.json"), "w", encoding="utf-8") as f:
            json.dump(inst, f, indent=2, ensure_ascii=False)
        print(f"wrote example to {out_dir}")
    return rc


# ---------- @type discriminators ----------
def _type_const(subschema):
    """The @type value a subschema demands, or None.

    Five shapes are in use across the base schemas: `const: [...]`; an array with
    `contains: {const: X}` (the CDIF person profile, and instrument additionalType); an array with
    `contains: {enum: [...]}` where the schema permits a choice of kinds (the reagent branch — take
    the first as the placeholder); a `default` (the organization profile); and an `enum` of
    permitted tokens.
    """
    t = (subschema.get("properties") or {}).get("@type")
    if not isinstance(t, dict):
        return None
    if isinstance(t.get("const"), list):
        return list(t["const"])
    c = t.get("contains")
    if isinstance(c, dict) and isinstance(c.get("const"), str):
        return [c["const"]]
    if isinstance(c, dict) and isinstance(c.get("enum"), list) and c["enum"]:
        return [c["enum"][0]]
    # several required types, each asserted by its own `contains` under an allOf -- the CDIF
    # instrument shape (schema:Product AND schema:Thing). All of them must be present.
    if isinstance(t.get("allOf"), list):
        consts = [b["contains"]["const"] for b in t["allOf"]
                  if isinstance(b, dict) and isinstance(b.get("contains"), dict)
                  and isinstance(b["contains"].get("const"), str)]
        if consts:
            return consts
    if isinstance(t.get("default"), str):
        return [t["default"]]
    if isinstance(t.get("default"), list):
        return list(t["default"])
    items = t.get("items")
    if isinstance(items, dict):
        for cand in ([items] + list(items.get("anyOf") or [])):
            if isinstance(cand, dict) and isinstance(cand.get("enum"), list) and cand["enum"]:
                return [cand["enum"][0]]
    return None


def _declaring_branch(err, cand):
    """The subschema that both demanded @type and declares what it should be.

    A `required` error's own .schema is just {"required": [...]} — the keyword, not the branch. The
    branch is an ancestor. For an anyOf/oneOf/allOf the context error's schema_path is relative to
    that KEYWORD'S LIST, so the walk starts there, not at err.schema itself.
    """
    node = err.schema
    # Only a BRANCH keyword's value is a list of subschemas. `required` also holds a list -- of
    # property names -- so unwrapping it walked into the names and lost the branch, which meant a
    # required-@type error reported directly (not via an anyOf) could never be filled.
    if (err.validator in ("anyOf", "oneOf", "allOf")
            and isinstance(node, dict) and isinstance(node.get(err.validator), list)):
        node = node[err.validator]
    best = node if isinstance(node, dict) and "@type" in (node.get("properties") or {}) else None
    for step in list(cand.schema_path):
        if isinstance(node, dict) and "@type" in (node.get("properties") or {}):
            best = node
        try:
            node = node[step]
        except (KeyError, IndexError, TypeError):
            return best
    if isinstance(node, dict) and "@type" in (node.get("properties") or {}):
        best = node
    return best


def _at(inst, path):
    for step in path:
        try:
            inst = inst[step]
        except (KeyError, IndexError, TypeError):
            return None
    return inst


def _context_walk(err, rel=None):
    """(error, path-relative-to-err) for err and every error nested in its context, recursively.

    cand.path is relative to its PARENT, so the offset accumulates down the chain. Yielding err
    itself with an empty offset preserves the original behaviour: when cand IS err its path is
    already absolute and must not be appended twice.
    """
    rel = rel or []
    yield err, rel
    for c in (err.context or []):
        for got, sub in _context_walk(c, rel + list(c.path)):
            if got is not c:
                yield got, sub
        yield c, rel + list(c.path)


def fill_required_types(inst, resolved_schema, max_passes=6):
    """Supply @type where the schema requires one and the path-driven builder could not know it.

    A schema path names metadata fields, never @type — @type is structural. So any node whose base
    schema discriminates on it comes out incomplete: schema:creator emitted {schema:name} against a
    CDIF person/organization anyOf that requires @type, and a workflow step has the same shape. Rather than hard-code a table of node -> type, this is driven by the validator: each
    "'@type' is a required property" error names both the offending node and the branch that wanted
    it, so the fix is read off the schema itself and keeps working as the base schemas change.

    Mutates `inst` in place; returns how many nodes were filled. Iterates because filling one node
    can expose the next.
    """
    import jsonschema
    validator = jsonschema.Draft202012Validator(resolved_schema)
    filled = 0
    for _ in range(max_passes):
        added = 0
        for err in validator.iter_errors(inst):
            # an anyOf reports the real reason in .context, one entry per rejected branch — and a
            # branch that is itself an anyOf nests another level. Walking only the first level
            # missed schema:manufacturer and schema:model on the instrument, whose @type error sits
            # two deep, so those nodes stayed untyped however many passes ran.
            for cand, rel in _context_walk(err):
                if cand.validator != "required" or "'@type'" not in cand.message:
                    continue
                node = _at(inst, list(err.absolute_path) + rel)
                if not isinstance(node, dict) or "@type" in node:
                    continue
                branch = _declaring_branch(err, cand)
                t = _type_const(branch) if branch else None
                if t:
                    node["@type"] = t
                    added += 1
                    break
        filled += added
        if not added:
            break
    return filled


def _extendable_type(inst, err, rel):
    """False when the node is an @type array the schema PINS by const.

    The plain-token append exists for stub nodes whose @type the schema builds up from several
    `contains` clauses (an instrument part that must carry schema:Thing as well as schema:Product).
    But a node instantiated from a registry $def has its @type fixed by a `const`, and extending
    that array makes it match NO branch: a channel column pinned to ["schema:PropertyValue"] grew a
    "schema:PropertyValueSpecification" borrowed from a SIBLING column's contains clause, and then
    validated against neither. Such nodes are recognisable by carrying their own @id, which is what
    the const-pinned branches key on.
    """
    path = list(err.absolute_path) + list(rel)
    if not path or path[-1] != "@type":
        return True
    # Only an ARRAY ELEMENT is const-pinned this way: a registry-def instance sitting in a
    # channelColumns / additionalProperty / variableMeasured array. The document ROOT also carries an
    # @id, and its @type legitimately IS built up from several contains clauses (prov:Plan,
    # schema:Action, ...) - guarding it stripped those and left the root typed by vocabulary terms
    # alone. So require the owner to be an array member before treating its @type as pinned.
    if len(path) < 2 or not isinstance(path[-2], int):
        return True
    owner = _at(inst, path[:-1])
    return not (isinstance(owner, dict) and isinstance(owner.get("@id"), str))

ISAMPLES_MATERIAL_SAMPLE = ("https://w3id.org/isample/vocabulary/"
                           "materialsampleobjecttype/materialsample")


def type_material_samples(doc):
    """Type an analysed sample `schema:Thing` when the builder supplied none.

    The iSamples object-type IRI says what KIND of material the sample is, and since
    2026-11-23 it lives in schema:additionalType, where a classification belongs. @type was
    carrying it before that only because it was the sidecar's selector key, and a selector
    key is what the builder emits -- so moving the selector left the node untyped rather
    than wrongly typed.

    Keyed on the term, not on the parent property name: resource_kind() reads a node the
    same way, and a sample reached by some other path is still a sample. An authored @type
    is left exactly as it is, and a node carrying no iSamples term -- a target-material
    DefinedTerm on the plan side -- is not touched.
    """
    def has_term(node):
        at = node.get("schema:additionalType")
        for x in (at if isinstance(at, list) else [at]):
            if x == ISAMPLES_MATERIAL_SAMPLE:
                return True
            if isinstance(x, dict) and x.get("@id") == ISAMPLES_MATERIAL_SAMPLE:
                return True
        return False

    def walk(node):
        if isinstance(node, dict):
            if has_term(node) and not node.get("@type"):
                node["@type"] = ["schema:Thing"]
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)

    walk(doc)
    return doc


def fill_structural_gaps(inst, resolved_schema, max_passes=6):
    """Supply the other things a schema path cannot carry, read off the schema the same way.

    Two cases, both structural rather than metadata, and both introduced by composing the base
    instrument shape into a technique detail:

      * a required `schema:name` the paths never set (an instrument is identified in the sidecar by
        schema:additionalType, so nothing names it) -> a placeholder, flagged as such;
      * an unsatisfied `contains` whose subschema pins an @id to a const -- the Wikidata
        "measuring instrument" term every instrument carries -> append that exact IRI reference.

    Mutates `inst`; returns how many gaps were filled.
    """
    import jsonschema
    validator = jsonschema.Draft202012Validator(resolved_schema)
    filled = 0
    for _ in range(max_passes):
        added = 0
        for err in validator.iter_errors(inst):
            for cand in ([err] + list(err.context or [])):
                rel = list(cand.path) if cand is not err else []
                node = _at(inst, list(err.absolute_path) + rel)
                if cand.validator == "required" and "'schema:name'" in cand.message:
                    if isinstance(node, dict) and "schema:name" not in node:
                        # Named for the PROPERTY, not for the node type. This read "example
                        # instrumentName", which was wrong twice: the branch fires on any node
                        # missing a required schema:name, not only an instrument, and it read as
                        # an illustrative value rather than an absent one. 502 nodes carried it.
                        node["schema:name"] = _sent.SENTINEL_TEXT_PREFIX + "schema:name"
                        added += 1
                        break
                # a labeledLink / identifier requires a resolvable URL the sidecar never carries (a
                # coupled-technique relatedLink has a name/target but no link) -> recover a DOI from
                # the link's own name if it carries one, else the nil-reason IRI.
                if cand.validator == "required" and "'schema:url'" in cand.message:
                    if isinstance(node, dict) and "schema:url" not in node:
                        node["schema:url"] = _link_url(node) or _sent.SENTINEL_URL
                        added += 1
                        break
                # a 1..* / 0..* property is always a JSON array in these schemas, but a schema path
                # carries one value, so the builder writes the bare value. Wrap it.
                if (cand.validator == "type" and cand.validator_value == "array"
                        and node is not None and not isinstance(node, list)):
                    path = list(err.absolute_path) + rel
                    parent = _at(inst, path[:-1]) if path else None
                    if isinstance(parent, (dict, list)):
                        parent[path[-1]] = [node]
                        added += 1
                        break
                if cand.validator == "contains" and isinstance(node, list):
                    sub = (cand.schema or {}).get("contains") or {}
                    const = ((sub.get("properties") or {}).get("@id") or {}).get("const")
                    if const and not any(isinstance(x, dict) and x.get("@id") == const for x in node):
                        node.append({"@id": const})
                        added += 1
                        break
                    # a plain token the array must contain -- an instrument part carrying
                    # schema:Thing but not schema:Product. Extend rather than replace: the node
                    # already holds types that other branches require.
                    plain = sub.get("const")
                    if isinstance(plain, str) and plain not in node and _extendable_type(inst, err, rel):
                        node.append(plain)
                        added += 1
                        break
                    # a COMPONENT the array must contain, pinned by an additionalType token: a hasPart
                    # the sidecar routes a property onto (e.g. an ICP-MS Collector carrying
                    # ada:collectorConfiguration). The contains targets
                    # schema:additionalType.contains rather than an @id, so neither branch above fires
                    # -- append a minimal component carrying that type; later passes fill its required
                    # schema:name / @id the same way they do for any other node.
                    at = (((sub.get("properties") or {}).get("schema:additionalType") or {})
                          .get("contains") or {}).get("const")
                    if isinstance(at, str) and not any(
                            isinstance(x, dict) and at in (x.get("schema:additionalType") or []) for x in node):
                        stub = {"schema:additionalType": [at]}
                        # borrow @type from a sibling INSTRUMENT so the stub is a valid instrument
                        # (or part) in this same pass (fill_required_types may already have run).
                        # Instruments only: a stub selected by an additionalType token is an
                        # instrument, and since 2026-11-11 its siblings in schema:instrument may be
                        # tools and reagents, whose @type and kind term borrowed here made the
                        # stub a "SoftwareApplication" named SEM.
                        sib = next((x for x in node if isinstance(x, dict) and "@type" in x
                                    and resource_kind(x) == "instrument"), None)
                        stub["@type"] = (list(sib["@type"]) if sib and isinstance(sib["@type"], list)
                                         else sib["@type"] if sib
                                         else list(KIND_DEFAULT_TYPE["instrument"]))
                        # …and the Wikidata measuring-instrument term. The instrument-component
                        # branch requires additionalType to contain it, and on an instrument it is
                        # also the CDIF kind term; a stub with only its own token matched no branch,
                        # so the component the sidecar asked for was added and then failed.
                        set_kind_term(stub, "instrument")
                        # the component branch requires schema:name; the comment above assumed a
                        # later pass would supply it, but nothing does for a nested hasPart. Name it
                        # after the token that made it necessary.
                        stub["schema:name"] = at
                        # inline components require @id (a monitored species must be able to name
                        # the part that reports it); derive it from the token that made the stub.
                        stub["@id"] = "ex:instrument/part/" + re.sub(r"[^A-Za-z0-9]+", "-", str(at)).strip("-")
                        node.append(stub)
                        added += 1
                        break
        filled += added
        if not added:
            break
    return filled


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    od = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--out=")), None)
    sys.exit(_self_test(args[0] if args else "laicpmsTAPP", out_dir=od))
