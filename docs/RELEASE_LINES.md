# Release lines: what `main` and `release/1.1` are, and what they pin

**The arrangement, decided by Stephen 2026-11-28, mirroring mBB's own:**

    main           the bleeding edge, targeting CDIF 2.0 conformance
    release/1.1    the 1.1 LINE, a branch, with the `profiles-1.1` tag cut from its head

mBB has the same shape: `origin/main` declares `cdif/*/2.0` on every profile, and the
`profiles-v1.1` tag declares `cdif/*/1.1`.

**mBB runs TWO PARALLEL SNAPSHOT LINES, and the date in a snapshot's name is not the date it
was cut.** Read the declared version, never the name:

    profiles-v1.1                       2026-09-08   core/1.1   the release tag
    snapshot-2026-11-16                 2026-11-16   core/1.1
    snapshot-2026-11-16a                2026-11-23   core/1.1
    snapshot-2026-11-16b                2026-11-24   core/1.1   <- gBB's 1.1 pin
    snapshot-2026-11-23                 2026-11-21   core/2.0
    snapshot-2026-11-23b                2026-11-23   core/2.0
    snapshot-2026-11-24                 2026-11-24   core/2.0
    snapshot-2026-12-08                 2026-12-08   core/2.0
    snapshot-2026-12-15                 2026-12-15   core/2.0
    snapshot-2026-12-16                 2026-12-16   core/2.0   <- gBB main's pin
    origin/main                         2026-12-16   core/2.0

So the `-16*` series is mBB's 1.1 maintenance line and the `-23*`/`-24` series is its 2.0
line, and the two interleave by date: `snapshot-2026-11-23` was cut on the 21st, BEFORE
`-16a` and `-16b`. Picking a pin by sorting names, or by `creatordate`, selects the wrong
conformance version. Grep the version out of the candidate:
`git grep -hoE 'w3id\.org/cdif/core/[0-9.]+' <tag> -- '_sources/**/schema.yaml' | sort -u`.

**READ THE DECLARED VERSION PER PROFILE, not just `core`.** `core/2.0` held across
`snapshot-2026-11-24` -> `snapshot-2026-12-08`, which made the bump look like maintenance, and it
was not: `cdifProvenance` moved its conformance `const` from `provenance/2.0` to `provenance/1.0`
and `cdifAccess` did the same (both deliberate -- a profile new at this release starts at 1.0
rather than mirroring core), while `cdifDataStructure` kept declaring `data_structure/2.0` and
still removed `$defs/DataStructure` and renamed its whole property set. So an UNCHANGED declared
version is not evidence a bump is safe; it only means the version carries no signal. Diff the
content. The grep that answers it per profile:
`git grep -hoE 'w3id\.org/cdif/[a-z_]+/[0-9.]+' <tag> -- '_sources/**/schema.yaml' | sort -u`.

**`snapshot-2026-12-08` -> `snapshot-2026-12-15` is the LIMIT CASE of that rule: all ELEVEN
declared versions are byte-identical across the two tags, and the content still changed in five
ways that each fail validation outright.** Run the grep above against both tags and the outputs
are indistinguishable, so there is no version to read -- yet `cdi:` was rebound from
DDI-CDI/1.0/RDF/ to /1.1/RDF/ (a `const` in cdifCore, so a record left on 1.0 fails the context
pin AND goes unselected by every class-targeted shape); `cdif:name` was retired for `schema:name`
as ONE PLAIN STRING on five component and variable types; `cdif:isDefinedByVariable` was rolled
BACK to `cdif:isDefinedByRepresentedVariable`, undoing the rename gBB had adopted one pin earlier
(#342) -- so a rename can reverse, and "we already migrated that" is not a reason to skip it;
and `dqv:value` stopped accepting a number. The previous entry in this rule at least had SOME
version movement to notice. This one has none at all.

**gBB WAS DELIBERATELY RED AGAINST `snapshot-2026-12-15` ON ONE PROPERTY, AND WAITING WAS THE
FIX.** That pin also made `dqv:isMeasurementOf` an array (`type: array`, `minItems: 1`,
`required`). It was an UPSTREAM ERROR, confirmed by its author on 2026-12-15: a quality
measurement is of ONE quality measure, which is what pairs it with the single `dqv:value`. gBB
held the single value across three gates -- `validate_examples` at 617/658, `validate_counterexamples`
at 27 of 45 (every one a base example blocked before its mutation, so no constraint had stopped
biting) and `audit_building_blocks` with zero distinct non-`isMeasurementOf` messages -- rather than
churn 542 occurrences across 129 example files into a shape already known to be wrong and then
churn them back. `snapshot-2026-12-16` restored the single value and the hold ended in a pin move.

Two things that held through it are worth keeping:

- `docs/audit_baseline.json` was NOT accepted while red. Writing a known-temporary failure into a
  baseline makes the next reader remove it again, and in the window between, the baseline asserts
  something nobody believes.
- `schema_path_emitter.ARRAY_VALUED` does NOT list the key. The one-line addition there was the
  obvious mechanical fix, it was briefly made, and the comment in that file exists to stop the
  next reader re-making it.

The general rule this instance sharpens: **a vendored schema is evidence of what upstream currently
SAYS, not of what the model MEANS.** When the two disagree, the corpus follows the model and waits
for the schema to catch up -- the same ordering as "the corpus moves first, then the schema", read
from the other end. Migrating to a known-wrong shape to turn a gate green is the failure mode, not
the fix.

**`snapshot-2026-12-15` -> `snapshot-2026-12-16` is the THIRD CONSECUTIVE BUMP WITH NO VERSION
MOVEMENT, and it reads as a documentation release while carrying real tightenings.** All six
declared profile versions are byte-identical again. 74 of the 86 vendored files changed, which
looks alarming, and most of it IS prose: upstream swept dated change-history notes ("until
2026-12-14", "review G6") out of its descriptions and reworded them as timeless statements. The
way to tell the difference is to parse both revisions and compare them with `description`, `title`
and `$comment` STRIPPED -- 27 of the 47 vendored `schema.yaml` are then byte-identical and 20 are
not. Do that before reading 1,884 diff lines by hand; a line-count diff cannot separate a reworded
sentence from a new `required` entry.

What the 20 actually carry, in two themes plus three one-offs:

- **`@type` became `required` in nine places**, including two class ROOTS that gBB emits
  everywhere: `schemaorgProperties/additionalProperty` (now `[@type, schema:name, schema:value]`)
  and `cdifDataType/cdifPhysicalMapping`. Also `actionResult`, `monetaryGrant`, the
  `includedInDataCatalog` node, the codelist identifier branch, `action`'s `schema:object`,
  `schema:target` and `schema:query-input` items, and the manifest's and dataDownload's
  `schema:height`/`schema:width`.
- **Every url-ish property gained an absolute-IRI `pattern`** (`^[a-zA-Z][a-zA-Z0-9+.-]*:[^\s]*$`
  -- a scheme, a colon, no whitespace) at fourteen nodes: `schema:url` on cdifCore, identifier,
  instrument, codelist, the three `cdifProvActivity` plan types, `person`'s contactPoint and
  `linkRole`'s target; `schema:contentUrl` on dataDownload and the manifest's resourcePartItem;
  plus `dcterms:relation`, `time:hasTRS` and `variableMeasured`'s url. A relative path or a bare
  placeholder in any of those now fails.
- **`labeledLink` was restructured**: `@type` went from an `anyOf` over `schema:CreativeWork` or
  `dcat:Relationship` to `contains: schema:CreativeWork`, and `schema:url` moved out of a
  conditional into unconditional `required`. A `dcat:Relationship`-only link is now rejected.
- Two RELAXATIONS, which a bump narrative that only looks for tightenings will miss:
  `schema:name` `minLength` on instruments and instrument components went 3 -> 1, and
  `organization`'s ten-member `@type` enum was removed outright.
- `person`'s `schema:affiliation` now also accepts an array.

**`snapshot-2026-11-16b` is therefore the NEWEST 1.1-conformance snapshot**, which is what
makes it the right pin for gBB's 1.1 line. The compromise this file documents is narrow —
a 1.1-lineage *snapshot* rather than the 1.1 *release tag* — and it is NOT a conformance
mismatch. (Said otherwise in conversation once, from the fact that `-16b` is reachable from
mBB main: reachability is not lineage, and mBB maintains 1.1 on a separate line.)

**`release/1.1` is main pinned at `snapshot-2026-11-16b`, NOT at mBB's `profiles-v1.1`
release tag.** That is a knowing compromise, not an oversight, and the rest of this file is
why. Read it before changing a vendored pin, moving the `profiles-1.1` tag, or proposing
release parity again.

## Two mechanisms, and conflating them wastes a day

**`w3id.org/cdif/.../1.1` is NOT a schema URL.** It 200s to
`CDIFCoreImplementationGuide.html`. It is a conformance-class identifier pointing at
documentation. No gBB `$ref` uses it, and no gBB tag affects it.

**What gBB validates against is an mBB git tag, named literally in each `$ref`:**
`raw.githubusercontent.com/.../metadataBuildingBlocks/refs/tags/<tag>/_sources/...`. Zero
gBB `$ref`s use w3id.

**What the gBB profile URIs resolve to is a gBB tag, with content negotiation:**

    w3id.org/geochem/metadata/profiles/1.1/adaEPMA
      Accept: application/json  ->  raw.../refs/tags/profiles-1.1/.../EPMA/profile/resolvedSchema.json
      Accept: text/html         ->  github.com/.../tree/profiles-1.1/.../EPMA/profile

The redirect names `profiles-1.1` LITERALLY. A tag called `v1.1.2` would not be reached;
publishing newer content at those URIs means moving that tag, or editing the redirect in
`smrgeoinfo/w3id.org`.

## Why release parity is unreachable

Measured 2026-11-28 on a scratch `release/1.1`. The three measured rows each had the refs
repinned, the old vendored trees **deleted first** (a relative `$ref` inside `vendor/remote/`
is read off disk and never re-fetched, so a refresh alone keeps stale content), and the locks
reduced to one revision.

| `release/1.1` option | JSON Schema | SHACL |
|---|---|---|
| main, pinned `snapshot-2026-11-16b` — **chosen** | **658/658 pass** | **0 violations** |
| main, pinned `profiles-v1.1` | 658/658 pass | **129 violations** |
| rolled back 1 step (11 Nov), pinned `profiles-v1.1` | **590/658, 68 FAIL** | n/a |
| rolled back 2 steps (22 Oct), pinned `profiles-v1.1` | not measured | `prov:used` rule satisfied |

The third row's SHACL is not comparable: that vintage has no `vendor/shapes/` tree at all,
so its pass runs on local shapes only, against 39 vendored shape files in the other two. The
fourth was not run because what rules it out is cost rather than validity — 136 commits
behind main, and it publishes a shape no ADA record carries. See the rollback section.

### The release does not break gBB's JSON Schema

658/658 pass against `profiles-v1.1`. `resolve_schema --all --refresh-remote` exits 0 with
**zero refusals**, and all 19 referenced CDIF paths are present at the tag. So the barrier is
not structural.

### The cost is 129 SHACL violations, and 111 are one rule

    111  A cdifProvActivity must specify at least one resource that was used (prov:used)
     ~16  sh:minCount on workflow-step nodes
      2  the "No" term-label findings that #319 cleared

The release REQUIRES `prov:used`. `-16b` does not, because the activity-used-resources
change (2026-11-11) replaced it with `schema:instrument` + `schema:actionProcess`, which is
what gBB migrated to:

    current main    prov:used in   0 of 658 examples, schema:instrument in 488
    pre-migration   prov:used in 316,                 schema:instrument in 440

Baselining 111 violations against the release's own requirement is not defensible.

### Rolling gBB back: one step is not enough, and two steps costs too much

gBB's `prov:used` shape changed **four** times after the release, not once:

    ce70c9ebfb  2026-10-22  #190  role-keyed {"ada:tappDefinition": {...}} wrapper
    ec7377b934  2026-10-22  #192  close off the superseded inline spelling
    1cba177ec9  2026-10-24  #210  close off the superseded reference form
    eaed3f4b90  2026-11-11        the activity-used-resources migration

**One step back (`4318e0754d`, the migration's parent) fails: 68 JSON Schema errors**, all
one class —

    prov:wasGeneratedBy/0/prov:used/1: {'ada:tappDefinition': {'@id': 'ex:xrdTAPP-P0'}} is not valid

— because that state emits #190's role-keyed wrapper and `profiles-v1.1` (2026-09-08)
predates it.

**Two steps back (`ce70c9ebfb^`, 2026-10-22) would clear the rule that blocks the pin**, and
this file said otherwise until it was measured. Counting examples that carry
`prov:wasGeneratedBy` but no `prov:used` — the actual SHACL violation set, not the raw
`prov:used` count:

    ce70c9ebfb^  (2 steps back)  173 activities,   0 missing prov:used
    4318e0754d   (1 step back)   396 activities,  80 missing
    current main                 396 activities, 396 missing

So the release's `prov:used` requirement was satisfiable in gBB, at 22 October. An earlier
draft of this file claimed parity would need "roughly September gBB" and that the requirement
was never met; both were reasoned rather than measured, and both were wrong. The raw
`prov:used` file count goes DOWN as you roll back (173 at two steps against 316 at one),
which is what made the wrong reading look supported — it falls because the corpus was smaller
and more procedure-side then, not because coverage was worse.

**What rules two steps out is cost, in three parts.**

**136 commits behind main**, against 62 for one step. What the 1.1 line would lose includes
the entire SHACL layer it was built to serve — #310 (vendor CDIF's shapes), #305 (make the
SHACL layer gate), #303 (make the target check tell the truth), #301 (retire the `prov:used`
spelling from the two shapes that still demanded it) — plus #297 (the standards table), #321
(the tapp `b6af32d` tier split), and both pin bumps.

**The 1.1 line stops being "main pinned" and becomes a permanent fork.** At 22 October it
cannot take main's later work by cherry-pick, for the reason in "Structural rules" below, so
every subsequent fix would have to be authored twice.

**And it moves AWAY from the live ADA corpus, which is what the published URIs exist to
serve.** ADA's stores (ada2, ada_subjects, method_registry) carry #190's role-keyed form; the
pre-#190 `{@id, @type: [… ada:TAPPDefinition]}` member **read zero in both stores**, which is
why #190 replaced it. So two steps back would publish schemas at
`profiles/1.1/*` for a shape no ADA record has ever carried, while one step back — the shape
they do carry — is the one the release rejects outright. That is the squeeze, and no rollback
depth escapes it.

So `-16b` is the oldest pin carrying the provenance model gBB uses, and "1.1" for gBB means
the 1.1 **line**.

Not measured: whether `ce70c9ebfb^` passes JSON Schema against `profiles-v1.1`. The pre-#190
form is a plain `{@id, @type}` reference, which CDIF core accepts, so it probably does — but
it is reasoning, not a number, and the decision does not turn on it. Measure it before
quoting it.

## The only route to actual release parity

A `profiles-v1.1.x` cut from an mBB 1.1 branch that includes the **activity-used-resources
change**, not only the term-label floor. mBB's existing `patch-1.1.2` (`369f5162b3`, from
`profiles-v1.1`) carries the label floor alone and is unreleased. That is a much larger ask,
and it is Stephen's and mBB's call. Recorded so that whoever weighs what goes into a 1.1
patch knows what gBB would need from it.

## Two findings about the September gBB state

**It was never pinned to a version.** Its 41 CDIF refs pointed at gh-pages —
`cross-domain-interoperability-framework.github.io/metadataBuildingBlocks/_sources/...` —
with no tag or branch segment, and `vendor/remote/` held 49 files under a `github.io` path.
The vendored COPY was the only thing freezing the version, so `--refresh-remote` at any point
would have swapped content silently with no ref change.

**That URL serves 2.0 today** (`w3id.org/cdif/core/2.0`, checked 2026-11-28). The September
gBB resolved fresh now would pull 2.0 schemas while declaring 1.1. This is why "roll back to
the old state" was never a restore: that state had no pin to restore.

## Structural rules for maintaining the line

**A pin is a TAG, never a branch.** gBB's 1.1 line pins an mBB tag because a pin has to be
immutable, or gBB's content moves without anyone touching gBB. If 1.1 is to receive fixes,
mBB needs tags cut from a branch — `patch-1.1.2` is already a branch from the tag, so that
side is a rename away.

**`release/1.1` cannot take main's fixes by cherry-pick.** Not by policy: the provenance
models are mutually exclusive, so any genuine 1.1 fix has to be authored against the old
model. The branch is still the right shape — somewhere to author such a fix — but it will not
work as "main's fixes flow down".

**DO NOT MOVE A gBB PROFILE TAG OR A w3id REDIRECT WITHOUT STEPHEN'S DIRECT INSTRUCTION.**
Standing instruction, 2026-11-28. This is the one rule in this file that is not a
measurement, and it exists because the paragraph below it reads as an invitation to go and
fix something. It is not one. Publishing is the irreversible half of this system: a moved tag
changes what every already-published URI serves, for everyone, with no version history a
consumer can fall back to. The vendored pin, by contrast, is cheap to bump and has been
bumped routinely (#315, #319). So the pin moves freely and the tag does not move at all
without being asked for.

The consequence to accept, rather than work around: when main's profile URIs go to
`profiles/2.0` and no `profiles/2.0/*` redirect exists, those identifiers do not resolve.
That is tolerable — they are conformance-class identifiers, nothing in this repo validates
against them, the ADA loader derives `conformsTo` from record content, and CDIF's detection
engine reads the `conformance.json` sidecars. It is also exactly the state CDIF's own
`w3id.org/cdif/.../1.1` is in, which serves documentation rather than a schema. Leave it
unresolved and say so; do not publish a tag to make a 404 go away.

**The gBB `profiles-1.1` tag goes stale silently, and that is a reporting duty, not a
licence to move it.** Before this decision it pointed at `9a193061d4` (#308, 2026-11-23) and
vendored `snapshot-2026-11-16`, so the published URIs served content matching neither the mBB
release nor gBB main, and nothing in the repo checks for that. Anyone validating a published
ADA record from its declared URI rather than from a commit pin got pre-#319 schemas. Measure
it, report it, and wait to be told — the staleness binds harder the moment a line is pinned
to a snapshot that will keep being bumped, which is what gBB main's 2.0 line will be.

## Three errors made writing this, all the same mistake

Recorded because the mistake is cheap to repeat: **reporting a count without establishing
what it means.**

**"Parity would need roughly September gBB."** Asserted from the shape history alone — the
release predates #190, so rolling back one step lands between two forms it rejects, therefore
parity needs a rollback past both. The first two clauses are right and the conclusion does
not follow: two steps back is 22 October, and the rule that blocks the pin is satisfied there,
0 of 173 activities missing `prov:used`. Stephen asked "why not roll back 2 steps?" and there
was no measured answer to give. The number that looked like support — raw `prov:used` file
count falling from 316 to 173 as you roll back — was counting the wrong set: it tracks corpus
size, while the violation set is activities lacking the property. Measure the set the rule
targets, not the property's raw frequency.

**"The release is a closed base."** I counted `additionalProperties: false` at
`profiles-v1.1` — 6 in cdifProvActivity, 9 in cdifCore, 2 in cdifProvenance, 7 in instrument
— and predicted that gBB's `ada:` extensions would fail wholesale. All 24 are inline copies
of the `{@id}` reference idiom. `-16b` has 0 only because they were replaced by
`$ref: ../objectReference/schema.yaml`, 10 of them in cdifProvActivity alone. **Nothing in
mBB is closed except the reference pattern.**

**"The DefinedTerm shape split does not affect gBB."** I probed gBB's per-file shape loading,
got 0 violations, and reported the risk as upstream's alone. The probe used
`https://schema.org/` while the shapes declare `@prefix schema: <http://schema.org/>`, so
`sh:targetClass` matched nothing — a false negative from a namespace mismatch. Re-run
correctly, a termCode-only DefinedTerm takes **6 violations** (agentInRole 3, spatialExtent
3). gBB IS stricter than published 1.1 there. It is strictness gBB does not exercise, though:
632 DefinedTerm nodes in the corpus, **0** with neither name nor identifier, **0**
termCode-only — so release parity would cost enforcement that currently catches nothing.
