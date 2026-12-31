# ADA Geochemistry Building Blocks -- Agent Guide

Technical reference for AI coding agents working in this repository.

## Repository purpose

Modular metadata schema components for the Astromat Data Archive (ADA), built on the OGC Building Blocks pattern. Defines JSON Schema building blocks for geochemistry analytical technique metadata, extending shared CDIF base schemas.

## Directory layout

Restructured 2026-06. `geochemProperties/`, `analysisSpecificDetails/`, `techniqueProtocols/`, and `profiles/` are **gone** — everything is now under `BaseSchema/`, `registry/`, or a per-technique directory.

```
_sources/
  BaseSchema/                17 shared BBs
    adaProduct/              base product profile (composes CDIF v1.1)
    tappDefinition/          base TAPP definition (was geochemProperties/methodDefinition)
    instrument/ laboratory/  extend the CDIF instrument / spatialExtent BBs
    image/ imageMap/ tabularData/ dataCube/ collection/ document/
    supDocImage/ otherFile/ files/            file-type BBs + the hasPart union
    structuredData/ spatialRegistration/ creativeWork/ stringArray/
    modules/                 composition modules (16, measured 2026-10-27): aggregation,
                             blank, calibrationFactor, collisionCell, compositionQC,
                             core, geochronology, icpms, laserAblation, mcIcpms,
                             reportingCore, samplingUnitSelection, singleCollector,
                             solutionIntroduction, targetSpecies, uPb — shared fields
                             factored out of the technique overlays; see CLAUDE.md.
                             group1 is archived to archive/modules/ (a1ba43b19); this
                             list named it as live until 2026-10-27.
  registry/                  shared catalogs (was techniqueProtocols/)
    targetSpeciesColumns/      registered BB (isTypeLibrary): PropertyValueSpecification $defs, 223
    targetMaterialColumns/     registered BB (isTypeLibrary): PropertyValueSpecification $defs, 18
    monitoredPropertyColumns/  registered BB (isTypeLibrary): PropertyValueSpecification $defs, 63
    reportedPropertyColumns/   registered BB (isTypeLibrary): PropertyValueSpecification $defs, 1
    parameterTemplates/        registered BB (isTypeLibrary): PropertyValueSpecification $defs, 356
    parameterValues/           registered BB (isTypeLibrary): PropertyValue $defs, 1232
    vocab/                     catalog: DefinedTermSet files (by @id, not $ref), 456
  techniqueProfile/          93 technique dirs under two roots
    geochemProfile/          the 61 TAPP-aware techniques
      <TECH>/tapp/           TAPP definition                                        (61)
      <TECH>/detail/         per-dataset analysis detail                            (61)
      <TECH>/profile/        path-driven profile: geochemProduct + detail + TAPP linkage (34,
                             the set registered in build_profile.PROFILES)
      <TECH>/profile-ada/    LEGACY, nothing regenerates it; 5 retired in #225      (4)
    adaProfile/              the other 32 techniques, untouched by the TAPP work
      <TECH>/profile-ada/    generic profile: adaProduct + componentType only        (31)
      <TECH>/detail/         instrument-detail stub                                  (14)
build/                       Generated outputs (register.json, annotated schemas, RDF exports, reports)
tools/                       Python tooling for generation, validation, and auditing
docs/                        TAPP workbooks, schema-path sidecars, and the pipeline guides
.github/workflows/           CI: OGC postprocess, viewer deployment
```

**Directory names are not profile names.** `XCT/profile` publishes `adaLabXCT`, `SEM/profile-ada` publishes `adaSEMFull`, `EPMA/profile-ada` publishes `adaEPMAFull`. The canonical name is the `schema:subjectOf.dcterms:conformsTo` const inside each schema — resolve it from there, never from the path.

The convention is `ada<TECH>` for a TAPP `profile/` and `ada<TECH>Full` for its legacy `profile-ada/` twin, so the two generations never share a URI. This paragraph claimed `SEM/profile` published `adaSEMFull` until 2026-10-18 — the reverse of the truth since the SEM rename in #149 — and `EPMA/profile-ada` did publish the bare `adaEPMA` until #157 split it. A cid shared by two blocks is a fork whose winner is read order, and it also breaks conformance detection: `build_conformance_sidecars` emits one sidecar per distinct cid, so it keeps one block and discards the other's `ada:componentType` vocabulary with it. That cost 257 TEM records their technique profile.

**Detail blocks are not uniformly placed**, and placement does **not** track whether the technique is path-driven — SEM-FIBSEM and SEM-Imaging have path-driven profiles but hasPart-item details. Of the 30 (recounted 2026-09-05; the earlier 7/18 split predates the LA-* and Solution-* additions):

- **13 overlay the `schema:Dataset` root** (analyst contributor, session dates, sample, funding, per-analysis parameters), carrying no `ada:componentType`: Basemap, EPMA, LA-MC-ICPMS, LA-MC-ICPMS-UPb, LA-Q-ICPMS, LA-Q-ICPMS-UPb, LA-SF-ICPMS, LA-SF-ICPMS-UPb, SEM, SEM-Composition, Solution-MC-ICPMS, Solution-Q-ICPMS, Solution-SF-ICPMS.
- **17 pin `ada:componentType`** and overlay a `schema:distribution.hasPart` item: ARGT, DSC, EAIRMS, ICPOES, L2MS, LAF, NanoIR, NanoSIMS, PSFD, QRIS, RITOFNGMS, SEM-FIBSEM, SEM-Imaging, SLS, TEM, VNMIR, XCT, XRD.
- **Mismatch to watch:** TEM, XCT, SEM-FIBSEM and SEM-Imaging are hasPart-item blocks but their path-driven `profile/` composes them top-level. Latent only because no record currently conforms to those profile names.

Any consumer walking detail blocks must handle both. (`grep -L 'ada:componentType' _sources/techniqueProfile/*/*/detail/schema.yaml` re-derives the first list.)

## Building block structure

Each building block directory contains a standard set of files:

- `schema.yaml` -- canonical JSON Schema source (Draft 2020-12)
- `*Schema.json` -- generated JSON equivalent of schema.yaml (via `regenerate_schema_json.py`)
- `bblock.json` -- OGC Building Block metadata (name, status, version, tags)
- `description.md` -- human-readable documentation
- `examples.yaml` -- usage examples for validation testing
- `context.jsonld` -- JSON-LD context for RDF mapping
- `resolvedSchema.json` -- structured resolved schema (all $refs resolved into `$defs` + internal `$ref`, recursion-safe, ~88–90% smaller than the old fully-inlined form; via `resolve_schema.py`)
- `rules.shacl` -- SHACL validation shapes

Profiles additionally compose base schemas via `allOf` references.

## Schema composition pattern

- Property blocks define ADA-specific metadata elements
- `geochemProduct` is the **domain-neutral base product profile**: it composes the CDIF base schemas from mbb's `_sources/profiles/cdifProfile/` (CDIF **v1.1**) via `allOf` — `cdifCore`, `cdifDataDescription`, and `cdifProvenance` unconditionally; `cdifManifest` (was `cdifArchiveDistribution` in ≤1.0) behind an `if/then` that fires only when a `schema:distribution` item carries `schema:Collection` in `@type`, so monolithic single-file distributions aren't held to the manifest rules. It carries **no** ADA-specific requirements (optional `schema:additionalType`, not required `ada:componentType`), so it stays reusable outside ADA.
- `adaProduct` **extends `geochemProduct`** (`allOf: [$ref ../geochemProduct/schema.yaml, …]`) and adds the ADA/SAMIS overlays: technique types, instrument/lab/sample, required `ada:componentType`. `geochemProduct` has **no** dependency on `adaProduct` (verified) — the arrow points one way.
- Base-selection rule for technique profiles: `geochemProfile/<TECH>/profile/` (generic, path-driven, 34) → **geochemProduct**; `geochemProfile/<TECH>/profile-ada/` (4 ADA variants) and every `adaProfile/<TECH>/profile-ada/` (31) → **adaProduct**. `profile` variants additionally compose the technique's `detail` block (the TAPP link itself, `schema:actionProcess {"@id"}`, is a reference no schema can follow). Principle: geochem→geochemProduct, ada→adaProduct.
- External schemas are referenced via full HTTP URLs **pinned to an immutable mBB tag**:
  `raw.githubusercontent.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks/refs/tags/snapshot-2026-11-16b/_sources/...`.
  That tag is a dated snapshot of mBB's `main`, **not** a release: it carries current development
  content, and the pin exists for reproducibility rather than release parity. Pinning instead to
  `profiles-v1.1` (the tree the CDIF 1.1 profile family was emitted from) was measured and
  rejected: mBB gained a great deal between that commit and now, so resolving the older tree
  dropped roughly 55,000 constraint occurrences across 208 of 253 blocks -- 12,466 `required`,
  8,723 `anyOf`, 1,907 `additionalProperties: false` -- which `tools/constraint_census.py` caught
  and no positive example could (see `docs/SILENT_SUCCESS.md` section 1). To move to a newer mBB,
  cut a new snapshot tag there, swap it in these URLs, re-run `--refresh-remote`, then
  `regenerate.py` and `constraint_census.py --write` in the same change. The Pages base
  (`cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/`) serves mBB's `main`
  and is therefore the cutting edge; it is deliberately **not** used for `$ref` targets here,
  because a moving base makes a build unreproducible and can change validation outcomes without a
  commit in this repo. `raw.githubusercontent.com` returns `text/plain`, which is harmless: the
  postprocessor's `$ref` retriever parses response bytes as YAML and never inspects Content-Type.
  To move to a newer CDIF release, change the tag in these URLs and re-run
  `resolve_schema.py --refresh-remote`.
- **A profile's conformance URI carries the CDIF version it is built on:**
  `https://w3id.org/geochem/metadata/profiles/1.1/{profile name}` for every profile built on the
  CDIF 1.1 conformance URIs (`snapshot-2026-11-16`). A record is validated against the current
  build of the profile it names, and each CDIF profile requires its own versioned URI, so moving
  the pin to a CDIF with new URIs (2.0) changes what every existing record must declare. When
  the pin moves to such a CDIF, change the version segment in the same change
  (`CID_BASE` in `build_profile.py`, `GEOCHEM_BASE` in `build_conformance_sidecars.py`, the
  literals in `_tapp_lib.py`, the authored `BaseSchema` schemas and examples), so that records
  declaring the 1.1 URIs keep naming the schemas they were written for.
- Human-facing prose links in `description.md` files still point at the Pages base on purpose — a
  reader following a documentation link wants the rendered page, and raw would serve plain text.
  Those links do not affect validation.
- `vendor/remote/` holds a vendored copy of every mBB file in the `$ref` closure (91 files), keyed
  by URL, with `vendor/remote-lock.json` recording `{bytes, sha256}` for each. Fetching is off by
  default (`_ALLOW_FETCH = False`), so a regeneration is offline and reproducible, and the resolver
  warns if a vendored file stops matching its lock entry.
- Local schemas use relative `$ref` paths (e.g., `../stringArray/schema.yaml`)

## Module composition — how a shared field is defined once

A module factors out fields many techniques share so a field is defined
**once** rather than once per technique. `_sources/BaseSchema/modules/*`
is **generated** from the sidecars in `docs/modules/Module_*.schemapaths.csv`
— do not hand-edit a module's `schema.yaml`.

**Composition has two halves, and they behave differently.**

*Structural fields* (laboratory, operator, dates) live inside a module's
root `$def` — `ProcedureIdentification` / `AnalysisIdentification` — and a
technique `$ref`s them directly. This half works: `module_composition.py`
reports 19–37 covered rows per technique.

*Parameters* cannot work that way. A module cannot constrain
`schema:additionalProperty` — that array belongs to the technique — so a
module publishes each parameter as a separate `Param_<Side>_<name>` `$def`
and the technique unions it into its own `anyOf`. `schema_path_emitter.py`
does this, and it is what gives a shared parameter ONE identity
(`ada:parameter/module/<Module>/<name>`) instead of one per TAPP.

**Three conditions gate dropping a technique's own row** (see
`module_composition.py` docstring): the module has the field, the field
has a placement in the module's sidecar, and the `$def` for that side
exists. *A module field with no path contributes nothing*, so the
technique keeps its row. This is deliberate — dropping a row the module
does not actually supply removes the field from the schema while
instances still carry it.

**The `variableMeasured` guard.** Where a technique routes a field to
`schema:variableMeasured` (a reported property) rather than
`schema:additionalProperty`, composition is skipped and the technique
keeps its own def — the module's shape lacks the `cdi:InstanceVariable`
typing a dataset variable needs. This is why
`calibrationFactorAndDeterminationMethod` has a module `Param_*` def with
zero consumers and 14 technique copies. **That is correct, not drift.**

### Where coverage stands (measured 2026-08-26)

Across the 16 technique `tapp/` schemas: **242 parameters composed from a
module, 694 minted per technique — 25%.** The split tracks which modules
exist:

| technique | composed | own | shared |
|---|--:|--:|--:|
| LA-MC-ICPMS-UPb | 44 | 67 | 39% |
| Solution-MC-ICPMS | 25 | 44 | 36% |
| LA-MC-ICPMS | 30 | 67 | 30% |
| EPMA | 5 | 14 | 26% |
| SEM | 4 | 27 | 12% |
| TEM | 5 | 39 | 11% |
| Lab-XCT | 3 | 36 | 7% |

`LaserAblation`, `MCICPMS`, `SolutionIntroduction` exist; nothing
equivalent covers electron-beam or tomography.

**Do not measure duplication in `_sources/registry/`.** Those catalogues
are `isTypeLibrary: true` and per-technique *by construction* — all 1,325
defs carry a TAPP identity even where the technique composes the module.
Counting there says the registry is 87% duplicated, which is true and
means nothing. Measure the `tapp/` schemas.

### Drafting a module

`tools/draft_module.py` drafts from the TAPP tables for the LA family;
`docs/modules/draft/README_ElectronBeam.md` documents the same method
applied to electron-beam. The rule in both: **definitions come from the
tables, never invented.** A field qualifies only if it appears in more
than one table, carries identical structure (both tiers, data type,
`Keyed By`), and is not already module-owned. Structural conflicts are
refused, not averaged. Where prose differs but structure does not, use
the *majority* wording and preserve the variants — the longest is not the
right one, it is often a single technique's vernacular.

Drafts live in `docs/modules/draft/` as `Draft_Module_*`. They are ours
and provisional; the library's modules are Ruolin's to author (see
`docs/upstream-requests.md` §1).

## Key identifiers

- **Identifier prefix:** `ogch.` (e.g. `ogch.BaseSchema.instrument`, `ogch.techniqueProfile.EPMA.detail`, `ogch.BaseSchema.adaProduct`; was `ada.bbr.metadata.`)
- **Import source:** `https://cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/build/register.json`
  — still the Pages base, i.e. mBB's cutting edge, unlike the `$ref` targets above. Nothing in this
  repo resolves a schema through the imported register (there are no `bblocks://` refs), so this
  feeds register metadata and cross-linking only. Pinning it to the snapshot tag would be a partial
  fix at best: mBB's published `register.json` has ~1835 absolute Pages URLs baked into it, so the
  tagged copy still advertises cutting-edge locations for every block it describes. Left as-is
  pending a decision.
- **Viewer URL:** `https://amds-ldeo.github.io/geochemBuildingBlocks/`

## componentType architecture (canonical mapping in spreadsheet)

`ada:componentType` is a **string** on each archive `hasPart` item (e.g. `"ada:EPMAImageMap"`). The term list is governed by a vocabulary; two schema layers add per-context constraints.

**Governing vocab (annotation, not enum).** `_sources/registry/vocab/componentType.json` is a SKOS ConceptScheme (`@id: ada:vocab/componentType`, ~22 universal terms; a plain data file, no `register.json` entry). The base products reference it by **annotation only**: the `universalComponentType` `$def` in `adaProduct` is `{type: string, schema:inDefinedTermSet: "ada:vocab/componentType"}` with **no inline enum**, so at the base layer any string validates. `geochemProduct` exposes it as an optional **`schema:distribution[].schema:additionalType`** (annotated, not enumerated) — NOT at the record root, where `schema:additionalType` is the unrelated *Product Type* and carries no pin. Two positions, one property name: a grep that lands on the root one says the vocab is unexposed, which is wrong. `adaProduct` instead REQUIRES `ada:componentType`, on a monolithic distribution itself or on each `schema:hasPart` member of a bundle.

1. **Base BB enums** — each file-type building block (`image`, `imageMap`, `tabularData`, `collection`, `dataCube`, `document`, `supDocImage`, `otherFile`) declares `ada:componentType: type: string, enum: [...]`. The enum is derived from the **Components worksheet** of `C:\GithubC\amds-ldeo\metadata\ADA-AnalyticalMethodsAndAttributes.xlsx` (sheet `Components`, cols `componentType`/`FileType`/`isSupplement`). This enforces file-type ↔ componentType mapping (e.g. `ada:EPMAImageMap` only validates on parts whose `@type` includes `ada:imageMap`). Refresh via `python tools/apply_componentType_enums.py --refresh --xlsx <path>`; the cache `tools/componentType_enum_cache.json` is committed. `FileType` `otherFile` (universal catch-all) and `video` both map to the otherFile BB.
2. **Profile-level `anyOf`** — each technique profile's `schema:hasPart.items` uses a schema-level `anyOf` with three kinds of branch: (a) `$ref: '../../../../BaseSchema/adaProduct/schema.yaml#/$defs/universalComponentTypeBranch'` for universal componentTypes — **always adaProduct, and only from the 35 `profile-ada` blocks**; measured 2026-11-04, no TAPP-based `profile/` block references it at all, taking its componentType list from `build_tapp.TAPP_CONFIGS[<tapp>]["component_types"]` instead. `geochemProduct` carried a second, never-referenced copy of the `universalComponentType` `$def` until it was removed that day; (b) inline `properties.ada:componentType: {type: string, enum: [...]}` for technique-specific componentTypes that have no detail block; (c) `$ref: '../detail/schema.yaml'` for the 18 techniques whose detail block is the hasPart-item kind. Techniques whose detail overlays the dataset root instead (EPMA, SEM, Geochron, Solution-*, …) do not use branch (c) — their profile `$ref`s the detail at the top level. Detail schemas pin `ada:componentType` via `anyOf: [{const: "..."}]` consts and contribute detail-specific sibling properties (e.g. `ada:spectrometersUsed`, `ada:signalUsed`) on the same hasPart item — flat, not nested.

**Sync checker.** Because the base layer is annotation-only, JSON-Schema validation no longer catches componentType drift by itself. `python tools/check_componentType.py` restores it: fails if a universal vocab term is absent from the enum cache, if a base schema stops annotating the vocab `@id`, or if any example `ada:componentType` is not a known term (universal vocab ∪ enum cache ∪ per-technique profile enums). Run it after editing the worksheet, the vocab, or example componentTypes.

`files/schema.yaml`'s outer `anyOf` over base BBs has no permissive `schema:MediaObject` fallback — without it, parts whose `@type` doesn't match a specific BB will (correctly) fail validation.

**`schema:encodingFormat` shape.** At distribution/member sites — `geochemProduct` distribution items, `collection` filelist entries, `files` top-level, `otherFile` — `schema:encodingFormat` is an **array of strings** (`{type: array, items: {type: string}}`), matching upstream CDIF `dataDownload`. The **one exception** is `schema:relatedLink[].schema:target.schema:encodingFormat` (the `schema:LinkRole` → `schema:EntryPoint` target), which is a **scalar string** — a link target names one resource with one registered MIME type. Aligned 2026-08 (`51556aaf`; scalar-target revert `98a3d04e`).

## adaProduct → cdifProvActivity composition

`adaProduct.allOf` includes `cdifProvenance` (which $refs `cdifProvActivity`). adaProduct redefines `prov:wasGeneratedBy.items.properties` to add ADA-specific keys; via `allOf` merge the cdifProvActivity constraints still apply.

- `schema:instrument` (since 2026-11-11, replacing the role-keyed `prov:used` wrappers) is an **array** of what the analysis used — instruments, computational tools and reagents — told apart by the Wikidata kind term in `schema:additionalType` (`https://www.wikidata.org/entity/Q3099911` / `Q7397` / `Q2356542`); geochemBaseProfile pins each kind's shape. The TAPP followed is `schema:actionProcess {"@id"}`, or `schema:isBasedOn` on the activity's inline workflow. The superseded `prov:used` spellings are closed off.
- `schema:location` (laboratory) — was renamed from `ada:laboratory`.
- `schema:object` (samples analyzed) — was renamed from `schema:mainEntity`. Requires upstream `cdifProvActivity.schema:object` to accept arrays of `schema:Thing` (extended in CDIF mbb to satisfy schema.org range = schema:Thing). `schema:result` extended symmetrically.

## Tools

### Schema generation and resolution

| Tool | Purpose |
|------|---------|
| `generate_profiles.py` | Generate technique profile building blocks from config data. Run with `--list` to see all profiles, or pass a profile name to regenerate one. |
| `regenerate_schema_json.py` | Sync `*Schema.json` from `schema.yaml` sources. Use `--dry-run` to preview. |
| `property_labels.py` | Human-readable `title` labels. `record_labels()` reads them from geochemProduct and `container_labels()` from tappDefinition — the blocks that DEFINE those properties, so each label has one home and no generator restates it. `label_overlay()` applies them to dataset-root properties and is deliberately NOT recursive; `label_by_name()` applies `CONTAINER_KEYS` at any depth, which is safe only for names whose meaning does not change with position. `check_label_collisions()` refuses a label equal to any block's own top-level title, which the viewer would drop as a type name. Called by `build_profile` and `build_pathdriven`: a generator that COMPLETELY redefines a labelled property discards the base title and must carry it over. |
| `resolve_schema.py` | Resolve all `$ref` into a structured `resolvedSchema.json` (`$defs` + internal `$ref`, recursion-safe, ~88–90% smaller). The old fully-inlined output and separate `*StructuredSchema.json` files are gone; `--structured` is now a no-op. Supports `--all`, `--flatten-allof`. Canonical copy from metadataBuildingBlocks. |

> **Former blocker, lifted 2026-08-19: `resolve_schema.py --all` runs clean again.**
> The resolver fetches upstream CDIF `$ref`s over HTTP from the **published gh-pages** copy of metadataBuildingBlocks (not a local checkout). Through mid-2026-08 that copy was stale — its `cdifDataStructure` carried a dangling `$ref: '#/$defs/id-reference'` — so resolving stamped temp-dir paths into `$comment`s ("could not resolve fragment /$defs/id-reference in …\Temp\resolve_schema_XXXX\…") and dropped `cdifConceptOrTermOrString` defs, regressing ~64 resolvedSchemas. CDIF now publishes `objectReference`; the repo was repointed (`dc55e089`) and regenerated against it (`6be59b52`), and `--all` output is committable again. The failure mode is worth recognising because it recurs whenever mbb gh-pages lags its source (mbb `process-bblocks` CI going red stops `deploy-viewer` republishing). Decouple lever if it does: seed `resolve_schema.py`'s `_URL_CACHE` to a local mbb checkout (see auto-memory `targeted_resolve_acceleration` / `resolvedschema_regen_deferred_2026_08`).

### Validation and auditing

| Tool | Purpose |
|------|---------|
| `audit_building_blocks.py` | Comprehensive audit: file completeness, schema.yaml vs JSON consistency, resolvedSchema freshness (via the structured resolver), example validation, SHACL coverage. `isTypeLibrary` BBs (reusable `$defs` libraries with no instantiable root class, e.g. `stringArray`, `parameterValues`) are exempt from the standalone-example and SHACL-NodeShape requirements. Run with `--filter <name>` or `--json -o report.json`. |
| `audit_shacl_coverage.py` | Check SHACL rules cover all schema.yaml properties. Reports missing/extra shapes and severity mismatches. Use `--verbose` for detail. |
| `validate_examples.py` | Validate example JSON files against resolved schemas. Reads the sibling `resolvedSchema.json` — the canonical artifact, produced by the linear structured resolver. `--live` re-resolves from source instead, which is combinatorial in the reference graph and stopped converging once composition modules widened it (three runs killed after 3, 8 and 9 hours); use it only to check a `schema.yaml` edit that has not been re-resolved yet. `--filter` targets specific blocks. |
| `validate_application_grid.py` | Check the analytical-mode Y/N grid in the TAPP tables — blanks, non-Y/N values, rows that are N for every application, and applications no row applies to. Reads the CSVs the wired techniques build from (via `TAPP_CONFIGS`), so it always checks the revision the generator reads. Reads the span POSITIONALLY (`Keyed By` → `Literature Assessment`), unlike `build_tapp.mode_columns`, which also requires every cell to be Y/N — applying that filter here would let a column holding one bad value vanish from the grid instead of being reported. |
| `validate_instance.py` | Profile-aware validation of metadata instances. Auto-detects profile from `dcterms:conformsTo`. Supports `--dir`, `--profile`, `--termcode-fallback`. |
| `compare_schemas.py` | Detect drift between schema.yaml and *Schema.json (missing properties, type mismatches). |
| `draft_variable_registry.py` | **PROTOTYPE, report-only — nothing consumes its output, and no identifier in it resolves.** Factors the six per-technique parameter registries into shared PROPERTIES and represented VARIABLES (model decided 2026-12-30). The registries hold **2077** `$defs` (re-measured 2026-12-30), each minted per consuming technique; **2037** are live, under **275** distinct workbook labels. It mints **273** properties (`skos:Concept`) and **273** variables (`cdi:RepresentedVariable`, in CDIF's vendored `cdifRepresentedVariable` shape: the property through `cdif:usesConcept`, the unit type through `cdif:measures`, and ONE of a quantity kind, a term set or neither). A procedure-side `schema:PropertyValueSpecification` names its property with `cdif:usesConcept`; an analysis-side `schema:PropertyValue` with `schema:propertyID`. **A value's `@id` is not its property**: the target is `@id` optional on a value and derived from its parent node, which NO emitter writes yet — the schemas still pin both to one `ada:parameter/<TAPP>/<name>`. Identifiers have the base `https://w3id.org/geochem/variable/`, with no technique in a name unless two techniques use one name for different properties (today only `property/xrd/stepSize`). **A data type does not state a quantity kind**: `value_domain()` reads the workbook's Data Type cell, and a unit gives the kind through the checked `UNITS` table (57 of 85 quantities), a controlled list gives a term set (47 of 48) and the scale class `qudt:NominalScale` — QUDT has no quantity kind for a categorical value, so the level of measurement is written in `cdif:unitOfMeasureKind` instead, a stretch of that slot since CDIF has none for a scale — and text gets neither. Every variable is given the unit type Analysis; 13 from the workbooks' `2. Samples` section are flagged for review. **The cost is definitional, not mechanical**: 24 labels carry more than one definition within a side. It now READS `docs/variable_registry_decisions.json` (25 decisions): a `one-of` becomes one property carrying every wording, because the decision picks one in prose and the tool does not; a `split` becomes several, assigned by the decision's technique list and never by its positional `takes_variants`. Four labels have no decision, mint nothing and are emitted under `conflicts`; `--group-conflicts`, which triages every conflict decided or not, classes all four as wording only. **Liveness is per TECHNIQUE, not pooled** (fixed 2026-11-22): a def belongs to one technique, so a pooled label check kept 3 defs alive on the strength of a different technique's row. It reports 40 `retired_usages` and FAILS OPEN for a technique whose workbook cannot be read. `--write` emits `docs/variable_registry_draft.json` as JSON-LD, which is **gitignored** — it has no reader. `--write` also writes the same graph as Turtle, `docs/variable_registry_draft.ttl` (gitignored; 3,122 triples, checked isomorphic to the JSON-LD), laid out like the measured Turtle whose base it shares. Each property carries its `skos:prefLabel` again as `rdfs:label`, and an EMPTY `skos:note` as a slot for content a person adds later. |
| `variable_similarity.py` | **PROTOTYPE, report-only — nothing consumes its output.** Ranks pairs of `draft_variable_registry.py`'s logical variables that may be ONE concept under two labels, which exact-label grouping cannot see. Scores label, definition wording and (with `--vectors`) embedding similarity, and orders the result by whether any technique carries both labels. Writes SSSOM with every row `skos:relatedMatch`: a score ranks, it does not assert. Needs numpy, which `requirements.txt` does not pin. See `docs/VARIABLE_SIMILARITY.md`. `--measured <draft.json>` runs the same passes over the 856 PROPERTIES of the measured-variable draft instead (2026-12-30), with co-occurrence in one RECORD as the context: 810 candidate pairs, 450 never in one record (a 30-pair sample read as 11 one property, 7 one property at another index, 6 different, 6 arguable) and 360 found together (0 of 30 one property). `--cross <variable_registry_draft.json>` with `--measured` compares the two lists and keeps only pairs with one of each, ranking neighbours within the other list: 156 pairs, read as 16 one property (on 11 parameter properties, all sample or session facts and quality statistics), 32 arguable, 108 different. |
| `embed_variable_texts.py` | Embeds the texts `variable_similarity.py --dump-texts` wrote, for its `--vectors` pass. Needs `fastembed`, which is in NO requirements file on purpose — run it in its own virtual environment, never the generators'. First run downloads a ~520 MB model. See `docs/VARIABLE_SIMILARITY.md`. |
| `draft_measured_variable_registry.py` | **PROTOTYPE, report-only — nothing consumes its output.** Drafts RepresentedVariable candidates from the measured variables ADA RECORDS carry (`schema:variableMeasured` in `ada2`), a different population from the procedure parameters `draft_variable_registry.py` factors. Splits each column name into a species and a name pattern, accepting a split only on evidence, and reports what it could not factor. Factors a numeric INDEX on the same evidence (three or more labels differing in nothing else; 25 series), keys properties without regard to case, and lists the record DOIs (`recordIds`) of each property and candidate so that co-occurrence in one dataset can be asked. Read-only database session; needs `requirements-db.txt`. See `docs/MEASURED_VARIABLES.md`. Since 2026-12-31 it reads three record descriptions differently from how the records write them: `DESCRIPTION_FIXES` (two, keyed by column name and description: calcium named on a cerium column) and `DESCRIPTION_SPELLING` ("concentraions"). 695 instances; the summary counts them and the records are unchanged. |
| `draft_measured_represented_variables.py` | **PROTOTYPE, report-only — a trial of a modelling.** Writes every candidate that names a species from `draft_measured_variable_registry.py --out` as a `cdi:RepresentedVariable` in Turtle, using the slots CDIF's `cdifRepresentedVariable` block already has: the property (`cdif:usesConcept`), the unit type (`cdif:measures`), the quantity kind and the unit. The species is part of the property. Unit type and quantity kind come from an AUTHORED table, because no record states either. Every IRI is a draft and minted nowhere. Its docstring lists what the modelling does NOT decide. See `docs/MEASURED_VARIABLES.md`. IRIs are under `https://w3id.org/geochem/variable/` since 2026-12-30, the base the procedure-parameter draft uses; the two share `unitType/analysis` and nothing else. A property names its species with `draft:analyte` where the unit type is Analysis and `draft:constituent` otherwise; the authored `PARENTS` table puts the three EPMA correction families under `propertyFamily/correction-factor`. Since 2026-12-31 a property can be carried by a RESULT, a third unit type: `RESULT_CARRIER` puts the three EPMA ZAF correction factors on the unknown k-ratio (`Ix/Ipure`) of their element, so each is ONE property and the element sits on the unit type (`unitType/result/unk-k-rat-C`, `draft:resultOf` the k-ratio property). Measured on three archive files: wt% = 100 x (Ix/Ipure) / (Z x A x F) — the factors divide. `NOTES` fills six `skos:note`s with what each ratio's numerator and denominator are. The concentration properties carry a quantity kind since 2026-12-31 (`MassFraction` for ppm and wt%, `AmountOfSubstancePerUnitMass` for cm3/g and atoms/g); `FAMILY_PATTERNS` reaches the tokens a pattern builds, and `FAMILY` now also holds rows for properties with one or two species. |
| `audit_building_blocks.py` — `check_vocab_identifier_collisions` | Runs once over `registry/vocab`, not per block: two files claiming one `@id` is a relationship BETWEEN files that no per-block check can see. Nothing `$ref`s a vocabulary file — consumers resolve the `@id` — so a duplicate is a fork whose winner is decided by directory read order. Seven epmaTAPP vocabularies were forked this way with different terms (`Raster` vs `Rastered`). |

### Data collection

| Tool | Purpose |
|------|---------|
| `download_ecl_methods.py` | Download analytical method Excel workbooks from the EarthChem Library. Reads the methods list from a Google Sheet, scrapes ECL record pages for filenames, and POSTs to `dl_multi.php` to download. Supports `--dry-run`, `--output-dir`, `--delay`. Skips already-downloaded files. |

### Build and deployment support

| Tool | Purpose |
|------|---------|
| `augment_register.py` | Add `resolvedSchema` URLs to `build/register.json`. Uses the `ogch.` identifier prefix. Run during CI before viewer deployment. |
| `generate_custom_report.py` | Generate HTML validation report with granular SHACL severity breakdown from OGC postprocess `report.json`. |
| `cors_server.py` | Local HTTP server with CORS headers for testing the viewer. Default port 8090. |
| `build_html_views.py` | Render human-readable pages into `build/htmlViews/`: a **dataset record** page per product-profile instance and a **TAPP definition** page per protocol, linked by the record's own TAPP link (`schema:actionProcess` / `schema:isBasedOn`). Keyed values render as a grid (rows = the members the `defines:` row declares, columns = the properties keyed to that set). `--source examples` reads the 648 committed examples; `--source ada2` reads `public.json_table` via `ADA_NAME`/`DB_2024_USER`/`DB_2024_PASSWORD`/`DB_2024_HOST`/`DB_2024_PORT` (**not** `PGSERVICEFILE`/`.pgpass`). Also `--all`, `--doi`, `--limit`, `--no-tapp-pages`. |

### Tool provenance

`resolve_schema.py` and `regenerate_schema_json.py` are synced from the canonical copies in [metadataBuildingBlocks/tools/](https://github.com/Cross-Domain-Interoperability-Framework/metadataBuildingBlocks/tree/main/tools) — but **by merging, not copying**: neither side is a superset. This repo's copy carries `resolve_and_write_structured` (which `build_pathdriven.py` calls) and the `vendor/` remote lock that pins upstream CDIF fetches; mbb's carries the unresolved-ref gate and the type-library guard. A blind `shutil.copy2` in either direction breaks the other's pipeline. Do not edit locally beyond a deliberate merge. The audit, validation, and report tools were also sourced from that repository.

## CI/CD pipeline

1. **`process-bblocks.yml`** -- On push to main: runs OGC `bblocks-postprocess` validation, generates `build/register.json`, annotated schemas, RDF exports, `tests/report.json`
2. **`deploy-viewer.yml`** -- After postprocess completes: sets up Python 3.11, runs `augment_register.py` and `generate_custom_report.py`, generates viewer config, deploys to GitHub Pages

## Cross-repo relationships

- **tapp** ([amds-ldeo/tapp](https://github.com/amds-ldeo/tapp)) -- the authoritative TAPP source library (Ruolin's tables + modules + `composed_tapps.json`), vendored here as the **`tapp/` git submodule**. `tools/tapp_source.py:current_delivery()` resolves to it, and **refuses** rather than falling back to an inline `TAPPS<date>/` drop when the submodule is unpopulated (`require_delivery()` / `StaleDeliveryError`; override with `ADA_ALLOW_STALE_TAPP_DROP=1`, and see `docs/SILENT_SUCCESS.md` #7 for why the silent fallback was the bug). Clone with `--recursive`, then `git submodule update --init --checkout` (`--checkout` is required: `.gitmodules` sets `update = none`, which stops the OGC postprocess workflow's `git submodule update --recursive --remote` step from advancing the pointer behind our backs). Bump the delivery by checking out the revision you want and `git add tapp`. The tables are read-only to this repo — never edit them here.
- **metadataBuildingBlocks** (CDIF) -- upstream source for shared CDIF schemas and canonical tool copies. Schemas imported via OGC building blocks import mechanism.
- **CDIF profile release repos** (`profile-core`, `profile-discovery`, `profile-codelist`, `profile-datadescription`, `profile-manifest`, `profile-provenance`, `profile-conceptscheme`, `profile-datastructure`, under `C:\GithubC\CDIF\`) -- standalone repos with schemas, SHACL rules, and validated examples for each CDIF conformance class. Active revision work is on the `reviewRevision202606` branch. Conformance URIs (e.g. `https://w3id.org/cdif/core/1.1`) redirect to profile BBs in metadataBuildingBlocks via w3id.org.
- **ada_metadata_forms** (amds-ldeo) -- Django app that authors and validates ADA metadata, and hosts the TAPP (protocol) registry and editor. It reads this repo's `_sources/` directly: each profile's `resolvedSchema.json`, `BaseSchema/tappDefinition/resolvedSchema.json`, and the `registry/` catalogs (via its `sync_registries` command). Its `build.sh` shallow-clones `BaseSchema`, `techniqueProfile`, and `registry`. It builds a profile index by reading the `dcterms:conformsTo` const from each profile schema, and picks the path-driven vs generic variant per instance. Renaming a directory or changing a conformsTo const here will break it. The legacy monolithic `adaMetadata-SchemaOrgSchema-v3.json` is reference-only and no longer used for validation.
- **w3id.org/cdif** -- persistent identifier redirects for CDIF building blocks and conformance URIs. Maintained in smrgeoinfo/w3id.org fork.

## tappDefinition building block (v3)

Lives at `_sources/BaseSchema/tappDefinition/`. Was previously `geochemProperties/methodDefinition/`, then `techniqueProtocols/tappDefinition/`. Defines TAPP definitions as `prov:Plan` + `schema:Action` + `ada:TAPPDefinition` + `bios:LabProtocol` + `schema:HowTo` — all five required in `@type` (`minItems: 5` plus a `contains` per term).

- **Identity:** `schema:name`, `schema:identifier`, `schema:version`, `schema:measurementTechnique`, `schema:object` (target materials), `schema:instrument` (an array of instruments, computational tools and reagents, by kind — `$defs/PlanResource`), `schema:location` (laboratory; was `ada:laboratory`), `schema:agent`
- **Workflow:** `schema:actionProcess` contains a `schema:HowTo` with ordered `schema:Action` + `schema:HowToStep` steps (sample prep, calibration, acquisition, data processing, QC)
- **Parameters:** typed as `schema:PropertyValueSpecification` with `readonlyValue`, `valueRequired`, `defaultValue`, `minValue`/`maxValue`, `inDefinedTermSet`, `ada:fieldScope` (method/session/element). Step-level parameters use `schema:additionalProperty` (the `MethodParameter` shape); the old `StepParameter` $def and step-level `ada:methodParameters` were removed. TAPP-wide parameters are at top level.
- **Enumerations:** allowed-value lists are expressed via `schema:inDefinedTermSet`. Four shapes accepted: URI string, `{@id}` reference, `LabeledLink`, or an inline `{@type: schema:DefinedTermSet, schema:hasDefinedTerm: [{schema:DefinedTerm, schema:termCode}, ...]}`. The legacy `ada:enumeration` array property has been removed.
- **Analyte template:** `ada:targetSpeciesTemplate` with `PropertyValueSpecification`-typed columns and default analyte rows
- **Vocabularies:** Bioschemas (`bios:LabProtocol`, `bios:LabProcess`), Wikidata kind terms, DQV (`dqv:hasQualityMeasurement`), schema.org `DefinedTermSet`/`DefinedTerm`
- **Examples:** sibling `exampletappDefinition-<variant>.json` files: concord-glass-v1-0-6 (EPMA glass), nmnh-spinel-oxybar-v1 (EPMA spinel oxybarometry), uoc-laicpms-glass-v1 (LA-ICP-MS glass trace elements)
- **Used by / how a record names it:** an analysis event links the TAPP it followed with `schema:actionProcess {"@id": "ex:<tapp>-P0"}`, or with `schema:isBasedOn` on its own inline workflow HowTo (2026-11-11; before that, the `prov:used` wrapper `{"ada:tappDefinition": {...}}`). Generated `profile/` examples emit the reference form (`build_profile._name_procedure`). Inline TAPPs are no longer accepted. See the README section "How a record names the TAPP it followed".
- **Form integration:** Tab 3 of ada_metadata_forms consumes TAPP definitions from the registry

## TAPP / detail / profile pipeline (unified generator)

> **Read [docs/TAPP-schema-generation-workflow.md](docs/TAPP-schema-generation-workflow.md) first.** It is the current, authoritative end-to-end description of the pipeline (workbook → schema-path sidecar → BBs → resolved schemas → examples), with a flowchart and sections for the workbook author, the pipeline maintainer, and the form builder. The notes below cover implementation detail and the tier-matrix route that predates it.
>
> The current path for a new or regenerated TAPP is **schema-path driven**: `bootstrap_schemapaths.py` seeds `docs/<workbook>.schemapaths.csv` (the source of truth — one row per Metadata Item → canonical schema path, with a `Source` column of `authored`/`inferred`/`keyed`/`module`/`flagged`), then `build_tapp.py` emits the registry catalogs and `build_pathdriven.py` emits `tapp/` and `detail/` from the sidecar. `schemapath_io.py` reads/writes the CSV, `normalize_schema_paths.py` canonicalises selector names, and the grammar is in `docs/SCHEMA_PATH_GRAMMAR.md`. `docs/README.md` covers the sidecar format, the five `Source` values, and the maintenance tools (`bootstrap_schemapaths` / `migrate_sidecar` / `fill_flagged` / `refresh_keyby` / `simplify_sidecars`, previewed read-only by `intake_delivery`).

`tools/build_tapp.py <tapp_name>` is the **single generator** for all 61 TAPPs registered in `TAPP_CONFIGS` (`epmaTAPP`, `semTAPP`, `labxctTAPP`, the six `la*` and three `solution*` techniques, …; `geochronTAPP` and `laicpmsTAPP` were retired 2026-08-21 after being refactored upstream into the `*_UPb_*` techniques) — TAPP schema + shared catalogs (`targetSpeciesColumns`/`monitoredPropertyColumns`/`reportedPropertyColumns`/`parameterTemplates`/`parameterValues`) + vocab + detail BB + per-publication examples. Routing follows the **canonical Protocol-Level × Analysis-Level matrix** (`docs/TierImplementationPatterns.xlsx`): Basic protocol → required top-level `ada:` property (`…Default` if editable at analysis); Advanced protocol → `schema:additionalProperty[]` `PropertyValueSpecification` (`…Default` + `readonlyValue:false` when dual-homed, bare + `readonly:true` if Read-Only); Analysis Basic → required detail property; Analysis Editable/Advanced → optional detail `PropertyValue`; Read-Only/N-A → absent from detail.

> **One deliberate exception to "Read-Only → absent from detail"**: `Analytical Mode` is placed on
> BOTH sides — `$MethodDefinition.ada:analyticalMode[]` and, since `7b0488060e`,
> `$Dataset.ada:analyticalMode[]` (both rows in `docs/modules/Module_Core.schemapaths.csv`). The
> procedure declares the modes it PERMITS; the dataset declares the mode(s) actually USED, and
> that is the only place a JSON Schema conditional can read it, because a record references its
> procedure as a bare `{@id, @type}`. It stays OPTIONAL on the dataset side, which the matrix
> gives for free (`require = (A == "Basic")` and the Analysis tier is `Read-Only`). Nothing keys
> off it yet and no ADA record carries a mode — read `docs/ANALYTICAL_MODE.md`
> before writing a mode-keyed conditional.
>
> **A related defect in this matrix's implementation is real and unfixed.** A path ending in a
> bare `[]` never records its requiredness: `schema_path_emitter.insert()`'s terminal-array
> branch returns without it, and `build_module_bb.py:207` excludes `is_array` to mirror that
> condition, inheriting the omission. 9 fields, 178 declarations, 0 requirements, all at a
> `Basic` tier. `build_module_bb` also ASSIGNS its required list over `to_schema()`'s instead of
> merging. A fix was reverted — `docs/SILENT_SUCCESS.md` #13 — after it destroyed 257,052
> constraints with every example gate green. Redo it one defect at a time with the census as the
> primary gate. Add a new TAPP by registering its knobs in `TAPP_CONFIGS`.

`tools/_tapp_lib.py` is now the **emitter/example library** (no longer a standalone router): `build_tapp.py` calls its `parameter_obj` / `additional_property_obj` / `analyte_column_obj` / `vocab_obj` emitters, `build_haspart_constraint`, the registry writers, `build_schema_yaml`, and the rich `example_for_pub` (now matrix-routed via a `route_map`). Its old impl-tag-kind routing (`_classify_rows`) is retired for current TAPPs.

- **epmaTAPP** is the evolved-past prototype, **aligned to the matrix and folded into `build_tapp.py`** (2026-06). Its `schema path` column resolves the special roles (`$.ada:targetSpeciesTemplate.ada:targetSpeciesColumns…` → generated analyte column; `…ada:defaultTargetSpecies` → analyte identifier; `$.schema:description` → protocol description; `$MethodDefinition.*` non-`ada:` → inherited base field / instrument), tier columns drive home/cardinality, and impl-notes carry the base name + dtype/enum. `build_tapp.py` **generates** epma's targetSpeciesColumns from the workbook (reusing `_tapp_lib.analyte_column_obj` — the function name keeps the upstream spelling), keeps the authored `detailEPMA` `allOf[0]` (`ada:spectrometersUsed`/`ada:signalUsed`/componentType) and only regenerates its `allOf[1]` `additionalProperty` constraint, and preserves param `enum`→vocab refs.
- Source workbook: `docs/TAPP_EPMA_filled-noInterp.xlsx` (annotated; guidance columns + impl-notes). `read_rows()` (`_detect_columns`) resolves columns by header name, handling both the epma layout (no `Literature Assessment` separator) and the newer Ruolin workbooks.

```
build_tapp.py            <tapp_name>                  # → TAPP BB + catalogs + vocab + detail + examples (epma/laicpms/labxct)
build_pathdriven.py      <tapp_name>                  # → techniqueProfile/geochemProfile/<TECH>/{tapp,detail}/ from the schema-path sidecar
build_profile.py         <tapp_name>                  # → techniqueProfile/geochemProfile/<TECH>/profile/
build_tapp_examples.py   <tapp_name>                  # → one example<TAPP>-<Pub>.json per publication column
build_adaEPMA_examples.py [--pub P0]…                 # → EPMA profile-level dataset examples (epma only)
build_dataset_template.py <tapp-instance.json> [out]  # → xlsx columns from targetSpeciesColumns, rows from defaultTargetSpecies
```

**`build_tapp_examples.py` is not a second example generator.** It reads the workbook's
publication columns (everything after `Literature Assessment`) for CONTENT and calls
`schema_path_example_emitter.build_example(tapp, values=...)` — the same emitter that writes the
`-P0` files — for PLACEMENT, then layers publication-specific population (collector config,
reported properties, nested enum conformance) on top. What makes it easy to get wrong is that
`build_pathdriven` does NOT rebuild its output, so a sidecar edit silently leaves the publication
examples on their old placement. Moving `Detection Limit` off `targetSpeciesColumns[]` produced 125
validation failures that regeneration alone cleared — no code was wrong, the artifacts were stale.

The legacy `build_TAPP_from_spreadsheet.py` / `build_detail_BB.py` drivers now **delegate to `build_tapp.py` for `epmaTAPP`** (matrix routing); they remain only for hypothetical impl-tag-style TAPPs. Templates + user-facing guide live in `docs/`:
- `docs/TAPP_EPMA_filled-noInterp.xlsx` — annotated canonical EPMA workbook.
- `docs/TierImplementationPatterns.xlsx` — the canonical tier matrix (authoritative routing rules).
- `docs/TAPP_TEMPLATE_GUIDE.md` — worksheet structure (column-by-column, schema-path role conventions, tier-matrix routing, hasPart additionalType pattern, vocab handling). *(Partially stale re: the retired impl-tag readOnly routing.)*

### Catalog routing rules

For each `parameter:<name>` impl-notes tag:
- `readOnly:true`  → a named `$def` in `registry/parameterTemplates/schema.yaml` (PropertyValueSpecification template), referenced by URI fragment (`…/parameterTemplates/schema.yaml#/$defs/<name>`) from the TAPP's `schema:additionalProperty`.
- `readOnly:false` → a named `$def` in `registry/parameterValues/schema.yaml` (PropertyValue instance shape with `@id == $id == schema:propertyID == ada:parameter/<TAPP>/<name>`), referenced by URI fragment from `techniqueProfile/geochemProfile/<TECH>/detail/schema.yaml`'s inline `schema:additionalProperty` `anyOf` (the detail block now folds this constraint into its `allOf` directly — the old per-detail `parametersConstraint.yaml` file is gone).

For each `analyteColumn:<name>` impl-notes tag (the tag keeps its upstream spelling; only the schema and registry names were renamed in 2026-09) → a named `$def` in `registry/targetSpeciesColumns/schema.yaml`, referenced by URI fragment (`…/targetSpeciesColumns/schema.yaml#/$defs/<name>`) from the TAPP's `ada:targetSpeciesTemplate.ada:targetSpeciesColumns` `anyOf`. For each unique enum row → `registry/vocab/<name>.json` (vocab stays a plain catalog, referenced by JSON-LD `@id`, not `$ref`).

The parser fix on 2026-04-28 (`parse_impl()` → `tag_records`) extracts per-tag `readOnly` so a row carrying both a `property:` (readOnly:true) and a `parameter:` (readOnly:false) tag routes each correctly.

### Heuristic analyte-axis inference (publication migration helper)

`tools/interpret_pub_analytes.py` is a one-shot helper for migrating publication columns whose analyte axis isn't explicitly populated. It walks each pub column and tries to recover the analyte list from the cells that DO have signal:

- **Row 59 (Primary Calibration Standard Name)** — entries like `"Anorthite (Si Kα, Al Kα, Ca Kα); Albite (Na Kα); ..."` parsed for `(element, x-ray line, standard)` tuples.
- **Row 64 (Typical Detection Limit)** — both `"Compound: value"` and `"<value> for X, Y, Z"` shapes; oxide compounds (`SiO2`, `Cr2O3`, `FeO`) have the element extracted. Output preserves the full text segment per element (`"SiO2: 0.02 wt%"`, `"<0.03 wt% for TiO2"`) rather than reducing to bare numeric values.
- **Row 48 (Halogen Correction on Oxygen)** — `F`, `Cl`, `OH`, `CO2`, `S`, `H2O` mentions are treated as additional analytes.
- **Row 32 (Target Element)** — explicit pipe- or comma-delimited list takes precedence over inference when present.

Two modes:

- **Default (preview)** — writes `docs/TAPP_EPMA_filled-interp.xlsx` (side workbook with each `<pub>-interp` column inserted right after its source pub) and paired `build/interp-review/example<epmaTAPP|detailEPMA>-<pub>-interp.json` review files. Source xlsx not touched.
- **`--apply` (migrate)** — additionally writes the inferred pipe-delim values back into rows 32 / 40 / 59 / 64 of each pub column in the source xlsx. Source must be closed in Excel. After migration, the regular pipeline (`build_TAPP_from_spreadsheet.py` etc.) reproduces the same rich examples directly from the source — the interp loop is no longer required for migrated pubs.

Pubs with no extractable signal (calibration text like "natural and synthetic materials") are skipped under either mode — fill in their Target Element row in the source xlsx manually before re-running the pipeline.

### Reuse-detection (`share_or_write_catalog`)

All catalog writes go through `share_or_write_catalog(path, data)` in `_tapp_lib.py`:
- File doesn't exist → write.
- Exists with `$id` containing `/<TAPP_NAME>/` → owned by this TAPP, overwrite freely (handles spreadsheet edits in the owner).
- Exists, foreign-owned (`$id` contains another TAPP name) → match content exactly to share, otherwise raise `ValueError` with rename-or-reconcile guidance.

This is why a future `xrdTAPP` regen can `$ref` epmaTAPP-originated catalog entries that match its definitions but cannot silently overwrite them with different content.

## epmaTAPP — first concrete TAPP profile (EPMA)

`_sources/techniqueProfile/geochemProfile/EPMA/tapp/` extends `tappDefinition` (via `allOf`) with EPMA-specific top-level properties (`ada:beamMode`, `ada:beamDiameterDefault`, `ada:beamCurrentDefault`, `ada:matrixCorrectionMethod`, `ada:acceleratingVoltageDefault`) plus constraints on `schema:additionalProperty[]` and `ada:targetSpeciesTemplate.ada:targetSpeciesColumns[]` that reference the shared catalogs at `_sources/registry/`.

- **Spec source:** `docs/TAPP_EPMA_filled.xlsx`, sheet `TAPP`. Layout is A–F (item / desc / basic / dtype / example / Last update), G–J (Level / CDIF path / matchComment / impl notes), K..AA (pub columns P0..P10plag — extensible to the right). Each row's `implementation notes` column (column J) tags it as `property:`, `parameter:`, `analyteColumn:` (or combinations) and carries `readOnly`, `dataType`, optional `enum {...}`. Per-tag fields are scoped to the chunk of impl-notes between consecutive tags.
- **Generated by:** `tools/build_TAPP_from_spreadsheet.py` (TAPP side) + `tools/build_detail_BB.py` (detail side). Both read the same xlsx; the routing rule above splits parameters between epmaTAPP and detailEPMA.
- **Currently emits:** 26 targetSpeciesColumns, 6 readOnly:true parameterTemplates, 4 readOnly:false parameterValues `$defs`, 12 vocabularies, the epmaTAPP `schema.yaml`, the detailEPMA `schema:additionalProperty` constraint (inline in `detailEPMA/schema.yaml`), 17 paired `exampleepmaTAPP-P{N}.json` + `exampledetailEPMA-P{N}.json` instances, plus the comprehensive source-derived `exampleepmaTAPP-all.json` + `exampledetailEPMA-all.json`. `tools/build_adaEPMA_examples.py` adds 17 paired `exampleadaEPMA-P{N}.json` profile-level Datasets (Phase D — see below).
- **Validation rule for per-pub examples:** when a publication's value for an enum-constrained property doesn't exactly match an enum entry, the generator skips that property in the example rather than emitting invalid data. For numeric `schema:value` fields, `additional_property_obj` uses `anyOf [<typed>, string]` so qualified publication-style values like `"0 (focused)"` validate alongside clean numbers.
- **Authoring gotchas:** `schema:inDefinedTermSet` is `{"@id": "..."}` (object), not a plain string; `schema:instrument.schema:identifier` is an array (per CDIF instrument BB); `schema:hasPart` items must contain `schema:Thing` in `@type`; `schema:location.schema:additionalType` must contain `nxs:BaseClass/NXsource`; `geosparql:asWKT` is `{@type:[geosparql:wktLiteral], @value:...}` and `geosparql:crs` is `{@id:...}`; `dqv:isMeasurementOf` is required on every quality measurement; `schema:relatedLink` items are `schema:CreativeWork`, not LinkRoles.

## detailEPMA — paired per-dataset detail block

`_sources/techniqueProfile/geochemProfile/EPMA/detail/` carries per-dataset values that complement an epmaTAPP TAPP definition. Schema is source, never regenerated (`ada:componentType` enum, `schema:measurementTechnique` requires an `@id` reference to a registered TAPP) plus an inline `schema:additionalProperty` constraint in its `allOf` whose `anyOf` branches `$ref` the `parameterValues` registry `$defs` (e.g. `../../../registry/parameterValues/schema.yaml#/$defs/acceleratingVoltage`). The separate `parametersConstraint.yaml` file was deleted.

- **Generated artifacts:** paired `exampledetailEPMA-P{N}.json` instances (one per pub), plus the structured `resolvedSchema.json` via `tools/resolve_schema.py`.
- **Hand-authored bits:** `schema.yaml`'s `ada:componentType` enum is user-maintained. The build_detail_BB.py scaffolder writes a stub on first run (when no `schema.yaml` exists yet) with placeholder `ada:TODO_ComponentType` consts.
- **measurementTechnique is `@id`-only.** A 2026-04-29 change dropped the inline epmaTAPP-as-anyOf alternative — it inflated the resolved schema to 931 KB by inlining the entire TAPP. After the change it is <12 KB. Trade-off: detailEPMA records cannot self-contain a TAPP definition; consumers must resolve the TAPP by URI.

## Phase D (analytes → variableMeasured) — implemented

For each pub with paired (epmaTAPP, detailEPMA) examples on disk, `tools/build_adaEPMA_examples.py` emits a profile-level `exampleadaEPMA-P{N}.json` whose `schema:variableMeasured[]` is derived from the epmaTAPP's `ada:targetSpeciesTemplate.ada:defaultTargetSpecies[]`. Each defaultAnalyte becomes one `schema:PropertyValue + cdi:InstanceVariable` with per-analyte protocol detail (x-ray emission line, peak/background counting times, primary calibration standard) folded into `schema:description`. The detailEPMA fields land on a single tabular `schema:hasPart` that references the TAPP via `schema:measurementTechnique.@id`. Helper functions live in `_tapp_lib.py` (`variable_measured_from_default_analytes`, `profile_example_for_pub`, `build_profile_examples`) so any future TAPP can reuse the same pattern.

The same mapping is implemented on the consumer side in `ada_metadata_forms/core/services/tapp_service.py` (`variables_from_analyte_template`), generalised beyond EPMA: it resolves the analyte-identifier column rather than assuming a fixed key, and folds every other column of the row into `schema:description` using the column labels. If the analyte→variable mapping changes here, that is the counterpart to update.

## Common tasks

**Add a new TAPP-driven technique profile** — see docs/TAPP-schema-generation-workflow.md for the full walkthrough:
```bash
# 1. Author docs/<Technique>_TAPP_v#.xlsx (worksheet: TAPP).
#    See docs/TAPP_TEMPLATE_GUIDE.md for column conventions.
# 2. Seed the schema-path sidecar, then resolve any FLAGGED rows by hand
#    (blank Schema Path = the generator could not place the row):
python tools/bootstrap_schemapaths.py docs/<Technique>_TAPP_v#.xlsx
# 3. Registry catalogs + vocab:
python tools/build_tapp.py <tapp_name>
# 4. tapp/ and detail/ schemas from the sidecar:
python tools/build_pathdriven.py <tapp_name>
# 5. Edit _sources/techniqueProfile/geochemProfile/<TECH>/detail/schema.yaml — fill in the
#    technique-specific ada:componentType enum (placeholder is "ada:TODO_ComponentType").
# 6. profile/ schema:
python tools/build_profile.py <tapp_name>
# 7. Publication-derived examples (NOT rebuilt by build_pathdriven — skipping this leaves the
#    examples on their previous placement while the schema moves under them):
python tools/build_tapp_examples.py <tapp_name>
# 8. Validate everything:
python tools/resolve_schema.py --all
python tools/validate_examples.py
```

**Re-run after editing a workbook:**
```bash
python tools/bootstrap_schemapaths.py docs/<Technique>_TAPP_v#.xlsx  # authored rows preserved
python tools/build_tapp.py         <tapp_name>
python tools/build_pathdriven.py   <tapp_name>
python tools/build_profile.py      <tapp_name>
python tools/build_tapp_examples.py <tapp_name>
python tools/resolve_schema.py --all
python tools/validate_examples.py
```

**Generate a dataset-entry xlsx from a TAPP instance:**
```bash
python tools/build_dataset_template.py _sources/techniqueProfile/geochemProfile/EPMA/tapp/exampleepmaTAPP-P0.json
# writes <input>-dataset-template.xlsx with one row per default analyte
```

**Add a new generic technique profile (no TAPP, profile-ada only):**
```bash
# Edit PROFILES dict in tools/generate_profiles.py, then:
python tools/generate_profiles.py adaNewTechnique
python tools/regenerate_schema_json.py
python tools/resolve_schema.py adaNewTechnique
```

**Audit all building blocks:**
```bash
python tools/audit_building_blocks.py _sources/
python tools/audit_shacl_coverage.py --verbose
python tools/validate_examples.py
```

**Check schema consistency after edits:**
```bash
python tools/compare_schemas.py
python tools/resolve_schema.py --all
```

**Run the viewer locally:**
```bash
python tools/cors_server.py 8090 build/
```
