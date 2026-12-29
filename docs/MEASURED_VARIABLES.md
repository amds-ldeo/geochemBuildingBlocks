# Measured variables — drafting RepresentedVariables from what the records carry

**PROTOTYPE, report-only.** Two tools, `tools/draft_measured_variable_registry.py` and
`tools/draft_iadopt_variable_sets.py`, derive candidate RepresentedVariables from the measured
variables in ADA records and express the multi-species ones as I-ADOPT variable sets. Nothing
consumes their output: no schema reads it, neither is a stage of `regenerate.py`, and no workflow
runs them. No identifier they write is minted. Every number below was measured against `ada2` on
2026-12-29; re-measure before quoting one.

## The question it answers

`tools/draft_variable_registry.py` factors `_sources/registry/`, which holds the PROCEDURE and
SESSION parameters a TAPP defines. The variables a DATASET reports are a different population,
defined by no workbook: they are the members of `schema:variableMeasured`, which are the column
headers of what was deposited. Only a handful of labels occur on both sides.

In DDI-CDI terms the records already hold the instance layer and nothing above it:

- all 33,637 `schema:variableMeasured` members are typed `cdi:InstanceVariable`;
- none carries `schema:propertyID`, a unit code, or a link to a RepresentedVariable.

So a RepresentedVariable vocabulary for ADA has to be DERIVED FROM THE CORPUS. These tools draft
that derivation and measure how far a mechanical one gets.

## What the first tool does

`draft_measured_variable_registry.py` reads `public.json_table` in a read-only session and splits
each variable name into a SPECIES and a NAME PATTERN:

    Co Bg cnt (cps)   ->   species Co,   pattern {species} Bg cnt (cps)

A candidate RepresentedVariable is then (property, species, unit).

| part | where it comes from |
|---|---|
| property | the record's `schema:description` when it is informative, otherwise the name pattern. This is how `Al Bg cnt (cps)` and `Al(BG+)`, two patterns, land on one property |
| species | an element, compound, isotope or isotope ratio found in the name |
| unit | `schema:unitText` as written; `Missing` is treated as no unit |

**A split is accepted on evidence, not on shape**, because element symbols collide with ordinary
column names (`Y` is yttrium or a coordinate, `P1` is a point, `BHVO` parses as four elements):

1. An isotope or isotope ratio (`52Cr`, `40Ar/36Ar`, `AR36`) is taken at sight if the mass number
   is one the element could have. That keeps `100K` a temperature and `CO44` out of cobalt.
2. Any other token is a species only when the pattern it leaves behind is shared by at least 3
   distinct species, at least 2 of them more than a one-letter symbol.
3. A name that is nothing but such a token leaves no pattern to test, so its RECORD decides: it is
   a species where the same record carries enough other such names.

Whatever fails stays unfactored and is reported; nothing is guessed. Members carrying
`schema:value` are excluded and counted: in these records that property holds the nil token the
loader writes for a pinned variable it could not supply, so they are placeholders.

## What the second tool does

`draft_iadopt_variable_sets.py` reads the first tool's output (no database) and writes Turtle for
every property reported for 3 or more species, in three layers:

| layer | carries |
|---|---|
| `iop:VariableSet` | one `iop:hasApplicableProperty`, its `iop:hasApplicableObjectOfInterest` species, and its member variables (`ro:hasMember`, as the I-ADOPT documentation suggests) |
| `iop:Variable` | property x species, no unit: exactly one `iop:hasProperty` and one `iop:hasObjectOfInterest` |
| `cdi:RepresentedVariable` | that variable in ONE unit: `schema:unitText`, `qudt:hasUnit`, `qudt:hasQuantityKind`, the column names, instance and record counts; `skos:broader` to its variable |

So `Fe wt%` is a represented variable with unit `PERCENT` and quantity kind `MassFraction`, under
the variable "wt% element [Fe]", in the "wt% element" set. An isotope ratio is an
`iop:AsymmetricSystem` with `iop:hasNumerator` and `iop:hasDenominator`.

The quantity kind sits on the represented variable and NOT in `iop:hasProperty`. That is
deliberate: see "Relationship to I-ADOPT" below.

**IRI tokens are abbreviated from an authored table, not derived from the label.** A token
spelled out from the label is too long to read
(`1-sigma-error-of-X-ion-intensity-in-A-measured-on-Faraday-Cup`), so the tool's `ABBREV` table
holds one short token per property label (`1s-err-ion-inten-A-Faraday`). A variable's token is
that token with the species put where the table marks `{X}`, or appended where it marks none:
`Isot-Rat` and `128Xe/132Xe` give `Isot-Rat-128Xe-over-132Xe`. A represented variable adds a unit
token (`wt-pct-elem-Fe-wt-pct`). A property label that is NOT in the table falls back to its
spelled-out label and is counted in the report, so add a row when that count is not zero. Tokens
are asserted unique.

## How to run them

The first tool needs `psycopg2` (`pip install -r requirements-db.txt`) and connects with
`ADA_NAME` / `DB_2024_USER` / `DB_2024_PASSWORD` / `DB_2024_HOST` / `DB_2024_PORT`, as
`build_html_views.py --source ada2` does. The second needs nothing beyond the standard library.

```
python tools/draft_measured_variable_registry.py                 # measure and report
python tools/draft_measured_variable_registry.py --out docs/measured_variable_registry_draft.json
python tools/draft_iadopt_variable_sets.py                       # reads that draft; report only
python tools/draft_iadopt_variable_sets.py --out docs/measured_variable_sets_draft.ttl
```

Both outputs are in `.gitignore`: nothing reads them, and committed they would go stale whenever
the records change. Both are byte-identical across runs over the same records, from any working
directory. The JSON draft has three lists: `properties`, `variables` and `unfactored`.

## Measured results

**The corpus** (7,888 records):

| | count |
|---|---|
| records carrying `schema:variableMeasured` | 5,378 |
| records carrying a measured variable, not only placeholders | 1,185 |
| placeholder members excluded | 9,122 |
| measured-variable instances | 24,515 |
| distinct names | 1,965 |
| instances with no unit | 4,222 |
| instances with no informative description | 2,037 |

**The draft registry:**

| | count |
|---|---|
| names split into species and pattern | 1,280 (18,800 instances) |
| instances left unfactored | 5,715 |
| candidate properties | 1,199 (997 identified by description) |
| properties reported for 3 or more species | 69 (18,364 instances) |
| candidate RepresentedVariables | 2,407 |
| candidates seen in one record / in ten or more | 842 / 391 |
| species: elements / compounds / isotopes / ratios / labelled | 66 / 25 / 131 / 68 / 28 |

**The variable sets:**

| | count |
|---|---|
| variable sets | 69 |
| variables (property x species) | 1,168 |
| represented variables (x unit) | 1,201 (18,139 instances) |
| with a QUDT unit | 807 |
| with a specific quantity kind | 301 |
| with only `DimensionlessRatio` | 356 |
| variables reported in more than one unit | 33 |
| members left out, no species | 12 (225 instances) |

Two findings to carry forward:

- **The unit does not give the quantity kind.** `ppm` and `percent` do not say mass or amount, so
  QUDT offers only `DimensionlessRatio` for them. Only unit text that states the kind (`wt%`)
  yields a specific one.
- **Quantity kind can change the variable, not only its representation.** The common multi-unit
  case is a bare element column in both `wt%` and `at%`, which are different quantity kinds.

## Known limits

- **The species is the object of interest everywhere**, including for count rates, counting times
  and correction factors, whose object is arguably the signal or the measurement. A one-off
  keyword sort (not part of either tool) put about 15% of instances as a property of the sample,
  62% on the measurement side and 23% with no species at all.
- **The sample is not modelled.** `Fe wt%` does not say what the iron is in, so concentrations
  carry no matrix or denominator. It would have to come from the record.
- **The property label is the record's own description**, misspellings included ("Flouresence
  correction"), so two spellings of one property stay apart. 173 properties have exactly one
  species, usually because the description names it in words the split cannot remove.
- **Units are not normalised.** `um` and `micrometers` both occur; 49 (property, species) pairs
  appear in more than one unit; 95 represented variables carry unit text with no QUDT match.
- **Species are local draft entities**, linked to no external vocabulary.
- **`skos:broader` between the two variable layers is a placeholder.** Nothing standard links a
  represented variable to an I-ADOPT variable.
- **A token with a number of 10 or more that is not an isotope** (`Al3961`, `CO44`) is kept
  verbatim: it may be an emission line or a mass.
- **The split was checked by reading the species lists and the unfactored names**, not by
  reviewing every candidate.
- **The properties were not compared with the TAPP reported-property tables**, which organise the
  procedure side on the same property x species axis.

## Relationship to I-ADOPT

[I-ADOPT](https://github.com/i-adopt) publishes an ontology for decomposing a variable
(`https://w3id.org/iadopt/ont`, v1.1.0: 9 classes, 17 object properties), a set of pattern
decision records, and a corpus of 102 worked examples. The second tool was written after reading
`ontology` at `604a560`, `patterns` at `65cb468`, `Corpus` at `7893df3` and `terminologies` at
`615d527`. It uses the ontology's terms and none of its code or services.

**Used**

- `iop:VariableSet` with its `hasApplicable…` properties, for one property over many species.
- `iop:Variable`, `iop:Property`, `iop:Entity`, and `iop:AsymmetricSystem` for isotope ratios.
- `ro:hasMember` from set to variable, and `skos:broader` between variables.

**Deliberately different**

- **Property and quantity kind are kept apart.** I-ADOPT has one slot, `iop:hasProperty`, and 61
  of its 102 examples fill it with a QUDT quantity kind. Here the property is what the record
  says is reported and the quantity kind is a separate statement on the represented variable.
- **The unit is on the represented variable.** I-ADOPT leaves units out of a variable; its
  decision record on integrating them (011) is still pending, and one option it considers leaves
  the unit on the column, which is the arrangement used here.

**Not used:** `iop:hasMatrix` and `iop:hasContextObject` (the sample is not modelled),
`iop:Constraint` (free-text labels in the corpus, with the vocabulary question undecided),
`iop:StatisticalModifier` (the corpus models uncertainty two different ways), the catalogue of
terminologies, and the LLM decomposition service.

**Where it does not fit.** I-ADOPT excludes the method by design, and most of what ADA columns
report is measurement-side. The corpus has no analytical-geochemistry example; its two geology
entries are peak ground acceleration and strike of bedding.

**QUDT terms.** Every unit and quantity kind in the tool's `UNITS` table was checked against
I-ADOPT's unit-to-property lookup (`terminologies/data/unit2property/qudt.csv`) or its corpus,
except `FemtoA`, `NUM` and `UNITLESS`, which were confirmed only against the unit cache in
CDIF4EOSC's `cdif-repository-integrator`.

## Relationship to the other variable tools

- `draft_variable_registry.py` and `variable_similarity.py` (`docs/VARIABLE_SIMILARITY.md`) work
  on the procedure-side registries. These two work on the records.
- CDIF4EOSC's Leppard index holds per-dataset variables and links instance to instance. A
  RepresentedVariable layer is what it lacks, so ADA could contribute at both levels. Whether its
  same-dataset context helps disambiguate headers such as `T` or `Al (Z)` was not tested here.
