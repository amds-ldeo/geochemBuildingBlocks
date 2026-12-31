# Handover to metadataBuildingBlocks: a `cdifVariableRelationship` building block

> **SUPERSEDED 2026-12-31.** The draft was taken into metadataBuildingBlocks and is under review
> as [Cross-Domain-Interoperability-Framework/metadataBuildingBlocks#226](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks/pull/226)
> (branch `feat/variable-relationship`, `920cb57306` when this was written; open, not merged).
> **Read the block there, not here.** It differs from this copy: each of `cdif:hasSourceVariable`
> and `cdif:hasTargetVariable` is ONE object and no longer an array, so a relation among several
> variables is several relationships, and its SHACL checks that each end is a variable. The copy
> below is kept as the record of what was handed over and is not maintained.

**From** the geochemBuildingBlocks variable-registry work, 2026-12-31. **For** whoever holds the
metadataBuildingBlocks (mBB) session. Nothing here is committed in mBB; this repo only reads it.

## What is asked for

A new block, `_sources/cdifDataType/cdifVariableRelationship/`, for DDI-CDI's
`VariableRelationship`. A complete draft is in
[`docs/handover/cdifVariableRelationship/`](handover/cdifVariableRelationship/): copy the folder
in, run the two regenerators, review the open points below.

## Why

The geochem variable registry has variables that are ABOUT another variable's values and nothing
in CDIF can say so at registry level:

| kind | represented variables | instances in ADA records |
|---|---|---|
| correction factor (EPMA atomic number, absorption, fluorescence) | 78 | 3,546 |
| error or uncertainty of another result | 212 | 1,854 |
| detection limit | 39 | 1,215 |

The second and third rows are an approximate split by family name. Today the registry draft has
no link from `Absorption correction [C]` to the carbon k-ratio it is applied to.
`cdif:qualifies` covers this for ONE dataset's columns (an attribute variable or component), not
for a registry entry that holds wherever the variables are used. DDI-CDI's own home for the
registry-level link is `VariableRelationship`.

## The DDI-CDI class

Read from `cdif-umlmodel/cdif_workbook_toolkit/sources/ddi-cdi-1.1b.xmi`, not from the web pages:

- Definition: "Relationship between any variables in the variable cascade (conceptual,
  represented, instance), based on an ordered relation."
- `identifier` (Identifier, 0..1)
- `semantics` (ControlledVocabularyEntry, 0..1): "Specifies the semantics of the object in
  reference to a vocabulary, ontology, etc."
- `hasSource` → ConceptualVariable, 0..\*
- `hasTarget` → ConceptualVariable, 0..\*, with the note "this can be realized as a collection to
  support tuples."
- Refines `MemberRelationship`; owned by `VariableCollectionStructure` (`has`).

## What the draft does

| DDI-CDI | draft | |
|---|---|---|
| class | `@type` contains `cdi:VariableRelationship` | required |
| `identifier` | `schema:identifier` (string or the identifier block) | optional |
| `semantics` | `cdif:semantics`, one `cdifConceptOrTermOrString` | **required** |
| `hasSource` | `cdif:hasSourceVariable`, array, `minItems: 1` | **required** |
| `hasTarget` | `cdif:hasTargetVariable`, array, `minItems: 1` | **required** |

Each end is an inline `cdifRepresentedVariable`, an inline `cdifInstanceVariable`, or a sealed
`objectReference`. Direction is "source — semantics → target": the correction factor is the
source, the corrected variable the target.

Files: `bblock.json`, `schema.yaml`, `context.jsonld`, `description.md`, `examples.yaml`, a
minimal and a complete example, `rules.shacl`, and three `tests/*-fail.json`. The two generated
files (`resolvedSchema.json`, `cdifVariableRelationshipSchema.json`) are deliberately NOT
included: generate them in mBB.

## How it was tested

Against a clean export of mBB `origin/main` at `d4ea52b9fa` (confirmed equal to GitHub's `main`
on 2026-12-31), with the draft dropped in, using mBB's own tools:

| check | result |
|---|---|
| `resolve_schema.py --all`, `regenerate_schema_json.py` | exit 0; 86 schemas, 1 updated, 85 already current |
| `validate_examples.py -f cdifVariableRelationship` | 2 passed, 0 failed; SHACL 0 violations, 0 warnings, 3 info |
| `test_fail_cases.py --strict` | 257 of 257 fail for the reason they name (254 before, plus these 3) |
| `cross_check_fail_cases.py` | SHACL agrees on all 3 (two Violations, one Warning) |
| `audit_building_blocks.py` | the block passes; the 4 blocks that fail are others and fail without it |
| `audit_shacl_coverage.py` | `cdifVariableRelationship: OK` |
| `check_context_pins.py` | 0 findings |
| JSON-LD expansion of both examples | source and target triple counts equal the JSON key counts |

NOT run: the OGC postprocess (only CI runs it); `audit_ddi_xmi_consistency.py`, which parsed 0
classes from the XMI named above, so its "0 findings" on this block means nothing; and
`audit_cdif_vocabulary.py -o`, whose inventory will gain three terms.

## Open points for mBB to decide

1. **Property names.** `hasSource` recurs on 14 DDI-CDI classes (the relationship classes and the maps), so the
   draft names the target class, as mBB does for `isDefinedBy` and `has`. `cdif:hasSource` and
   `cdif:hasTarget` are the alternative if only this one relationship class is ever wanted.
2. **`cdif:semantics`, plural.** DDI-CDI spells it `semantics` on the 21 relationship and
   structure classes and `semantic` on `DataStructureComponent`, which mBB already carries as
   `cdif:semantic`. The draft follows the model. The two names are one letter apart.
3. **Stricter than DDI-CDI.** All three are optional in the model and required here. If a bare
   `cdi:VariableRelationship` from a DDI-CDI-native graph must pass, relax the JSON Schema AND
   the SHACL Violations together: the shapes use `sh:targetClass cdi:VariableRelationship`, so
   they claim every node of that class in a consumer's graph.
4. **No vocabulary for the relation type.** Nothing standard supplies "corrects" or "is the
   uncertainty of". The examples use a bare string and an inline `skos:Concept` under
   `https://example.org/`. A small CDIF codelist of relation types would make the block usable
   across domains; without one each community mints its own.
5. **Several sources or targets.** The draft reads this as every source related to every target.
   DDI-CDI says only that the target "can be realized as a collection to support tuples", which
   could also mean an ordered tuple. Worth settling before anyone relies on it.
6. **Where it attaches.** DDI-CDI hangs it on a `VariableCollectionStructure`; mBB has no such
   block, so the draft is a root node only. No profile is wired to accept it, and none needs to
   be for a registry that publishes it in a graph beside its variables.
7. **`rules.shacl` has two node shapes, value form first, on purpose.**
   `audit_shacl_coverage.py` reads one severity per node shape and keeps the last one it meets for
   a path, so a Warning in the same shape as the Violations made it report all three required
   properties as "Warning in SHACL". That is a property of the audit's parser, not of SHACL.
8. **`bblock.json` `sources` says DDI-CDI 1.0**, copied from the neighbouring blocks, while the
   namespace is 1.1. The XMI named `1.1b` still carries `DDI-CDI/1.0/XMI` identifiers.

## What geochemBuildingBlocks will do with it

Once the block exists, the measured-variable Turtle can replace its unstated link with
`cdi:VariableRelationship` nodes: one per correction family and element, source the correction
variable, target the k-ratio variable. Which k-ratio (raw or unknown) is an open question on the
geochem side, not for mBB.
