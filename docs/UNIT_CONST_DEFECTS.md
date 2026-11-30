# Non-unit values that reached `schema:unitText`

`schema:unitText` names the unit a dimensioned value is expressed in. `build_tapp.unit()` reads it
out of the Data Type cell's first parenthesis, and both parameter emitters turn it into a
**`const`** on the procedure side (`param_template_def`) and a required `{type: string}` on the
analysis side (`param_value_def`).

Taking the parenthesis verbatim put two kinds of non-unit into that const. Measured 2026-11-23
over the 16 pinned deliveries: **5 distinct values across 8 committed files.**

## Alternation — fixed, by encoding it as "dimensioned, unit not fixed here"

| Data Type cell | rows | techniques |
|---|---|---|
| `Numeric (mg or mL)` | 3 | solutionMcicpms, solutionQicpms, solutionSficpms — *Sample Aliquot Mass or Volume* |
| `Numeric (pA or nA)` | 1 | temTAPP — *STEM Probe Current* |
| `Numeric (µL/min or mL/min)` | 3 | solutionMcicpms, solutionQicpms, solutionSficpms — *Sample Uptake Rate* |

The cell asserts a dimension and declines to fix the unit. A `const` can pin only ONE string, so
`{"const": "pA or nA"}` demanded that an instance state that literal phrase and **rejected the
`pA` or the `nA` the cell was offering a choice between.** That is a constraint the workbook never
stated, and one no correct instance satisfies.

`UNIT_UNNAMED` is the encoding that already existed for exactly this case — the SEM and Solution
tables write `Numeric + unit` where EPMA and the LA family write `Numeric (um)`, and both assert
that a unit exists while only the second says which. So these three now resolve to `UNIT_UNNAMED`:
the template's `schema:unitText` becomes `{type: string}` instead of an unsatisfiable `const`, and
the analysis side still **requires** it, so the instance states which unit it actually used.

Nothing authored upstream is relaxed. gBB stops asserting what the workbook did not.

`Sample Aliquot Mass or Volume` is the one where the two alternatives are different *quantities*
(a mass or a volume, not one quantity at two scales). `UNIT_UNNAMED` is still right — and the
field would be better split in two upstream, which is a question for amds-ldeo/tapp, not something
to restructure here.

## Arity — half fixed: the unit is now correct, the arity is not yet sayable

| Data Type cell | rows | techniques |
|---|---|---|
| `Numeric pair (µm × µm)` | 3 | epmaTAPP, semCompositionTAPP, semTAPP — *Beam Raster Dimensions* |
| `Numeric pair (pixels x pixels)` | 4 | epmaTAPP — *Map Dimensions*; temTAPP — *STEM Scan Dimensions*; semCompositionTAPP, semTAPP — *EDS Map Dimensions* |

Here the workbook says **both** things correctly and in the right places: the arity in the type
phrase (`Numeric pair`) and the unit in the parenthesis, repeated once per dimension. Taking the
whole parenthesis lost the real unit **and** put the arity in the unit slot, where no consumer
looks for it.

`unit()` now matches the repeat — `A × A` is an arity, `A × B` is a compound unit and is left
alone — and returns the single factor. So `schema:unitText` is `µm` and `pixels`, which is true.

**The arity is still dropped, in two places, and both wait on the same thing:**

- `jtype()` collapses `Numeric pair` to `number`. A pair of numbers is not a number.
- nothing records that the value has two components.

Both belong in the multiplicity slot being added for **amds-ldeo/tapp#23** (a column's declared
data type names the ITEM type, with multiplicity carried separately). Neither `schema:unitText`
nor `ada:dataType` is the place: `ada:dataType` admits only `string|number|integer|boolean|date|uri`,
and putting arity in `unitText` is the defect this file documents.

Until that lands the fact is **not lost, only unstated** — the workbook still carries it, and the
seven rows are listed above so the multiplicity work can find them without re-deriving the set.

**The array FORM is now symmetric (2026-11-30).** `pair_leaf()` -- one number, a 2-element array
of numbers, or a string -- arrived with #328 on the TEMPLATE side only, wired at the single
`param_template_def` call site. That left the plan accepting `schema:defaultValue: [1024, 768]`
while the record side still emitted `anyOf[number, string]`, so for the same logical quantity an
array-form value FAILED on the record side: the splittable form was available to the procedure
that declares the parameter and never to the analysis that reports it. Measured over the pinned
delivery `b6af32d`, **0 of 23** `schema:value` nodes carried the array branch against **7 of 10**
`schema:defaultValue` nodes.

The three plan-side nodes that also lacked it are EPMA's *Beam Raster Dimensions* as an
`ada:targetMaterialColumns` entry, whose leaf comes from `schema_path_emitter.analyte_column_def`
-- a SECOND site typing from `jtype` alone, where `Numeric pair` has already collapsed to
`number`. So one quantity accepted the array in `parameterTemplates` and refused it in
`targetMaterialColumns`. Both sites are wired now, and `analyte_column_def` takes the RAW Data
Type alongside the derived jtype for that reason; its one valtype serves both the column's
`schema:defaultValue` and its `schema:value`, so those two cannot disagree.

Additive, like `pair_leaf` itself -- the slot already accepted `anyOf[number, string]`, so nothing
the workbook stated is relaxed: +231 lines, 0 deletions, and the census records gains in 11 blocks
and losses in none. **None of this makes the ARITY sayable.** `ada:dataType` is still `number` and
nothing records that the value has two components; both still wait on tapp#23, as above.

**No positive example can pin the new branch**, because every generated example emits a SCALAR for
these rows -- which is why the gap survived 658/658 unseen in the first place, exactly as the
original asymmetry did. The gate is `docs/counterexamples.json`'s
`pair-value-accepts-a-two-number-array`, which pins the branch by the one thing only it can
produce: a three-element array must be rejected for `maxItems`. Reverting the value side to
`anyOf[number, string]` still rejects that array -- but as a TYPE error, so the case reports
failing-for-the-wrong-reason and the run goes red. That is how a must-fail manifest pins an
ACCEPTANCE.

## Still wrong, and deliberately not fixed here

`Integer (QuantitativeValue)` on stemTAPP's *Image Width* and *Image Height* makes `unit()` return
`QuantitativeValue`, a schema.org type name. It reaches **no committed const today**, because
neither row is placed where a parameter emitter sees it. Guarding it would change no byte and so
no gate could confirm the guard works — it is recorded here instead, to be fixed when a placement
makes it live, or upstream in the workbook cell, which is the better fix.
