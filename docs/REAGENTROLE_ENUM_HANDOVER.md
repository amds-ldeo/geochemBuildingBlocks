# `ada:reagentRole` enum narrowing -- handover to `amds-ldeo/metadata`

**Status: BLOCKED on the corpus, deliberately.** gBB has NOT narrowed the enum. This file records
what must move first, and who owns each part. Written 2026-12-18 from piece 3 of the standards-table
migration ([amds-ldeo/tapp#22](https://github.com/amds-ldeo/tapp/issues/22)).

## The decision

Two of the seven `ada:reagentRole` terms are to be retired -- **`interferenceStandard`** and
**`referenceMaterial`**. The other five stay.

`primaryStandard` and `secondaryStandard` were originally slated for removal too, and are
**deliberately KEPT** (Stephen, 2026-12-17). A step-level declaration carries only a name and a role:

```json
{"@type": ["schema:ChemicalSubstance"], "schema:name": "Albite",
 "ada:reagentRole": "primaryStandard"}
```

No target material, no target species. So the role cannot move into
`ada:calibrationAssignmentTemplate`, whose `(target material x target species)` key requires BOTH
halves -- pinned by the `calibration-assignment-row-needs-both-key-halves` counterexample. Inventing
the key would fabricate content. *"Calibration used Albite and Kaersutite"* is a genuinely different
statement from *"which standard calibrates Mg in olivine"*, and both are worth saying. The 27
step-level standards still gain `ada:defaultStandards` rows, so their certified values get a home.

`blankMaterial`, `coatingMaterial` and `reagent` are genuine non-standard materials and were never in
scope.

## THE ENUM HAD FOUR COPIES IN TWO REPOS -- NOW IT HAS ONE

**RESOLVED 2026-12-18**, both repos the same day. The forms app stopped restating the enum and now
READS it from gBB's resolved `adaProduct` and `tappDefinition` (metadata `f6c74a2`); gBB collapsed
its own two copies into one authored home. The table is kept as the record of what was there:

| # | file | shape | now |
|---|---|---|---|
| 1 | `gBB/_sources/BaseSchema/geochemBaseProfile/schema.yaml` (~line 790) | YAML `enum` | **`$ref` into 2** |
| 2 | `gBB/_sources/BaseSchema/tappDefinition/schema.yaml` (~line 2012) | YAML `enum` | **THE ONE HOME** |
| 3 | `metadata/ada_metadata_forms/core/services/prov_activity.py` | `REAGENT_ROLES` tuple | reads gBB |
| 4 | `metadata/ada_metadata_forms/templates/core/record_form_tabs.html` ~3273 | JS `REAGENT_ROLES` array | reads gBB |
| 4b | the same template, ~5633 | a SEPARATELY hardcoded `<option>` list | reads gBB |

**This table UNDERCOUNTED the forms side.** It found three copies there by grepping for the two
shapes it already knew; the forms session reports **five** -- those three plus the new-TAPP dialog
and the method editor's selects, and a sixth free-text field. Enumerating a field's readers by the
code shape you have already found is `SILENT_SUCCESS` #17, arriving here in the handover itself.

4 and 4b are two copies inside one file, so the template can drift against itself. `prov_activity.py`
says it plainly: values outside these sets *"make the document invalid, so the form offers them as
choices and resource_node drops anything else rather than emitting it."* The mirror is deliberate and
correct -- which is exactly why gBB must not move first.

**If gBB narrows the enum before the form does**, the form keeps offering both retired terms, a user
picks one, `resource_node` emits it because it is still in `REAGENT_ROLES`, and gBB rejects the
resulting record. That is the failure the mirror exists to prevent, arriving backwards.

## Order of operations

1. **Measure the stores.** Needs credentials gBB sessions do not have. Count records carrying
   `ada:reagentRole` of `interferenceStandard` or `referenceMaterial` across `ada2`, `ada_subjects`
   and `method_registry`. **Do not infer zero from gBB's zero** -- gBB reads 0 live uses of
   `interferenceStandard` and the forms app offers it anyway; that gap is what this handover is for.
2. **Migrate any records found.** A `referenceMaterial` entry becomes an `ada:defaultStandards` row
   of the procedure's standards table. An `interferenceStandard` entry becomes an
   `ada:targetSpeciesColumns` entry -- `Interference Correction Standard` is keyed by BARE target
   species, so it is a column of the per-species table, not of the assignment table. One table per key.
3. **Drop both terms from all three metadata homes** (3, 4 and 4b). Grep the template for the second
   copy; fixing only `REAGENT_ROLES` leaves the `<option>` list offering them.
4. **Then** gBB removes them from homes 1 and 2, regenerates, and runs the gates.

Steps 1-3 were `amds-ldeo/metadata`'s and are **DONE** (2026-12-18). Step 1 measured **0 uses** of
either term: `method_registry.method_definitions` 511 rows (which uses `secondaryStandard` 72,
`primaryStandard` 6, `coatingMaterial` 1), and `ada2` and `ada_subjects` `json_table` 7,447 rows
each, whose corpus generator writes no `ada:reagentRole` at all. So step 2 had nothing to migrate,
and step 3 fell out of the consolidation -- the copies are gone, so the form stops offering a term
the moment gBB drops it. Step 4 is gBB's and is **DONE** in this change.

The forms' reader pools both schemas and requires exactly one distinct enum array, raising
`ValueError` naming each variant if they disagree. It SKIPS a node with no `enum`, which is why
gBB's `$ref` is safe: resolution promotes rather than inlines at the point of use, so one node
carries a bare internal `$ref` -- idiomatic here, 145 of them already -- while `adaProduct` still
yields the one array the reader needs. Do not "fix" that node by restating the enum: that would
recreate copy 1.

## What gBB has done, and what is still PENDING

**DONE 2026-12-18.** `Module_CompositionQC`'s *Secondary Reference Materials* row was gBB's only
live use of `referenceMaterial` in a sidecar, and has been re-selected to `secondaryStandard`. One
further use was found in a STATIC example that no generator rewrites --
`geochemBaseProfile/examplegeochemBaseProfile.json`, a "Multi-element tuning solution, 1 ug/L" --
and became `reagent` on Stephen's call, a tuning solution being a consumable rather than a material
whose accepted values are used. A bare substring grep for `referenceMaterial` reads 297 files and
is useless here: it matches the enum DECLARATION inlined into every resolved schema. Count uses as
a VALUE, in `example*.json`, or you will measure the schema and call it the corpus. The row was:

```
$Dataset.prov:wasGeneratedBy.schema:instrument[ada:reagentRole='referenceMaterial'].schema:name
```

The change queued for it is a **RE-SELECT, not a re-path**: the selector becomes
`ada:reagentRole='secondaryStandard'`, a RETAINED term. Secondary reference materials genuinely are
secondary standards, so this is the semantically right term and not a workaround.

It is deliberately NOT re-pathed to `$MethodDefinition.ada:standardTemplate`. That row is
`$Dataset`-rooted and the 12 examples it drives are `$Dataset`-rooted detail blocks, where a
`$MethodDefinition` path does not apply -- the value falls to the block ROOT as an unconstrained
string while every example still validates. That exact failure was measured and reverted for
`delta or epsilon Value Reference Standard` on 2026-12-17; there is no record-side standards table,
and inventing one is not part of this migration.

**So gBB does NOT yet read zero live uses of `referenceMaterial`.** It will once the re-select lands
and the 12 detail examples regenerate off the `no value available: secondaryReferenceMaterials`
scaffold. Treat "gBB is clear" as unconfirmed until then; this file will not be updated
automatically, so ask the gBB session, or grep:

```
git grep -c "ada:reagentRole='referenceMaterial'" -- docs/modules docs/*.schemapaths.csv
git grep -c '"ada:reagentRole": "referenceMaterial"' -- '_sources/**/example*.json'
```

Either way, **gBB reaching zero is a precondition for step 4, not permission to take it.** The form
and the stores still decide, and nothing in gBB can see their state.

`interferenceStandard` needs no gBB migration at all -- it already reads 0 live uses here, and has
since before this work.

Remaining gBB references are inert and correctly left alone: `archive/` (retired blocks),
`build/` (regenerated from `_sources` by the OGC postprocess), and 11 `docs/archive/*.schemapaths.csv`
(historical sidecar revisions; tracked, but read by nothing).

## Checks

Neither term appears anywhere in the `tapp/` submodule, so no workbook change is needed and Ruolin
is not blocked on this. No gBB fixture or test uses either term.

gBB has no check that would catch the cross-repo drift in either direction: nothing in this repo
reads `prov_activity.py`, and nothing in the forms app reads gBB's enum at build time. The coupling
is by convention and by this document. A real fix is for the form to read the published enum rather
than restate it -- the same "one home" move `KEYED_TABLES` just made for the keyed domains -- but
that is a design change, not part of this migration.
