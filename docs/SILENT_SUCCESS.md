# Silent success: when a system reports success without doing its job

A catalogue of real incidents in this repository, kept because they share one shape and that
shape keeps recurring: **something reported success while not doing the thing it existed to do.**
Not a crash, not a red check — a green one, covering an absence.

Every entry below cost real time to find, and in each case the only thing that found it was asking
*what actually happened* rather than reading the status label. Several were introduced while fixing
the one above them.

The practical rule, stated once: **a pass is evidence that nothing was detected, not evidence that
nothing happened.** Ask what the check would have to observe in order to fail, and whether it was
in a position to observe it.

---

## 1. The validator passes while content disappears

**Reported success:** `validate_examples.py`, 628/628 examples valid.

**Not doing its job:** a schema is a set of *restrictions*. Delete one and the schema becomes more
**permissive**, so every instance that validated before still validates. A bug that loses content
cannot fail a validator pointed at that content.

**Observed twice:**

- `Limit of Quantification (LOQ) Method` was deleted from nine ICP-MS schemas (2026-09-03) by
  running `simplify_sidecars` against module BBs that had not been rebuilt since their sidecars
  changed. Green throughout.
- Calling `build_pathdriven.py <tapp>` directly instead of through `regenerate.py` dropped the
  whole `schema:actionProcess` subtree — **74 JSON paths, −305/+85 lines** — and dropped it
  identically with the sidecar reverted to `HEAD`, which is what proves it was the invocation and
  not the input. `validate_examples` stayed at 614/26 the entire time.

**Rule:** audit a regenerated artifact for **lost JSON paths**, never for a passing count. A count
taken against a technique's own overlay is also not a count of what the technique has — composed
content arrives by `$ref`, so the question has to be asked of `resolvedSchema.json`.

---

## 2. The generator "works" but produces different output every run

**Reported success:** the generators ran clean and the schemas validated.

**Not doing its job:** generated output is supposed to be a function of its source. Two generators
made it a function of the run as well, which silently forecloses every check that regenerates and
compares — including the drift check built on top of them.

- **Python hash randomisation.** `schema_path_example_emitter` selected a collector label with
  `next((m for m in members if m and m in body), None)` over a **set**. Set iteration order varies
  per process, so the same source produced different files on different runs. Fixed by making the
  choice deterministic *and* meaningful — longest match, ties broken by sort order:
  `max(sorted(m for m in members if m and m in body), key=len, default=None)`.
- **Library formatting drift.** `build_tapp` dumped YAML at `width=100`; PyYAML's wrapping
  algorithm changed between versions and reflowed **2764 lines** of
  `registry/parameterTemplates` and `registry/parameterValues` with no semantic change, twice.
  Fixed with `width=4096`, so wrapping cannot vary, and backed by exact version pins in
  `requirements.txt`.

Two earlier instances of the same class, both fixed 2026-09-05: `build_module_bb` stamped
`date.today()` into every module `bblock.json`, and the shared registries recorded which techniques
had been regenerated **last**, because `remove_owned_blocks` + `append_defs` rewrote a technique's
entries at the end of the file.

**Rule:** a generator that varies by run date, process, or invocation order cannot be diffed, which
forecloses any CI check that regenerates and compares. `check-determinism.yml` now regenerates
under two different `PYTHONHASHSEED` values and compares — and it was verified against the known
defect, by checking out the pre-fix file and confirming the check goes red.

> Verifying a determinism fix is itself easy to get wrong. The first attempt stashed a file that
> had already been committed, so it tested the fix against itself. Redone with
> `git checkout <sha>^ -- <file>`.

---

## 3. The safeguard exists but is too slow to be used

**Reported success:** the drift check was present, configured, and passing.

**Not doing its job:** it took **59 minutes**, so in practice it was not waited for, and it could
not be made a required check. A safeguard nobody runs is documentation, not protection.

Two profiling passes, no cleverness:

| | before | after |
|---|---|---|
| `$defs` cycle test | pairwise `_has_ref_to`, **53,402,493** calls | one walk per body (`_refs_in` + `_cyclic_defs`) |
| source file parsing | one profile = 768 loads of 65 distinct files (11.8× redundant; `objectReference/schema.yaml` parsed **135** times) | parsed once, cached on path + `(mtime_ns, size)` |
| EPMA/profile resolve | 27448 ms | **3081 ms** |
| `resolve_schema.py --all` | ~62 min | **5 min 49 s** |
| CI drift job | 59 min 29 s | **3 min 37 s** |

The cache returns a `copy.deepcopy`, because the resolver rewrites refs in place as it inlines; a
shared dict would let one block's resolution mutate what the next one reads — a cache that changes
the answer is worse than no cache.

**Rule:** cheapness is a correctness property for a safeguard, because an expensive check gets
bypassed. Also: **measure before believing a speedup.** A process-pool parallelisation of the same
job was predicted at 3.5× and delivered **1.14×**; it was abandoned, and the cause was never
explained. The two boring fixes were everything.

---

## 4. The merge gate passes things it never checked

**Reported success:** auto-merge merged the pull request.

**Not doing its job:** auto-merge waits only on **required** checks. A red check that is not
required does not delay it at all.

- #31 merged with a failing determinism check, landing a broken workflow on main.
- #32 committed a source change, its manifest and its tool, but not the two generated artifacts —
  so main's drift check was red **for two days**, until #37 regenerated them.

There is a mirror-image trap in the fix. **A required check that never *runs* is not skipped, it is
pending forever**, and the pull request can never merge — including a pull request that would
remove the cause. `check-schema-drift.yml` carried a `paths:` filter, so it was silent on any PR
that touched nothing it matched. The filter had to be removed and *reporting on every PR* observed
first (#38), and only then could the check be required. Order mattered, and getting it backwards
would have deadlocked the repository against itself.

**Rule:** never put a `paths:` filter on a required workflow. A filter is safe only on something
that is not a gate — `deploy-viewer.yml` carries one for exactly that reason.

### The gate that was written to close #63's gap, and then was not required (2026-10-16)

`check-examples.yml` exists because of the gap recorded in §1's family: #63 merged a schema
requiring `ada:procedureAuthorDescription` that none of its three draft instances carried, green,
because no check in the repository validated an example. The workflow was added on 2026-10-08 to
close exactly that. Its own header anticipated the next step — "if this becomes a REQUIRED check"
— and the step was never taken.

Measured on 2026-10-16, `gh api repos/amds-ldeo/geochemBuildingBlocks/branches/main/protection`
returned `required_status_checks.contexts` of exactly three — `Validate and annotate (no pages)`,
`Regenerate twice and compare`, `Regenerate and diff` — and `gh api .../rulesets` returned `[]`,
so branch protection is the only gate and no ruleset adds to it. For eight days an example could
therefore break and auto-merge would merge straight past the red check, which is this section's
failure mode arriving a third time after #31 and #32.

**The ordering rule above was checked before acting, and it held.** `check-examples.yml` has no
`paths:` filter — deliberately, per its own comment — and no job-level `if:` guard at all, so the
`pull_request` event always runs it. Over its last 40 runs: 25 `pull_request` successes, 13 `push`
successes, 2 `push` cancellations on main by its own concurrency group, and **zero skipped**. It
reported on all five most recent pull requests.

It needs **no** equivalent of `validate-branch.yml`'s third guard clause for `bblocks-build`. That
clause exists to carve an exception out of a dedupe guard; with no guard to carve, nothing is
skipped. Confirmed directly rather than inferred: the check-runs on #143's head
(`365704ab2aeca8681fa7a1188bcdc6f46167e730`) list `Validate committed examples :: success`, and
#139 and #137 — both `bblocks-build` PRs — carry it too.

**The context to require is the JOB name, not the workflow name.** This is the trap in this
particular fix, and it is the same deadlock the rule above describes, reached by a different
route. The workflow is named `Check examples validate`; the check GitHub reports is its job,
`Validate committed examples`. All three existing required contexts are likewise job names
(`check-schema-drift.yml` is *named* "Check generated schemas are current" and reports
"Regenerate and diff"). Requiring the workflow name would add a context that no run can ever
report, which is pending forever — including on the pull request that would remove it.

**Rule:** before requiring a check, read its name from a real check-run
(`gh api repos/<owner>/<repo>/commits/<sha>/check-runs --jq '.check_runs[].name'`), never from the
`name:` at the top of the workflow file.

**Resolved the same day.** `Validate committed examples` was added to
`required_status_checks` on 2026-10-16 with the repository owner's explicit approval, taking the
required set from three to four. The PATCH used the `checks` form rather than the legacy
`contexts` array: each existing context is pinned to `app_id: 15368` (GitHub Actions), and a
`contexts`-only write drops that pinning, so any app could then satisfy the check — a quieter
version of this same section's failure, where the gate still reports but no longer attests what
it was built to attest.

The confirmation to insist on is not the API echo but a pull request. #144, which carries this
entry, had all four contexts green afterwards — including the newly required one. That is the
observation that distinguishes "required" from "required and unsatisfiable", and it is the one
the paths-filter incident did not have.

---

## 5. The publishing robot succeeds at everything except publishing

The longest chain, and the one most of it was self-inflicted while fixing #4.

**5a — the push.** Protecting main broke the OGC postprocess, which pushed `build/` straight to
main. It validated fine, reported `committed: true`, and failed on the last step:

```
remote: error: GH006: Protected branch update failed for refs/heads/main.
remote: - 3 of 3 required status checks are expected.
```

(Quoted as observed. The number is the size of the required set, not a constant: it reads
`4 of 4` since §4 added `Validate committed examples` on 2026-10-16. Do not update the quote —
update this note.)

It cannot be exempted. The GitHub Actions app can only be a bypass actor on an **organization**
ruleset; a repository ruleset rejects it outright (`Actor GitHub Actions integration must be part
of the ruleset source or owner organization`) and accepts only deploy-key and repository-role
bypasses. `GITHUB_TOKEN` is neither. Nor can `build/` stop being committed: `deploy-viewer.yml`
reads `build/register.json` and `build/tests/report.json` out of main and publishes the tree
**without regenerating it**.

Resolved by routing the generated output through a pull request like any other change — see the
Continuous integration section of [../README.md](../README.md).

**5b — the checks that never start.** A pull request opened by `GITHUB_TOKEN` triggers **no
workflows**; GitHub blocks this to prevent robots triggering robots. Combined with #4's trap, the
build PR would have reported no checks and sat open forever. Confirmed from history rather than
docs: the `Building blocks postprocessing` commits on main have **no push-triggered run** against
them, only the chained `workflow_run` for deploy-viewer. Hence a fine-grained PAT used solely to
open the PR. It is also why a superseded build PR is **closed and reopened** rather than having its
head advanced — only `pull_request.opened` yields a fresh set of checks.

**5c — the permission that reads as read.** Arming auto-merge needs **Contents: write**, not read:
enabling auto-merge is a merge authorization. Scoped to read, every run failed on exactly that
line, having done everything else correctly.

**5d — the deploy that skipped the event it was added for.** A `push` trigger on `build/**` was
added to `deploy-viewer.yml` so Pages would stop lagging a change behind, but the job's `if` still
gated on `workflow_run.conclusion`, which is **null** on a push. On `9496e7c15`, the first build PR
merge, the run reported `skipped` on the very push it had just been given a trigger for:

```
push  skipped      Validate and process Building Blocks   <- loop-breaker, correct
push  skipped      Deploy custom bblocks-viewer           <- wrong
```

**Rule:** adding a trigger is half a change. Check the job-level condition admits the new event.

**5e — two runs, one shared branch.** The `stage` job force-resets `bblocks-build`, and the caller
had no concurrency group (the reusable workflow's own group covers only its own job). Two runs
raced; the newer won the branch and the older was rejected:

```
! [remote rejected] HEAD -> bblocks-build (refusing to allow a GitHub App to create or
  update workflow `.github/workflows/deploy-viewer.yml` without `workflows` permission)
```

The message does not state the rule, so it is recorded here: **`GITHUB_TOKEN` may push a branch
whose workflow files match the default branch, but not one that changes them.** The older run's
tree predated the deploy-viewer fix, so pushing it would have rolled a workflow file *backwards*.
That also explains why the other run's identical kind of push succeeded — its content matched main
exactly. It is not intermittent. There is no `workflows` key in the Actions `permissions:` block,
so not racing is the only fix.

**Also load-bearing:** a loop-breaker skips the run whose triggering commit message starts
`Building blocks postprocessing`. Without it the robot's own output, landing on main, restarts the
robot.

---

## 6. The upstream tool shuffles its own output

**Reported success:** the OGC postprocess completes green and its output is committed.

**Not doing its job:** it emits `properties[]` in **non-deterministic order**, so every run looks
like a large change that is not one. Between the two build commits `9496e7c15` and `88eedbaf6`:

- `_sources/` — **0 files changed**; `tapp` submodule and `bblocks-config.yaml` unchanged
- `build/` — **1310 files, +166607 −166607**
- 40 of 40 sampled JSON files: **order-insensitively identical**, 0 genuinely different
- `adaProduct/resolvedProperties.json`: 689 `properties[]` entries each side, **0 unique to
  either**

So each source change yields a ~1300-file build PR of noise, and the "nothing to propose" path
almost never fires. The loop-breaker keeps this noisy rather than dangerous. The reusable workflow
exposes only `before_postprocess`, no post hook, so the output cannot be normalised before its
commit step — this needs fixing upstream.

> **Two measurement errors made while establishing the above**, recorded because both are easy to
> repeat. First, a canonical-hash comparison that sorted **dict keys but not list elements**, which
> reported pure reordering as genuine content change. Second, comparing the wrong pair of commits
> — a pre-build-merge SHA whose `build/` was two days stale — which reported 40/40 files genuinely
> different. The claim only became trustworthy once the comparison was order-insensitive *and*
> between the two actual build commits.

**Rule:** before reporting a diff as content change, make the comparison insensitive to the thing
you are not asking about, and check you are comparing the two states you think you are.

---

## 7. The pipeline substitutes a superseded source and says nothing

**Reported success:** nothing failed. A regeneration would have run clean and `validate_examples`
would have reported 647/647.

**Not doing its job:** `tapp_source.current_delivery()` prefers the `tapp/` git submodule and
falls back to the newest inline `TAPPS<date>/` drop at the repo root. The fallback was *silent*,
and an empty submodule is the **normal state of a fresh clone or a fresh git worktree** —
`.gitmodules` sets `update = none`, which `--recursive` and `actions/checkout`'s
`submodules: true` both honour. So the default condition of a new checkout quietly redirected the
pipeline's source of truth to a superseded delivery.

**Observed 2026-10-15**, in a new `.claude/worktrees/` worktree on `main`, while fixing an
unrelated one-character typo in the SEM sidecar:

```
tapp/Current TAPPs/*.csv          0 files
tapp_source.current_delivery()    …/TAPPS20260813
```

Had the regen gone ahead, SEM would have been built from the wrong table and every check would
have been green — this is incident #1's mechanism, reached by a different route: building from the
wrong source only changes **content**, and a schema with less in it is more permissive, not
invalid. The module stages are where it bites hardest. `TAPPS20260813/` still ships
`Module_ArAr` and `Module_Group1`, both retired upstream, and `simplify_sidecars` **blanks** a
technique's own row when it decides a module covers the field — which is exactly how
`Limit of Quantification (LOQ) Method` was deleted from nine ICP-MS schemas in #1.

CLAUDE.md already said "an unrecursed clone will silently build from the old drop — check the
submodule is initialised before believing a regen". Documentation is not a guard: the condition
it warns about is invisible, so the warning only helps someone who already suspects it.

**Fixed** by making the fallback a refusal. `tapp_source.require_delivery()` raises
`StaleDeliveryError` when the submodule is unpopulated *and* an inline drop would be taken,
naming the drop and the exact fix; `current_delivery()` and `manifest_path()` each call it, since
each has its own independent scan. `regenerate.py` calls it in a **preflight before the first
stage**, because raising inside the subprocess that first touches the delivery would bury the
message in that stage's captured output. `ADA_ALLOW_STALE_TAPP_DROP=1` takes the old drop
deliberately, with a warning on stderr — the same shape as `resolve_schema.py --allow-unresolved`.

Two things it deliberately does **not** do. It stays silent when there is no inline drop to fall
into, because then the caller's own missing-file error names the exact table and is clearer. And
it does not touch `update = none`, which is itself load-bearing: that setting stops OGC's
postprocess running `git submodule update --remote` and **committing** a bumped pointer, as it did
in `c0194f7e4`, breaking `TAPP_CONFIGS` for 13 of 16 techniques on main.

CI is unaffected in both directions, which had to be checked rather than assumed.
`check-determinism.yml` populates the submodule explicitly (`--checkout`) and regenerates, so the
guard is inert there. The other three workflows never populate it — and none of them imports
`tapp_source` at all: `check-schema-drift.yml` runs `resolve_schema`, `regenerate_schema_json`,
`constraint_census` and `validate_counterexamples`, and `validate-branch.yml` /
`process-bblocks.yml` run only the OGC postprocess. An unpopulated submodule is normal there
*because nothing reads a TAPP table*, so there is no regeneration for the guard to stop.

**Rule:** a fallback that substitutes one source for another must say which one it took. Prefer
refusing: the defaults of a fresh checkout decide what most runs read, and a fallback reached by
default is not a fallback, it is the behaviour.

---

## 8. The check that cannot fail, because the loss makes the schema stricter

**Reported success:** `validate_examples.py` 647/647, all 17 counterexamples correctly rejected,
`constraint_census.py` reporting constraint counts that had gone *up*.

**Not doing its job:** nothing in the repository could observe the loss of #129's
`schema:name` -> `schema:identifier` substitute relaxation.

`tools/schema_path_emitter.py` holds `SUBSTITUTES` and `_require()`, and threads a `scope`
argument through `to_schema`'s recursive call sites so that **on `schema:object` only** an analysed
sample may satisfy `schema:name` with `schema:identifier`. It exists because ADA records identify
the sample by `schema:identifier` ("OREX-803031-101") and carry no separate laboratory name; for
XANES, XRD, QRIS and RAMAN (322 records) it was the only thing they failed on. The scoping is the
whole point: `schema:name` is required at ~48 other nodes where an identifier is **not** an
acceptable substitute.

Lose the `scope=k` threading — a plausible merge resolution, and what nearly happened resolving
PR #123, whose `_token_const` was inserted at the same anchor and edited adjacent lines — and
`_require` receives `scope=None`, `SUBSTITUTES.get(None)` misses, and the relaxation silently
disappears from every `detail/` and `profile/` block that composes
`BaseSchema/modules/core`'s `AnalysisIdentification`.

**Each of the three checks was structurally unable to see it, for a different reason:**

| check | why it could not fail |
|---|---|
| `validate_examples` | the loss makes the schema **stricter**; no example carried an identifier without a name, so every positive example still validated |
| `validate_counterexamples` | `sample-needs-name-or-identifier` sets the sample to a bare typed object carrying **neither**, so it is rejected whether or not the substitute is honoured — its own `why` field records that "no example carries a name without an identifier" |
| `constraint_census` | a removed `anyOf` becomes a firm `required`, so counts **rise**; the census reports magnitude and direction, and an increase reads as benign |

The losing direction was covered only by real ADA records, and **nothing in gBB reads ADA
records.** Its mirror image was covered: losing PR #123's `_token_const` is caught, because
`tools/check_additionaltype_policy.py` gates Rule A in CI. The two failure directions of one
function were not symmetric, and only one of them had a guard.

**Note the asymmetry this file keeps running into.** Entry 1 is the same arithmetic seen from the
other side: dropping a constraint only makes a schema more permissive, so no corpus of positive
examples can detect a loss. Here a constraint was *gained*, so no corpus of **negative** examples
can detect it either. A check suite needs an instance on each side of every line it means to hold,
and a line that moved because real records needed it has, by construction, no instance in a corpus
generated from workbooks.

**Fixed** by adding the missing positive instance:
`_sources/techniqueProfile/geochemProfile/XRD/detail/exampledetailXRD-identifierOnlySample.json`,
a sample carrying `schema:identifier` and no `schema:name`. It sits in the same block that
`sample-needs-name-or-identifier` mutates, so both halves of the line are in one directory.

**Measured 2026-10-16 on `143824ace1`** by reverting the `scope` threading on `to_schema`'s three
recursive call sites and rebuilding the modules stage, exactly as each counterexample was verified
by making it go red on purpose:

```
core AnalysisIdentification `then`:  required: [schema:name]      (anyOf gone)
exampledetailXRD-identifierOnlySample  FAIL  'schema:name' is a required property
exampledetailXRD-P0                    PASS   <- the control
```

Restoring the threading returns both to PASS. **That `-P0` passes in both states is the measurement
of the gap, not a side note** — the pre-existing corpus cannot tell the two generators apart, which
is precisely why nothing went red. Cite the commit when repeating this: the reverted lines shift
whenever the emitter is edited, and PR #123 edited it (five hunks, three inside `to_schema`) while
this entry was being written, without touching the signature, `scope`, `SUBSTITUTES` or `_require`.

A full nine-stage `python tools/regenerate.py` against a populated `tapp/` submodule leaves the new
example untouched — `git status --porcelain -- _sources` afterwards lists it and its
`.provenance.md` and nothing else — so it survives the regenerate-and-diff gate by measurement
rather than by the filename argument alone.

It is deliberately **not** generated. Neither generator in that directory emits an identifier-only
sample — the `-P0` emitter fills `schema:name` and `schema:identifier` from their sidecar rows —
and its filename sits outside both generators' namespaces
(`build_tapp_examples._prune()` globs `exampledetail-*.json`; `build_pathdriven` writes exactly
`exampledetailXRD-P0.json`). A `.provenance.md` beside it carries the rebuild recipe, because a
static derivative of a generated example will eventually go stale, and the sanctioned repair is to
rebuild it rather than to make it validate again by adding the name back — which would be this
same silent success, arriving a second time by the maintenance route.

**Rule:** before trusting a check suite to hold a constraint, ask which **direction** of change it
can observe. A relaxation and a tightening are different defects, and an instance that proves one
is silent about the other. When a constraint is loosened because real-world records required it,
the loosening needs a positive instance committed with it — the change that motivated it is
precisely the evidence that the existing corpus does not contain one.
## 9. The audit prints a failure count and exits 0

**Reported success:** `python tools/audit_building_blocks.py` printed
`Summary: 246 passed, 5 failed (of 251 building blocks)` and exited **0**. Measured on main at
`a1cb6fbdb8`, the whole run captured.

**Not doing its job:** two separate failures, and either alone was enough.

`main()` had no exit-code path at all. The only `sys.exit` calls in 875 lines were the two
import guards and a missing-`_sources` error; `main()` itself ended by falling off the bottom of
`print_report` and was invoked bare as `main()`. So every outcome was a success to any caller --
including a report naming five failing blocks.

And nothing called it. `grep -rn audit .github/workflows/` returned nothing across all six
workflows, so the exit code was moot everywhere it could have mattered. Six checks -- file
completeness, `schema.yaml` against `*Schema.json`, `resolvedSchema.json` freshness, example
validation, SHACL completeness, example coverage -- ran only when somebody thought to run them by
hand, into a shell that then ignored the result.

The second half had already been written down as though it were fixed. `check_vocab_identifier_collisions`
was added after the seven forked epmaTAPP vocabularies, and CLAUDE.md states it "now fails on a
repeat". It did not. It printed `FAIL  registry/vocab: N identifier collision(s)` and fell through
to the same return-less end of `main()`. The sentence described the intent and never the code, for
as long as both existed.

**Why it was not simply made fatal:** the five failures are the legacy `profile-ada` blocks for
QRIS, RAMAN, VNMIR, XANES and XRD, each on `No example files found`, confirmed against `HEAD`
rather than the shared working tree. No generator owns a `profile-ada` block -- `generate_profiles.py`
is deprecated and refuses to run -- so no regeneration will ever clear them: the examples must be
authored, or the blocks retired, and retirement is blocked on ADA-side record migration rather than
on schema work. A fatal audit would have been a check that cannot pass, which is section 4's
deadlock wearing different clothes.

**What was done instead:** the shape `constraint_census.py` already uses for the same problem.
`docs/audit_baseline.json` records the accepted failures verbatim; the audit exits 1 on any issue
the manifest does not record, and -- on a run no narrower than the manifest -- on a baselined issue
that is **gone**, so cleared debt has to leave the manifest in the same change instead of sitting
there absorbing the next regression at that block. Three details are deliberate:

- **Keyed by path, not by name.** `name` is the directory's last component, so 41 blocks are called
  `profile-ada` and the old report printed `[FAIL] profile-ada` five times with nothing to say
  which technique. Keying a baseline on that would let one block's accepted debt excuse another's
  failure.
- **Issue strings stored and compared verbatim**, so a block that keeps failing for a *different*
  reason is reported rather than absorbed -- the reasoning behind the mandatory `expect` field in
  `docs/counterexamples.json`.
- **A vocabulary `@id` collision is fatal and not baselineable.** It is a relationship between
  files, not a property of a block, and a forked `@id` is never accepted debt. `--write` says so
  and refuses to absorb it.

**And it is now run, by a required workflow.** As a step of `check-schema-drift.yml`
(`Regenerate and diff`), beside the census and the counterexamples, for the reason those are there:
no new required context, so nothing new can sit pending. Not `check-examples.yml` -- branch
protection lists exactly three contexts and that is not one of them, and section 4 is about a red
non-required check that auto-merge walks straight past.

**Verified by making it fail**, which is the only reason to believe any of the above:

| case | expected | measured |
|---|---|---|
| tree as committed | exit 0, 5 accepted | exit 0, `5 of the 5 are accepted ... 0 are not` |
| a 6th block loses its example | exit 1 | exit 1, `NEW ISSUES (1)` naming the block by path |
| a baselined block gains an example | exit 1 | exit 1, `1 baselined issue(s) RESOLVED` |
| same, but a narrower `--checks` run | exit 0, and say why | exit 0, `cannot tell a resolved issue from one it did not look for` |
| two vocabulary files, one `@id` | exit 1 | exit 1, and `--write will not accept it` |

The mutations were applied to copies outside the repository, not to `_sources` -- this checkout is
shared, and another session was writing to it during these runs.

**Rule:** a tool that prints `N failed` must exit non-zero, or state in its own output that it does
not gate. And before believing a check protects anything, `grep` the workflows for it -- then read
which contexts are *required*, not which are green.

---

## 10. The conformance sidecar that lists plausible values and matches nothing

**Reported success:** `build_conformance_sidecars.py` wrote 66 `conformance.json`, exit 0, no
warnings. Every one validated, every one regenerated byte-identically on a second run, every one
listed `ada:`-prefixed componentTypes that looked right for its technique. `Regenerate and diff`,
`Regenerate twice and compare`, `Validate committed examples`, the census, the counterexamples
and the audit were all green across the lot.

**Not doing its job:** four of those sidecars carried a `presence` ASK that could not match a
single record of the profile it described. `adaSEMFull`'s accepted 6 componentTypes while its own
schema declared 14, and the two sets were **entirely disjoint** -- so the ASK matched none of the
2,912 ADA records citing that profile.

Three separate defects in one function, each a source of componentTypes that should have
contributed and silently did not:

| defect | effect |
|---|---|
| the inline enum was read only when the TAPP lookup came back empty | a legacy block keyed to the same technique directory took the TAPP vocabulary instead of its own |
| a bare `const:` was never read, only `enum` and `anyOf: [{const}]` | 8 detail blocks pin componentType in the bare form; all 8 dropped |
| the TAPP lookup was keyed off `build_profile.PROFILES` (34 techniques) rather than `build_tapp.TECH_DIR` (61) | XCT has a TAPP and no PROFILES entry, so it could not reach its own componentTypes at all |

**Why nothing here could see it.** A presence ASK that is too NARROW does not fail anything. It
validates, it round-trips, it produces a plausible list. The one thing it does -- fail to match
records -- is invisible to this repository, because **no gBB check reads ADA records**. The
artifact and its consumer live in different repos, so "the generator ran and produced output" was
the only signal available locally, and that signal was true.

Worse, the defect manufactured its own corroborating evidence. Four legacy profile enums were
widened by hand in #149 to add `ARGTDocument`, `DSCHeatTabular`, `NanoIRBackground` and
`EAIRMSCollection`, reported as corpus-driven corrections. Every one of those terms was **already
declared** in the sibling detail block -- ARGT's since 2026-08-14 -- and invisible only because of
defect 2. The fix was aimed at the source of truth, which was right, instead of the reader, which
was wrong. Separately, PSFD was recorded as "a profile that describes no distinguishing content";
it carries `ada:PSFDTabular` in bare-const form. Every figure given for that category -- ~8, then
3, then 2 -- was measuring this generator. It is now zero.

**What exposed it:** the metadata forms session measuring each profile's `presence` against the
live corpus BEFORE wiring detection in, and reporting that the ASK was narrower than the block's
own enum -- 6 of 14, and 1 of 2. Neither number is derivable from anything in this repository.

**A fifth case needed a different question.** `adaTEM` showed the same 5-of-9 shape but was not
the same defect: a cid declared by two blocks yields one sidecar, and the generator kept the TAPP
block and discarded the legacy twin's vocabulary with it. 7 componentTypes became unreachable in
all 68 sidecars, and 257 records lost their technique profile. Checking all 69 against their own
block enum found zero narrower -- the right check for defects 1-3, and blind to this one.

**And the aggregate hid it.** The forms session's first overlap scan compared each profile
against all records declaring it. `adaTEM` has 870, of which 613 DO carry an accepted type, so it
looked healthy while 257 records had no overlap at all.

**Rules:**
- When sources are combined, UNION them; a fall-through is a silent drop the moment an earlier
  source is non-empty. The detail read in this same function was already a union, for this exact
  reason, and the line above it was not.
- Before "fixing" a source of truth, check that the READER can see what is already there.
- Judge a forked identifier by whether anything becomes unreachable, not by the fork.
- Measure coverage **per record**, never per profile. An aggregate overlap hides exactly the
  records that are broken.
- For an artifact whose only consumer is another repository, no local check can establish that it
  works. Say so, and get the consumer to measure before it depends on it.

---

## 11. The deploy that cancels itself, and neither run is red

**Reported success:** nothing red. `deploy-viewer.yml` produced two runs for the build-PR merge
commit, concluding `cancelled` and `skipped`. No required check failed, no notification fired,
`process-bblocks` was green, and main had moved on.

**Not doing its job:** Pages was never updated. It kept serving the previous commit while main
carried the new `build/` tree -- which is the only thing that workflow publishes.

```
01:45:03  skipped    workflow_run  65b1b8de9f   <- loop-breaker, by design
01:44:59  cancelled  push          65b1b8de9f   <- the real deploy, killed
01:30:38  success    workflow_run  3da5dce595   <- what Pages was still serving
```

Both triggers fire on a build-PR merge, seconds apart, into one `concurrency: {group: pages}`.
The `push` run passes the job's `if` and would deploy. The `workflow_run` run arrives next with
`conclusion == 'skipped'`, because `process-bblocks.yml`'s loop-breaker deliberately skips the
postprocess for a `Building blocks postprocessing` commit -- so its own job is skipped too. With
`cancel-in-progress: true` the second run **cancelled the real deploy on its way to doing
nothing**.

**It is deterministic, not flaky.** An ordinary merge deploys fine, because only a build-PR merge
fires both triggers at once. So it missed exactly the one commit per cycle that carries the
`build/` changes -- the only commit that needed publishing -- every cycle. Observed on
`4c2f5307fc` (#151) and again on `65b1b8de9f` (#155).

**The irony is recorded in the file itself.** The `push` trigger was added specifically so Pages
would not sit one change behind, and its comment says so at length. The concurrency group, added
for an unrelated and reasonable purpose, defeated it silently.

**What exposed it:** comparing the Pages-deployed SHA against `main`'s tip, instead of reading
the run list for red. Nothing was red.

**Rule:** `cancelled` and `skipped` are not `success`. When two triggers can fire for one commit,
work out which run actually performs the job and whether the other can pre-empt it -- and check a
deploy by what is deployed, never by the colour of the run.

---

## 12. The number that justified the change, measured against the wrong route

**Reported success:** #169 (`9e303a8814`) merged with every gate green. The census recorded the
delta -- 1,459,863 constraints to 1,459,734, 129 `required` entries removed across 101 blocks --
`validate_counterexamples` pinned the half of the relaxation that must still bite, verified both
ways, `validate_examples` was clean, and `Regenerate and diff` and `Regenerate twice and compare`
both passed. The PR body carried a measured record count as its justification: `schema:actionProcess`
"was being demanded of 725 ADA records that describe no procedure".

**Not doing its job:** the 725 was wrong, and nothing in the repository could have said so.
It was obtained by asking which PROFILES carried the requirement -- `SEM/profile`, `EPMA/profile`,
`XCT/profile` -- and then attributing records to them by technique. But since #149 swapped the
TAPP and legacy cids, ADA records resolve to the LEGACY blocks, and measured 2026-10-20
`adaSEMFull` and `adaEPMAFull` carry **zero** `actionProcess` requirements before the change,
after it, and at HEAD. **No record was ever failing on it.** The change fixed a latent schema
defect; the live corpus figure attached to it described nothing.

**Why no check could see it.** Every gate was checking the CHANGE, and the change was correct.
A census verifies that constraints moved as intended; counterexamples verify that what remains
still bites; `validate_examples` verifies instances. **None of them looks at whether the number
that motivated the work was measured against the right resolution route** -- and a correct change
with a wrong rationale leaves no failing artifact anywhere. This is the inverse of #8: there the
check could not observe the direction of change, here the checks observed it perfectly and the
defect was in the sentence next to it.

**What exposed it:** a sibling-repo session resolving profiles by `dcterms:conformsTo` cid instead
of by directory name, and reporting that three profiles still required the property. Chasing that
showed the surviving requirements were all Plan-side (behind the inline-TAPP guard that no record
triggers), and that the blocks records actually reach had never carried a record-side one.

**The rule: resolve by cid, never by directory -- for a RECORD COUNT as much as for a schema
path.** A technique's directory, its `profile/` block, and the cid its records resolve to are
three different things, and the answer moved twice in two days. Two corollaries from the same
week, both of which cost a wrong conclusion before being caught:

- **A required-name count is meaningless without its JSON path.** The same property name sits on
  the record side and inside the `prov:used` inline-plan branch, and the two read identically when
  quoted as a bare list. Counting without splitting them gave 30 where the answer that mattered
  was 10 -- and 30 was alarming enough to have argued against a correct migration.
- **Name presence in the document is not presence where the schema pins it.** `schema:propertyID`
  was "present on all 436 records" as a substring and satisfied nothing, because the question is
  always which CONTAINER carries it. Only running the validator settles this class.

## 13. The census reported a quarter-million lost constraints and I read it as paperwork

**Reported success:** every gate the session had been quoting was green. `validate_examples` 657
passed / 0 failed. `validate_counterexamples` 24/24 rejected. `audit_building_blocks` matching its
baseline with the 5 accepted failures. Six changes across three generators -- the emitter's
terminal-array requiredness, its copy in `build_module_bb`, two exclusion-list corrections, an
enum-sentinel fix and a required-list merge -- and after each regeneration the example-level
evidence said fine.

**Not doing its job:** `constraint_census.py` had been run, exited **1**, and printed

    The tree no longer matches docs/constraint_census.json.
    If every line above is intended, re-run with --write and commit the manifest in the
    same change, so the diff records which constraints moved and why.

That was read as the two-step bureaucracy for a deliberate constraint change -- "remember to
`--write` the manifest" -- and reported to the user as expected. It was not. Above that message
sat 1,584 decrease lines. The actual figures:

    net constraint change            -257,052
    blocks affected                       161
    AIVA/detail   type 1505 -> 36   required 581 -> 57   closed 190 -> 0   enum 176 -> 9

Roughly **18% of the repository's constraints destroyed**, including whole schemas very nearly
emptied, with no gate able to see it -- because removing a constraint only makes a schema more
PERMISSIVE, so every instance that validated still validated. This is the exact failure #8
describes, and the exact failure this file's own §"constraint_census answers the question
validate_examples structurally cannot" was written to prevent.

**What exposed it:** running the census and reading the lines, after the fourth consecutive wrong
hypothesis about an unrelated 89-path loss made it obvious that the example gates were not
measuring the thing that mattered. The tree was reverted; nothing was committed.

**The rules that follow, and the first is the one that was actually broken:**

- **An exit code of 1 is a finding, not a formality.** The census's "re-run with `--write`" line is
  advice about HOW to accept a change, printed after the evidence of WHAT changed. Read the
  evidence. A tool that says "the tree no longer matches" has already told you something; the
  instruction underneath is not the message.
- **The census is the PRIMARY gate for any generator change, ahead of the example gates.** It is
  the only tool in the repository that can see a constraint disappear. Read it line by line, not
  by exit status, and look specifically for DECREASES -- a correct additive change shows zero.
  The same session's next attempt showed `0` decreases and `+188`, all `type`, uniform `+2` per
  block: that is the shape to expect, against `AIVA/detail` going 1505 -> 36.
- **One defect per change, with a committed baseline between steps.** Six changes deep on an
  uncommitted tree, a bad step cannot be isolated and the only recovery is discarding all of it.
- **A passing example suite is not evidence about a generator.** 657 green examples coexisted with
  161 gutted blocks.

## 14. The census reports UNCHANGED, and the change never arrived

`title` appears nowhere in `constraint_census.py`. It counts the things that RESTRICT —
`required` names, `enum` members, `const`, `pattern`, the numeric bounds. A title
restricts nothing, so the census reports `unchanged: 257 blocks, 1,467,862 constraints`
whether 41 labels landed or zero did.

That is exactly right as evidence of non-interference, and non-interference was the
requirement: annotations only, validation results must not change. Read as confirmation
that the work HAPPENED, the same output is worthless.

**What it cost, caught in development rather than after.** A probe added a title to
`schema:variableMeasured` in `geochemProduct` and regenerated. The census was unchanged.
`validate_examples` was 657/657. The counterexamples were 27/27. Two full regenerations
were byte-identical. And the title was ABSENT from `EPMA/profile` — because
`build_profile` redefines that property with a `type`, and `deep_merge` replaces rather
than merges once an overlay is a complete schema. Five green gates, and the one thing the
change existed for had not happened in the artifact a consumer reads.

It was only disbelieved because the probe had been designed to be falsifiable: the title
was a unique sentinel string, searched for by JSON path. A probe asserting "titles still
validate" would have passed and taught nothing.

**The rule.** For an ANNOTATION-only change the census answers *did I break anything?*
and CANNOT answer *did it work?* Those are two measurements and the second one has to be
written. Here it is a count of the annotation itself, per artifact, against a committed
baseline: 509 -> 1,614 direct property titles across 35 blocks for the record-side pass,
and then per property per consuming block.

**And the aggregate hid the failure.** `+1,105 titles` reads as success. Per block, four
properties were short of 34 and one — `prov:wasGeneratedBy`, the motivating example — was
at **0 of 34**. The total rose while the thing that was asked for was entirely missing.
Same shape as #12, and as the `adaTEM` presence ASK in #10 that looked healthy at 613 of
870 while 257 records had no overlap at all: measure per RECORD, per BLOCK, per PROPERTY.
Never only the total.

**A corollary for anything with a consumer in another repository.** The labels are read
by a viewer in `amds-ldeo/metadata`, and three defects in this work were found by that
session rendering real records, not by any gate here — a reader that could not see the
writer's new spelling, a block title leaking as a label, and a label correct in 1 of its 4
positions. gBB has no check that can see a label as a label. Ask the consumer.

## 15. The gate whose glob cannot match the file

`validate_examples.py` reports `657 passed, 0 failed, 0 errors` and that number is real.
What it does not say is which files it looked for:

```python
glob('example*.json')          # validate_examples.py
find _sources -name 'example*.json'    # check-determinism.yml
```

Neither pattern matches `examples.yaml`. So the 28 inline example snippets in the 14
`_sources/BaseSchema/modules/*/examples.yaml` are invisible to BOTH gates — not
under-tested, not matched at all. A generated artifact that no check names is not a gap in
coverage; it is outside the coverage.

**What it cost.** A `title` annotation added to `instrument` changed what
`build_module_bb._sample()` emits for `schema:identifier`, from an array to a scalar, in
`modules/icpms` and `modules/laserAblation`. Both snippets then failed their own schema:

```
/prov:wasGeneratedBy/0/prov:used/0/schema:instrument/0/schema:identifier
'no value available: unnamed property' is not of type 'array'
```

Through all of it `validate_examples` stayed at 657/657, and I reported that number as
though it covered the two changed files. It was not weak evidence about them. It was
silent about them, structurally, and would have been silent at any size.

**And the same blindness was already hiding five of them.** Validating all 28 snippets
against their modules' `resolvedSchema.json` — a check nothing in this repository
performs — finds **5 failing on `origin/main`**, unrelated to any recent change:
`compositionQC`, `core` (both halves), `solutionIntroduction` and `uPb`, each missing
`@type` or `schema:position` on a workflow step. They had been shipping, reported by
nothing.

**`Regenerate and diff` is the only check that can see these files, and it cannot see what
is wrong with them.** It diffs the whole of `_sources`, so it caught that the two
`examples.yaml` CHANGED — which is how this surfaced at all — but a diff cannot say an
example is invalid, only that it is not what was committed. One gate is carrying an entire
category of generated file, and it is carrying it by accident of scope rather than by
design.

**The rule.** A pass count has no denominator in it. Before trusting one, read the gate's
GLOB and ask what exists in the tree that it cannot match — then write the check for that,
rather than another entry here. `check-determinism.yml` already has the right mechanism in
its Data Type floor, whose own comment records that the floor was the only thing that
caught a check running over less than half its corpus. Issue #232 proposes generalising it:
every gate asserts how much it examined against a committed number, and a generated file no
gate claims is a hard failure.

## 16. The stage diagnosed its own output, and the orchestrator dropped the message

`build_module_bb.write_examples()` validates every snippet it generates and hands the
failures back; the caller prints them:

```python
for defname, msg in problems:
    print(f"{'':22s} EXAMPLE FAILS {defname}: {msg}")
```

That worked. Run the tool directly and it emits **7** `EXAMPLE FAILS` lines, including the
two caused by the change in #15, naming the property and the exact type mismatch.

The full `regenerate.py` log for the same work contains **zero** of them. The diagnosis
existed, was correct, was printed by the stage that found it — and never reached the run
that produced the committed artifacts. I grepped that log for `problem`, `Unresolvable` and
`not checked here`, which were the wrong words, and concluded the generator had reported
nothing.

**The same run also reported completion over a tree that had not converged.**
`regenerate.py` printed `Regeneration complete` and exited 0, while `build_module_bb` —
stage one of nine — samples a module's `resolvedSchema.json`, which stage eight writes. So
the modules stage reads the PREVIOUS run's resolved output, and a single pass after any
edit that moves a module's resolved schema leaves the tree one iteration short. Two
explanations were offered for the resulting diff before it was measured, and both were
wrong, because a one-stage lag makes a direct consequence of the edit look like an
environmental accident.

**The rule.** An orchestrator that aggregates stages must propagate their diagnostics, or
it converts a loud failure into a silent one — and its "complete" means every stage ran,
not that the tree is a fixpoint. Run a stage tool ALONE and read what it prints before
trusting the pipeline's log, and when a pipeline stage reads an artifact a later stage
writes, say so where the stage order is documented.

## 17. 248 protocol constants became editable, and every gate stayed green

**Reported success:** `validate_examples.py`, 658/658, SHACL 0 violations.

The 2026-11-25 TAPP delivery (`b6af32d`, amds-ldeo/tapp issues #9/#13) SPLIT one tier
vocabulary into two. Column D had answered two questions at once; it now carries obligation
only, and where a session's value comes from moved to a new Column K:

    before   D: Basic | Advanced | Read-Only | Editable
    after    D: Basic | Advanced      K: Fixed | Adjustable | Not carried over

**1447 of the 1919 rows across the 16 tables change their Column D value** -- 716 `Read-Only`
and 731 `Editable` become 0 of each. gBB keys on exactly those retired values.

The derivation that absorbs the split was written and applied to FOUR readers. There were
FIVE. The missed one was `schema_path_emitter._load_rows()`, which reads the workbook
directly:

```python
"A": next((i for i, v in enumerate(H) if v.startswith("analysis")), None),
...
out[item] = {"desc": b.norm(r[1]), "P": g("P"), "A": g("A"), ...}
```

The sweep that found the other four grepped for `"A"]`, `r[3]`, `row[3]` and
`analysis-level tier`. This site matches none of them: it assigns `"A": g("A")` and detects
its column by prefix. **Grepping for the shapes you have already seen cannot find the shape
you have not.**

Its consequence, at `schema_path_emitter.py:1096`:

```python
read_only = (parsed.root == "MethodDefinition"
             and (m.get("A") or "").strip() not in ("Editable", "Basic", "Advanced"))
```

An ex-`Read-Only` row arriving as `Basic` falls into the editable set. Measured:

    epma_xRayLine   schema:readonlyValue  {"const": true} -> {"const": false}

**248 keyed-table columns flipped `true` -> `false`. 332 values were gained, every one
`false`, and zero `true` were gained.** X-ray Line, Diffracting Crystal, WDS Spectrometer
Channel, the interference-correction methods -- values the PROCEDURE fixes, emitted as values
an analysis may change.

**Why no gate could see it.** Removing `schema:readonlyValue` makes a schema strictly more
permissive, so every example that passed before still passes. `validate_examples` stayed at
658/658 across all 248. `constraint_census` DID move, but a delivery migration moves it
anyway -- the signal was buried in a legitimately large diff rather than absent.

What exposed it was diffing the **emitted inventory per JSON path** against a snapshot taken
before the migration: every `schema:readonlyValue` site with its literal value, every
`ada:...Default` key, every property path, keyed by block. The verdict line was not "how many
are there" but "which ones disappeared", because a loss of 248 and a swap of 248 are identical
in a total.

The sidecar tiers were correct throughout -- `Read-Only` in both the old and the new sidecar,
for every affected item. That is what proved the fault was in the emitter rather than in the
migration, and it is why the comparison has to run against emitted artifacts rather than
against the inputs.

That file's own comment, three lines above the column detection, describes this exact class:

> a missed tier column is SILENT -- `g()` yields `""`, every row reads as neither Basic nor
> Advanced, and the schema quietly loses its required-branch constraints instead of failing.

The warning was correct, was sitting at the site, and was about the column next to the one
that broke.

**A consumer was exposed and was saved by sourcing, not by any check.** The ADA metadata forms
read `schema:readonlyValue` to decide what a user may edit -- `tapp_service.is_readonly()`,
`method_views._is_readonly()`, and the browser-side equivalent in `record_form_tabs.html`.
Traced at `amds-ldeo/metadata@dcb0961`, they take it as a PLAIN BOOLEAN off a `method_registry`
TAPP parameter, never as the `{"const": ...}` form gBB generates, and
`generate_skeletal_methods.py` hardcodes `False` rather than deriving it. So the flip could not
have reached the UI.

**That insulation is architectural, not intentional.** Nobody designed the boundary; it was
traced and found to hold. No gate, no test and no comment asserts it in either repository. Do
not read this as "the forms are correctly isolated" -- someone will reasonably propose
deriving editability from the keyed-table schemas, BECAUSE those schemas carry the tier, and on
that day these 248 render as editable protocol constants.

**The rule.** When a delivery changes the VOCABULARY of a field your generators branch on,
enumerate the readers by what they DO (read a tier from a table) rather than by the code shape
you have already found, and diff the emitted artifacts per path before and after. A gate that
can only observe one direction of change cannot be asked whether a constraint vanished.

## 18. The edit reported success, and the import was never added

**Reported success:** the patch applied, the file parsed, and `python -c "import
schema_path_emitter"` printed `imports OK`.

Fixing entry 17 meant calling `_tapp_lib._derive_analysis_tier` from
`schema_path_emitter._load_rows()`, so the patch added an import -- guarded, to avoid a
duplicate:

```python
if 'import _tapp_lib' not in t:
    t = t.replace('import tapp_source\n', 'import tapp_source\nimport _tapp_lib\n', 1)
```

The guard was **satisfied by `import _tapp_lib as _L` inside an unrelated function**, ~400
lines away. So the module-level import was never inserted, and nothing said so: the edit
script reported success, the file was valid Python, and the module imported cleanly.

The failure surfaced one full regeneration later, as `NameError: name '_tapp_lib' is not
defined`, in **73 TAPPs**.

Two things compound here, and each is worth its own sentence:

**A guard asking "does this string appear anywhere in the file" cannot distinguish "already
imported at module level" from "imported locally in some other function."** It is a presence
test standing in for a scope test.

**The obvious fix was also wrong.** A module-level import there inverts a documented
circular-import constraint -- `build_tapp` imports `_tapp_lib` only inside functions, and this
module imports `build_tapp`. The file says so at the existing local import. The correct patch
was a second function-local import, which is what the file already does.

**And the verification was the wrong verification.** `import schema_path_emitter` succeeding
proves the module loads. It says nothing about a name used inside one of its functions, because
that name is not resolved until the function runs. The check that actually establishes it is to
CALL the function:

    _load_rows('epmaTAPP')  ->  Read-Only 38, Editable 44, Basic 16, Advanced 4

**The rule.** An idempotence guard must test the condition it is standing in for, not a string
that correlates with it -- and a patch that adds a name is verified by exercising the code path
that uses the name, never by importing its module.

## 19. The backgrounding reported success, and two orphans were rewriting the registries

Regenerating under the mBB pin bump, I launched a pass as

```sh
nohup python tools/regenerate.py > regen.log 2>&1 &
```

inside a tool call that was ALREADY backgrounded by the harness. Two consequences, and I
diagnosed both wrongly before measuring either.

**The exit status stopped being the tool's.** A backgrounded command's status is the shell's
own, reported the moment the job is spawned:

```sh
$ (nohup false > /dev/null 2>&1 &) ; echo $?
0
```

`false` cannot succeed. The completion notification said exit 0 anyway. So when the run hit
`OSError: [Errno 22]` writing `LA-MC-ICPMS/tapp/resolvedSchema.json` and ended with

```
FAILURES:
   resolve
```

I recorded it as "`regenerate.py` printed FAILURES and exited 0" and carried that into a
commit message and a PR body as a silent-success defect in the orchestrator. **It is not one.**
`regenerate.py` appends every stage failure to `fail` and ends `if fail: ... return 1`, under
`sys.exit(main())`. The orchestrator was correct and the status I read was never its status.

**I also filed `resolve` not retrying Errno 22 as a second defect.** It is deliberate, and the
code says so in eleven lines: the stage is the better part of an hour, a retry costs another
full pass from the start (that is what killed a run at its two-hour limit on 2026-10-02 with
three stages never reached), and `resolve_schema` writes only files whose bytes changed and
refuses to write one whose refs did not resolve -- so the next ordinary run repairs whatever a
lock cost. `run()` asserts the trade-off outright: *a streamed stage cannot be retried: capture
is what finds Errno 22*. Streaming an hour-long stage and retrying inside it are mutually
exclusive by construction. Re-run the stage; do not retry within it.

**And the orphans outlived the notification.** `nohup` detaches, so the child kept running after
the harness said the task was complete. The next pass started on top of it: two `regenerate.py`
processes writing the shared registries at once tore
`_sources/registry/parameterValues/schema.yaml` into invalid YAML (`mapping values are not
allowed here`), producing four FAILED stages and ten differing hashes. Four live `python.exe`
were still resident when I finally looked. The repair was to stop them, restore both shared
registries from `HEAD`, confirm they parse, and re-run single-process.

**The rule.** Never stack your own `nohup ... &` inside a harness that already backgrounds the
call: you lose the exit status to the shell and gain a process that outlives its own completion
notice. And before filing an orchestrator defect from a reported status, read the orchestrator's
exit path -- here two separate "defects" were one mistake of mine, and both reached a published
PR body before any of this was measured.

## 20. Every gate in the list was green, and a gate that gates had never run

Having cleared the mBB pin bump, I reported six gates green -- examples, audit, vendor-sync,
componentType, counterexamples, census -- and committed. `Regenerate and diff` went red on
`tools/check_vocab_references.py`, which I had not run, because **it is a step of
`check-schema-drift.yml` and is absent from the list of validation tools in `CLAUDE.md`.**
I had worked from that list and treated it as the set.

Its CHECK B asserts that `schema:inDefinedTermSet` counts have not dropped, against
`docs/vocab_reference_census.json` -- a SECOND committed baseline beside
`docs/constraint_census.json`. I had updated the constraint census, in the same change, for the
same reason, and never asked whether another baseline existed. The check reported
**11127 -> 10329 over 203 files**, and it reproduced locally the moment I ran it.

The drop turned out to be legitimate, and establishing that took a measurement the per-file
counts cannot give. gBB's own references were unchanged to the occurrence:

    ada:vocab/componentType             364 -> 364
    ada:vocab/instrumentType            208 -> 208
    ada:vocab/instrumentComponentType   227 -> 227
    all ada:vocab/                     1623 -> 1623

Every vanished site sat at `.../cdifConceptOrTermOrString/anyOf/1/anyOf/1/properties`, carrying
CDIF's generic "the controlled vocabulary responsible for this definition" annotation.
`snapshot-2026-12-08` restructured that shape and resolution inlines it in hundreds of places,
so each copy lost nodes. CHECK A (every reference resolves) and CHECK C (each points at a scheme
its own technique uses) stayed green throughout, which is what separates a restructured
annotation from a dropped reference -- a count alone cannot tell those apart, in either
direction.

**The rule.** The authority on what gates is the WORKFLOW, never a tool list in prose: read the
`run:` steps of every required workflow and run those, because a list in documentation is a
snapshot and this one was already stale. And when a change moves one committed baseline, ask
what OTHER baselines exist -- `git grep -l census docs/` costs nothing, and a second baseline
that nobody updated fails exactly like a real regression.

## 21. The fix for #20 was a lossy grep, and 92 files were validated by nothing

#20 ended with a rule: the authority on what gates is the WORKFLOW, never a tool list in prose,
so **re-derive it, never quote it**. `CLAUDE.md` duly shipped the derivation as a command. The
command was wrong:

    grep -hoE "python tools/[a-z_]+\.py" .github/workflows/*.yml | sort -u

A lowercase character class cannot match a camelCase filename. `check_productType.py` is a step
of `check-examples.yml` and was **invisible to every re-derivation of the gate set**, so the
eleven gates I ran during the `snapshot-2026-12-15` bump, and reported on, were not the gate set.
The replacement authority had the same defect as the prose list it replaced, one layer down --
and it was more dangerous, because a command LOOKS measured. I reported "the real gate set is 11"
with the confidence of someone who had just derived it.

It also mislabels in the other direction. Of the 15 strings the corrected grep returns, two
appear only inside an `echo` remediation hint, and **both WRITE when run**
(`make_draft_xlsx_twin.py --refresh`, `apply_productType_enum.py --write`). Running the grep's
output as a checklist dirties the tree with the command meant to verify it.

The second finding came from the same session and is the larger one. The 92 files in
`_sources/registry/vocab/` each declare conformance to the CDIF codelist profile in their own
`$schema`, and **nothing validated them, ever**. Not by oversight in any one check, but by
construction in all of them: `validate_examples` globs `example*.json`, `audit_building_blocks`
walks building-block directories, and `registry/vocab` holds no `schema.yaml` and no
`bblock.json`. Every per-block tool skipped the directory because the directory is not a block.

The pin bump made a concept's `@type` required (review G2). All 92 files satisfied it -- the
generators were already right -- and that is the point: **the corpus was correct and the repo
was asserting nothing about it.** The next upstream tightening would have surfaced in ADA's
registry ingest, which is the one place in this ecosystem where a failure is someone else's
afternoon.

`tools/check_vocab_codelists.py` now validates all 92 against the VENDORED profile, and its
first run found a third thing: four files still naming `snapshot-2026-11-16b`, two pin
generations stale. `build_vocab_catalog.py` deliberately PROTECTS the four schemes other
generators own, and **none of those generators was a stage of `regenerate.py`** -- so a pin bump
stranded their artifacts in a place `Regenerate and diff` structurally cannot see, because drift
only regenerates what the chain regenerates. The pin was the visible half; the scope notes of
those two schemes still named `EPMA_TAPP_v25` against a wired `v96`, so they had drifted roughly
80 sidecar revisions through every delivery import since. `build_instrument_codelist.py` became
the `instrument-vocab` stage on 2026-12-16, which closes it for two of the four.

**The rule.** A derivation is only an authority if you check what it FAILS to return -- run it,
then diff its output against the workflow's actual `run:` steps, because a command that returns
a plausible list reads as measurement whether or not it is one. And when a file class declares
its own conformance, ask which check's glob or walk REACHES it; "every per-block tool skips it"
is the expected answer for anything that is not a block, and that answer is not a gap in one
check but the absence of any.

## 22. The documented step 1 reported success, and it silently undid module ownership

`CLAUDE.md` lists `bootstrap_schemapaths.py <table.csv>` as **step 1** of "Regenerate a TAPP
technique from its source table", described as "seed/refresh docs/<wb>.schemapaths.csv (the source
of truth)". Run on a SETTLED sidecar it prints a clean summary -- `EPMA_TAPP_v96.csv: 72/102
placed, 0 flagged`, exit 0 -- and quietly rewrites 43 rows it was never asked to touch.

Measured on `EPMA_TAPP_v96` at `90452725de`, with the route table UNCHANGED (so none of this is
attributable to a new route):

| what it did | rows |
|---|---|
| re-routed module-owned blanks to concrete paths | 10 |
| dropped an authored/inferred `$Dataset` row from a DUAL-HOMED item | 4 |
| rewrote `Source=authored` to `Source=keyed` | 30+ |
| total rows lost / gained | 43 / 47 |

Three separate losses, all from one cause. The `if it in keep:` branch treats a keyed route as
authoritative -- its own comment says so, "the workbook Keyed By is authoritative for template
families: re-route this row to its canonical path (overriding whatever the sidecar had)" -- and
the sidecars have deliberately drifted AWAY from the route table since they were seeded:

- **`simplify_sidecars` blanks a row a module covers**, leaving `Schema Path` empty with
  `Source=module`. The route table knows nothing about module ownership, so it fills the blank
  back in. That is the exact defect `CLAUDE.md` warns about from the other direction -- "the shared
  field is defined twice and the technique's copy silently wins on any divergence" -- reached by
  re-seeding instead of by editing.
- **A dual-homed row is TWO rows** (a `$MethodDefinition` default and its `$Dataset` counterpart).
  The branch emits one row per path of the ROUTE, and a route carries one path, so the second home
  is dropped. `Beam Diameter` lost an AUTHORED
  `$Dataset.prov:wasGeneratedBy.schema:instrument[...].schema:additionalProperty[...]` placement.
- **`Source=authored` is the only protection `--reseed` honours**, and a re-route overwrites it
  with `keyed`. So one unnecessary run makes the NEXT `--reseed` destructive over rows that were
  safe before it -- the SEM-FIBSEM incident (21 authored paths flattened) re-armed.

Nothing fails. `validate_examples` cannot see it: a module-owned field filled back in is a field
PRESENT twice, and a lost `$Dataset` home only makes instances smaller, which is more permissively
valid. `constraint_census` sees a constraint ARRIVE, not a placement decision reversed.

**The tool is an INTAKE tool, not a refresh tool, whatever step 1 calls it.** Its safe use is a
sidecar that does not exist yet, or one whose workbook version just changed -- and for that second
case `migrate_sidecar` is the tool, because it carries authored placements forward by Metadata Item.
To apply a NEW route to settled sidecars, apply it to the rows it was written for and leave every
other row alone; then prove it, by comparing the sidecar as a SET of (item, path, source) triples
against the committed version and asserting the only differences are the ones intended. That is how
the 84 standards rows of tapp#22 were placed: 84 lost, 84 gained, 0 unexpected.

One trap inside the measurement itself. `git show HEAD:<sidecar>` returns the file WITH its
utf-8-sig BOM -- `schemapath_io.write` writes one deliberately, so Excel reads the superscripts --
so a `csv.DictReader` over that text sees a first column named `\ufeffMetadata Item` and every
`row['Metadata Item']` comes back empty. The first comparison run therefore reported **116 lost,
120 gained, every item blank**: a total-loss signature produced entirely by the reader. Strip the
BOM, or the measurement you brought to catch silent damage invents some of its own.

## 23. Four content regressions in one function, and 658/658 throughout

Adding the calibration-assignment table (piece 2 of the standards-table migration, 2026-12-17)
produced FOUR separate content regressions in `build_tapp_examples.populate_template_columns`.
Every one of them was invisible to every gate: `validate_examples` read 658 passed / 0 failed at
every single step, the audit matched its baseline, and all eight `check_*` gates exited 0. Not one
was found by a check. All four were found by diffing the JSON paths of each regenerated example
against its committed copy.

The reason they are invisible is the reason this whole file exists: **three of the four made
instances SMALLER, and a smaller instance is a more permissively valid one.** The fourth made one
BIGGER in a place nothing constrains.

  1. **`contains` collected singly.** The function read `sub["contains"]` directly and kept the
     first hit only. A cross-product table states its second key column's requirement under `allOf`,
     because JSON Schema allows ONE `contains` per schema -- so NEITHER key column would have been
     built, for a table whose base requires both. Caught before it shipped only because the
     two-key design made me look at the builder at all.

  2. **The pinned `@type` dropped.** `instance_from_def` loses it twice over: it merges only ONE
     level of `allOf`, and `KeyedTableColumn` sits behind a nested one, so `@type` never reaches the
     merged properties; and `keys = req or list(props)` instantiates only the REQUIRED keys once any
     are present, which `@type` is not. 57 target-material key columns lost the `@type` they had.
     NOT a new defect -- 252 keyed columns across four tables were already in that state on `main`,
     because a column reaching an example through the PATH INTERPRETER carries `@type` from its
     sidecar row's own emitted def, while a column this function builds from the base's `contains`
     never did. Re-pathing `Calibration Standard` off `ada:targetMaterialColumns[]` left those
     arrays with no sidecar-driven column at all, so the fallback producer built them and the
     omission surfaced. TWO PRODUCERS, SILENTLY DISAGREEING, and which one runs depends on whether
     a sidecar row happens to land on the array.

  3. **The table absent from every generated example.** The function only FILLS a template that
     already exists, and the path interpreter only CREATES one when a sidecar row lands on its ROW
     array. A cross-product domain has no such row by construction -- `ada:defaultCalibrationAssignments`
     is (target material x target species) pairs, derived from the two tables that define those, so
     no workbook item defines them. So `calibrationStandard` left `ada:targetMaterialColumns` and
     arrived NOWHERE: 74 examples lost its `@id` and `schema:defaultValue`, and the new table the
     whole change exists to add appeared in zero technique examples while the schema defined it.
     I had reasoned this was CORRECT ("the workbook defines no assignment rows") and said so before
     measuring.

  4. **The fix for 3, over-reaching.** Gated on the technique declaring columns for the domain, it
     created a template for ALL SIX keyed domains: +7,168 JSON paths across six templates and 240
     examples -- a corpus-wide change to what every example asserts, riding inside a PR whose job is
     to add one table. Now gated on an explicit `rows_derived` flag set on the one domain that has
     no row source. THE FLAG IS NOT INFERABLE FROM SHAPE: `ada:standardColumns` also has two key
     columns after piece 1, but it HAS a row source (`Reference Materials`), so keying on
     key-column count would have caught it wrongly.

And a fifth, in the sidecars rather than the builder, which the same path diff caught:
`delta or epsilon Value Reference Standard` re-pathed to a `$MethodDefinition` keyed column, when
its Procedure-Level Tier is **N/A** and its Analysis-Level Tier is Basic. A `$MethodDefinition` path
does not apply to a `$Dataset`-rooted detail block, so the value fell to the block ROOT as an
unconstrained string in 12 examples -- all still valid, because an extra unconstrained property
breaks nothing. I had MEASURED the answer first (of 63 procedure-tier-N/A items, 95 placements are
`$Dataset`-rooted and ZERO are keyed columns), called it my one judgment call, and overrode it
anyway. Reverted; honouring tapp#22 for that field needs a `$Dataset`-rooted keyed column, which no
sidecar in this repo uses.

**What to carry.** `populate_template_columns` is reached by no gate directly and is the SECOND
producer of a structure the path interpreter also produces; the two disagree, and nothing compares
them. Before changing anything it builds, diff the JSON paths of the regenerated examples against
their committed copies and read the LOST list to exhaustion -- a count, a pass rate and an exit code
are all structurally incapable of seeing any of this. Read a MOVE as a loss plus a gain, pairwise,
rather than counting either alone.

One more, about the measuring itself, which is the recurring shape of #21 and #22: my own grep for
the census section headers was `^[A-Z].*\(`, and the gains header is lowercase `constraints
gained` -- so the report said "459 kind(s) gained" and my derivation said there were no gains at
all. I nearly reported a purely-additive census as one-way loss. A pattern that cannot match the
thing you are looking for returns the same empty result as the thing being absent.

## 24. The registry was committed, populated, and counted by nothing

Piece 2 of the standards-table migration moved 24 role-column `$defs` out of
`registry/targetMaterialColumns` and into a new `registry/calibrationAssignmentColumns`. The census
recorded the departure as a **one-way loss** -- 21 `const`, 18 `required`, 6 `type` leaving with no
block gaining them -- because `registry/calibrationAssignmentColumns` **did not exist as far as the
census was concerned**, and neither did `registry/standardColumns`, which had been in that state
since piece 1 landed.

Both directories were real. Both had `bblock.json`, a `README.md`, a populated `schema.yaml` and a
generated `<name>Schema.json`. `standardColumns` carried 72 `$defs` and
`calibrationAssignmentColumns` 24, written by `_write_registry` on every regeneration. The census
reported `constraint census unchanged: 253 blocks` before and after. **1,442 constraints were
committed, regenerated twice to a fixpoint, and counted by nothing** -- though see the severity
note below, which measures what that did and did not put at risk.

The cause is a circular discovery rule spanning two tools, neither of which is wrong on its own:

- `constraint_census.blocks()` walks `_sources/` and keys a block by the presence of
  **`resolvedSchema.json`**. No file, no block.
- `resolve_schema.py --all` covers, in its own docstring's words, *"every block with external
  `$refs` **or** an existing resolvedSchema.json"*.

**No registry has external `$refs`** -- measured, 0 in all three, because a registry's `$defs` are
self-contained column specifications. So a NEW registry has no external refs and no existing
resolved artifact, satisfies neither arm of `--all`, is never resolved, and therefore never becomes
discoverable. `targetMaterialColumns` is counted only because its `resolvedSchema.json` already
existed; resolution there is a measured no-op, same 20 `$defs` in and out. **The artifact that makes
a block discoverable can only be created by the pass that skips undiscoverable blocks.**

**The severity is narrower than that paragraph first claimed here, and the correction is the
instructive part.** The first draft of this entry said a block outside the census's enumeration is a
block whose constraints can be deleted wholesale with every gate green, and called the 1,442
additive "by luck". Measured, that overstates it in the direction this file exists to discipline:

- **0 technique schemas `$ref` ANY registry** -- not these two, not `targetMaterialColumns`, not the
  long-established `parameterTemplates`. The column defs are **inlined** into each technique schema
  (`calibrationAssignmentColumn/epmaTAPP` appears twice inside `EPMA/tapp/schema.yaml`), and those
  technique blocks have always been counted.
- So the census was never blind to the CONSTRAINTS. It was blind to the BLOCKS. The 1,442 are a
  published duplicate of constraints it already counts elsewhere.
- Validation risk from an empty or deleted registry: **none**, because nothing resolves through one.
  What a silent deletion would cost is the shared published copy a consumer references as
  `ada:standardColumn/<TAPP>/...` -- an interoperability gap, not a protection one.

What survives the correction is the mechanism, not the blast radius. The discovery rule really is
circular, it really did let `registry/standardColumns` sit half-wired through an entire merged PR
with nothing flagging it, and a future block that is NOT a duplicate would be genuinely unprotected.
The exposure is narrow because only a registry has zero external `$refs`; every profile, tapp, detail
and module block refs CDIF or a sibling by construction, so each is discoverable the moment it
exists. Current exposure, measured after the fix: **zero** -- 255 schemas, 255 resolved artifacts,
255 blocks in the manifest, nothing invisible.

Reach for the measurement before the adjective. An inflated severity in this file is its own failure
mode: it trains the next reader to discount the entries that are load-bearing.

Every surrounding signal was green and stayed green. `regenerate.py` exited 0 twice. The fixpoint
held at 0 differing files over 2,350. `validate_examples` was 658/658 -- correctly, since these
registries carry no examples. `audit_building_blocks` matched its baseline. The census itself
printed `unchanged` and exited **0**, which is the detail worth sitting with: an exit code of 0 from
a drift check means "nothing I can see has changed", and what it can see was never stated anywhere a
reader would look.

It also hid a second fact for a full release cycle. `registry/standardColumns` shipped in #348 with
`bblock.json` and `README.md` but **no `schema.yaml`** -- a half-wired block -- and no check
mentioned it, because every per-block tool discovers blocks by an artifact that block did not have.
`_write_registry` SKIPS a missing schema with a printed note, and `regenerate.py` runs its stages
with `capture_output=True` and surfaces output only on a non-zero exit, so the one diagnostic that
named the problem was discarded precisely because the stage succeeded. See #16.

The instance was fixed by bootstrapping both artifacts once with the documented
`resolve_schema.py --file <schema.yaml> -o <out>` form, after which `--all` maintains them. The
census then discovered 255 blocks and reported the two as new, +361 and +1081, matching the
departure block-for-block. The general defect is in the discovery rule, and `resolve_schema.py` is a
synced copy from `metadataBuildingBlocks`, so the durable fix belongs upstream.

**Ask what a check ENUMERATES, never only what it returns.** A per-record or per-block check has a
population, that population is computed by code, and a thing outside it is not reported as missing
-- it is not reported at all. Before trusting a drift check over new material, confirm the new
material is IN the manifest by name. `git grep` the block key in the committed baseline; a passing
exit code cannot distinguish "unchanged" from "never looked at".

## The common thread

In all of them, the failure was invisible from the outside because the signal said "success". What
exposed each one:

| | what exposed it |
|---|---|
| 1 | counting emitted JSON paths, not passing examples |
| 2 | running the generator twice and diffing |
| 3 | a profiler, and distrusting a predicted speedup |
| 4 | reading which checks were *required*, not which were green |
| 5 | reading the job list of a "successful" run, step by step |
| 6 | an order-insensitive comparison between the correct two commits |
| 7 | asking what the tool resolved its input to, before trusting the run |
| 8 | asking which *direction* of change each check could observe, and reverting the code to see |
| 9 | running the tool and reading `$?`, then grepping CI for whether anything runs it |
| 10 | a downstream consumer measuring the artifact against real data before depending on it |
| 11 | comparing the deployed SHA against main's tip, instead of reading the run list for red |
| 12 | resolving by cid rather than by directory -- and asking what a *justifying* number measured |
| 13 | reading the census's DECREASE lines, instead of its exit code and the advice underneath |
| 14 | a falsifiable sentinel searched for by JSON path, and a count per block rather than a total |
| 15 | reading the gate's GLOB instead of its pass count, and validating a file class no check names |
| 16 | running the stage tool alone and reading what it prints, rather than the orchestrator's log |
| 17 | diffing the emitted inventory per JSON path against a pre-change snapshot, and asking which sites DISAPPEARED rather than how many there are |
| 18 | calling the function that uses the new name, instead of importing the module that contains it |
| 19 | running the tool in the FOREGROUND and reading `$?`, then reading the orchestrator's own exit path before blaming it |
| 20 | reading the required workflow's `run:` steps instead of a prose list of gates, and asking which OTHER committed baseline the change moves |
| 21 | running the derivation and diffing its output against the workflow's real steps, then asking which check's glob REACHES a self-declaring file class |
| 22 | comparing the sidecar as a SET of (item, path, source) against the committed copy -- after stripping the BOM that made the comparison itself report total loss |
| 23 | diffing the JSON paths of every regenerated example against its committed copy, reading the LOST list to exhaustion, and pairing each move as loss+gain -- no count, pass rate or exit code can see content leave |
| 24 | asking which blocks the census ENUMERATES and confirming the new one is in the committed manifest BY NAME -- a block outside the walk is not reported missing, it is not reported at all |

None of these needed cleverness. They needed looking at the thing itself instead of the badge on
top of it.
