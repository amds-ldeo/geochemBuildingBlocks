# Provenance: `exampledetail-HF5000.json`

**Source-derived.** Assembled from primary sources, not rendered from a TAPP workbook column, and
kept because a generator cannot invent its content.

## Where the content came from

**HyperSpy metadata exported from a Hitachi HF5000 at the University of Arizona.** All 25 exports
carry a full `Acquisition_instrument` block, which is what makes a native layer possible for this
laboratory at all.

This is one of **two** STEM laboratory instances, and the split is on the laboratory boundary rather
than at random -- the metadata available differs by lab, not by record. The LBNL instance
(`*-P1`) is deliberately left empty of these values: declaring 200 kV technique-wide would assert
Arizona's instrument for Berkeley's records.

First use 2024-05-16.

## Regenerating this block: the 2026-10-08 measurement no longer holds

**This file IS swept by the pipeline**, which this record denied until 2026-12-20.
`build_tapp_examples.py:1865` globs `example<prefix>-*.json` across the whole block directory, so
the `examples` stage of `regenerate.py` reaches the source-derived examples here, not only the
generated `-P0`. It does not REBUILD them: it re-places the sidecar-driven nodes and leaves the
rest alone. Measured 2026-12-20 on `exampledetail-HF5000.json`, 13 of its 15 top-level keys came
through byte-identical and the two that moved were the intended ones.

The loss measurement this section used to carry is **stale**. It read:

```
STEM/tapp/schema.yaml        41 paths LOST, including ada:acceleratingVoltage
                             and ada:analyticalMode (119 generic paths gained)
examplestemTAPP-HF5000.json  2 paths LOST: ada:acceleratingVoltage, ada:analyticalMode
```

Re-measured 2026-12-20, `python tools/regenerate.py --tapp stemTAPP` on a clean tree with the
sidecar unchanged: **0 files changed**. Both constants now reach the generator through the
sidecar, which is the route this record itself named -- `Accelerating Voltage` is row 40
(`$MethodDefinition.schema:instrument[schema:additionalType='STEM'].ada:acceleratingVoltage`,
noted "constant 200 kV") and `Analytical Mode` is row 25, owned by a module. The condition this
section set, that "the loss measurement above has to come back clean before anyone trusts a
regen", is therefore met.

What has NOT changed is why this record exists. The protocol constants here were read out of
method-description documents and instrument exports; a generator cannot invent them; and if a
future delivery drops one from the sidecar the loss will again be silent, because losing content
only makes an instance smaller and more permissively valid. So **audit any regeneration of this
block by JSON PATH, never by a passing example count** -- that is what caught the one real
finding of the 2026-12-20 pass (see below).

## 2026-12-20: the distribution paths were unbracketed

Sidecar rows 48-50 placed the pixel rows on `$Dataset.schema:distribution.schema:hasPart`, with no
`[]` on either container, so `build_pathdriven` emitted both as `type: object` where CDIF has them
as arrays, and row 48 reached no target at all -- its value landed at the record root as
`ada:imagePixelSize`, a bare number with its unit lost. All three rows are now bracketed. The
value moved rather than vanishing: `0.3696` is now
`schema:hasPart[].ada:spatialRegistration.ada:pixelScaleX`, carrying its unit.

One defect is left open deliberately: `spatialRegistration/$defs/Scaling` declares
`ada:pixelScaleX` as `type: number`, the generated block declares it `anyOf: [number, string]`,
and the emitter writes the fused string `"0.3696 nm"`. That is the same technique-against-shared
divergence `PixelDimension`'s own description records for `schema:width`, and it is invisible here
because STEM has no `profile/` composing the two. Note also that this example says `nm` while
`exampledetail-P1.json` says `m` -- the two real values use DIFFERENT units, so the Data Type
column's "(nm)" is not a safe source for the unit on this row. Tracked separately; do not
"fix" it by dropping the unit.

## Attribution

`schema:creator` is `"Claude assisted"`, with a description recording that the parameter values and
tier assignments were derived by machine from ADA records and the attached documents, under human
review -- not authored by the laboratory. That attribution is load-bearing rather than a formality:
naming the analyst as creator would claim they wrote a TAPP they did not write. See `f1cab9f27`.

Note `ada:procedureAuthorDescription` is **deprecated** -- that statement lives at
`$MethodDefinition.schema:creator.schema:description`, which is what the sidecar paths and what
this example carries. See `CLAUDE.md` and #65.

## Commits

- `28020f247` seeded `stemTAPP` and `ebsdTAPP` from ADA's own supplementary documents
- `bd17888f5` recorded the analysts and first-use dates on all three instances
- `f1cab9f27` added the creator attribution and pathed the identity rows
- `f9e5b6fbf` recorded the constraint census for the four new blocks
