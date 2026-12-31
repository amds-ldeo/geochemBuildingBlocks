# Measured variables — drafting RepresentedVariables from what the records carry

**PROTOTYPE, report-only.** Two tools, `tools/draft_measured_variable_registry.py` and
`tools/draft_measured_represented_variables.py`, derive candidate RepresentedVariables from the
measured variables in ADA records and write those that name a species in CDIF's shape. Nothing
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

**A numeric index is factored the same way (2026-12-30).** `reflectance at measurement point 1 on
particle 47` and `... point 2 on particle 48` are one property reported once per point and
particle. A number in a description or a name pattern becomes `{index}` on the same evidence a
species needs: the text it leaves behind is shared by at least 3 texts that differ in nothing
else. Two labels differing in a number are left alone. Three limits on it:

- A number that is the same in every member stays as written (`lines 1-{index}`).
- A number inside a piece of chemistry is never an index: an isotope or ratio (`49Ti/47Ti`), a
  formula or a labelled token (`H2O`, `Mg2852`).
- **The index stays part of the VARIABLE, as the species does.** A pattern cannot tell a particle
  number from the mass number in `delta66Zn`, and only the first is safe to collapse. So the
  property count falls and the candidate count does not.

**Properties are keyed without regard to case**, so `time` and `Time` are one. The exception is a
name that is nothing but a possible species token, where `CO` is not `Co`.

**Each property and each candidate lists its `recordIds`**, the DOI of every record that carries
it, beside the count. That is what lets `variable_similarity.py --measured` ask whether one
DATASET carries two properties (`docs/VARIABLE_SIMILARITY.md`).

Whatever fails stays unfactored and is reported; nothing is guessed. Members carrying
`schema:value` are excluded and counted: in these records that property holds the nil token the
loader writes for a pinned variable it could not supply, so they are placeholders.

## What the second tool does

`draft_measured_represented_variables.py` reads the first tool's output (no database) and writes
Turtle for every candidate that names a species.

**The model.** A variable is three things, and CDIF's `cdifRepresentedVariable` building block
already has a slot for each, plus two for the representation:

| aspect | slot on `cdi:RepresentedVariable` | example |
|---|---|---|
| the property | `cdif:usesConcept` → a `skos:Concept` | `wt% element [Fe]` |
| the unit type: the kind of thing that is the CARRIER of the property the variable's value specifies, qualifies or quantifies | `cdif:measures` → a `cdi:UnitType` | Material |
| the quantity kind | `cdif:unitOfMeasureKind` | `quantitykind:MassFraction` |
| the unit | `cdif:describedUnitOfMeasure`, `cdif:simpleUnitOfMeasure` | `unit:PERCENT`, `wt%` |

A record's column would point at one with `cdif:isDefinedByRepresentedVariable`, which
`cdifInstanceVariable` already defines. Nothing here writes that link.

**The species is part of the property**, not a thing the variable is about:

| what is written | carries |
|---|---|
| a property FAMILY, where 3 or more species share one property | `skos:Concept`: `wt% element` |
| a property | `skos:Concept`, `skos:broader` its family if it has one, and the species: `draft:constituent` where the material carries the property (iron in `Fe wt%`), `draft:analyte` where the analysis does (the element a count rate concerns). A property carried by a RESULT names no species: the species is on the carrier. An isotope RATIO carries `draft:numerator` and `draft:denominator` instead: how a ratio is formed is a fact about the property, not about the variable |
| a represented variable | the property in ONE unit, with the four slots above, the column names, and instance and record counts |

So `Fe wt%` and the same property in ppm are two represented variables on one property. A property
reported for one or two species has no family, because a family of one declares nothing.

**Unit type is read as the carrier of the property** (Stephen, 2026-12-30), not as DDI-CDI's
"class of objects of interest" nor as I-ADOPT's object of interest. It is the working test for a
`FAMILY` row: ask what kind of thing HAS the property the value states. Iron mass fraction is
carried by the material; a count rate or a detection limit by the analysis; a ZAF correction
factor by the k-ratio it corrects.
It is also what decides `draft:constituent` against `draft:analyte`.

**Unit type and quantity kind are AUTHORED, because no record states either.** The tool's `FAMILY`
table gives each of the 69 multi-species properties a unit type and, where the label states one, a
quantity kind. There are three unit types:

| unit type | the property belongs to | examples |
|---|---|---|
| Material | the material analysed | a concentration, an isotope ratio, an ε or µ value |
| Analysis | one analytical measurement | a count rate, a counting time, a detection limit, an uncertainty |
| Result | a result the analysis produced: one value of another property | the absorption, atomic number and fluorescence corrections of an unknown k-ratio |

A property with no row carries no unit type and is counted. The quantity kind is the one the unit
text states (`wt%` says mass); failing that the one the label states (`abundance as weight
percent`, reported in `percent`); failing that whatever QUDT offers for the unit.

**IRI tokens are abbreviated from an authored table, not derived from the label.** A token
spelled out from the label is too long to read
(`1-sigma-error-of-X-ion-intensity-in-A-measured-on-Faraday-Cup`), so the tool's `ABBREV` table
holds one short token per property label (`1s-err-ion-inten-A-Faraday`). A property's token is
that token with the species put where the table marks `{X}`, or appended where it marks none:
`Isot-Rat` and `128Xe/132Xe` give `Isot-Rat-128Xe-over-132Xe`. A represented variable adds a unit
token (`wt-pct-elem-Fe-wt-pct`). `ABBREV_PATTERNS` covers the few label families that differ
only in a number (`voltage recorded for the cup at mass 53 ...` is `cup-volt-mass53`). A property
label that neither holds falls back to its spelled-out label and is counted in the report, so add
a row when that count is not zero. Tokens are asserted unique. Where a label already names an
element the species is still appended (`aluminum-Al`): the label is the record's wording and the
species is what the column name gave.

## How to run them

The first tool needs `psycopg2` (`pip install -r requirements-db.txt`) and connects with
`ADA_NAME` / `DB_2024_USER` / `DB_2024_PASSWORD` / `DB_2024_HOST` / `DB_2024_PORT`, as
`build_html_views.py --source ada2` does. The second needs nothing beyond the standard library.

```
python tools/draft_measured_variable_registry.py                 # measure and report
python tools/draft_measured_variable_registry.py --out docs/measured_variable_registry_draft.json
python tools/draft_measured_represented_variables.py             # reads that draft; report only
python tools/draft_measured_represented_variables.py --out docs/measured_represented_variables_draft.ttl
```

Both outputs are in `.gitignore`: nothing reads them, and committed they would go stale whenever
the records change. Both are byte-identical across runs over the same records, from any working
directory. The JSON draft has three lists: `properties`, `variables` and `unfactored`.

**One snapshot of the Turtle IS committed**, so that it can be cited and read without database
access: [`measured_represented_variables_snapshot_2026-12-29.ttl`](measured_represented_variables_snapshot_2026-12-29.ttl),
a byte-for-byte copy of the tool's output over the records as they stood on 2026-12-29
(19,455 triples, 1,465 represented variables). It is dated because it is expected to go stale;
nothing reads it and no tool rewrites it. Replace it with a new dated copy, never edit it.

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
| candidate properties | 854 (685 identified by description); 856 before two descriptions were corrected, 1,199 before index and case factoring |
| properties that are a numbered series | 25 (355 index values, 456 instances) |
| properties reported for 3 or more species | 77 (18,476 instances) |
| candidate RepresentedVariables | 2,395 |
| candidates seen in one record / in ten or more | 838 / 392 |
| species: elements / compounds / isotopes / ratios / labelled | 66 / 25 / 131 / 68 / 28 |

**The Turtle:**

| | count |
|---|---|
| property families (3 or more species) | 74 |
| properties (label x species) | 1,356 (1,144 in a family) |
| represented variables (property x unit) | 1,465 (18,800 instances) |
| unit type Analysis | 640 (11,241 instances) |
| unit type Material | 538 (3,544 instances) |
| unit type Result | 78 (3,546 instances), on 26 result unit types |
| no unit type: the property has no `FAMILY` row | 209 (469 instances) |
| a specific quantity kind | 684 (8,854 instances) |
| only `DimensionlessRatio` | 301 (5,476 instances) |
| no quantity kind | 480 (4,470 instances) |
| with a QUDT unit | 864 |
| properties whose units give different quantity kinds | 34 |
| candidates left out, no species | 930 (5,715 instances) |

264 represented variables (661 instances, under 4%) have no unit type. They belong to the 167
property labels with one or two species, and to the 8 families that index factoring created
(`cup-volt-mass`, `volt-mass`, five `<El>-conc-line`, `sig-conc-lines`), which have no `FAMILY`
row yet.

Three findings to carry forward:

- **Most of what the columns report belongs to the measurement, not the material.** Of the 18,800
  instances, 79% sit on the Analysis unit type and 18% on Material.
- **The unit does not give the quantity kind.** `ppm` and `percent` do not say mass or amount, so
  QUDT offers only `DimensionlessRatio` for them. Only unit text or a label that states the kind
  (`wt%`, `weight percent`) yields a specific one.
- **Quantity kind can change the property, not only its representation.** A bare element column
  in both `wt%` and `at%` is two properties under this model; a concentration in `wt%` and `ppm`
  may be one whose `ppm` basis is unstated. Both cases are in the 34, left as one concept.

**Identifiers (2026-12-30).** Every IRI the Turtle tool writes is under
`https://w3id.org/geochem/variable/`, the base `draft_variable_registry.py` uses for the
procedure parameters; nothing resolves there yet. The two lists share `unitType/analysis`, one
node with one definition, and nothing else: the measured properties sit in the scheme
`measuredProperties`, because `properties` is the procedure parameters' scheme. Read together
the two files parse to 25,414 triples and 1,738 represented variables with no clash. The draft
terms (`draft:constituent`, `draft:analyte`, `draft:numerator`, `draft:denominator`, `draft:resultOf`) moved with the base, to
`https://w3id.org/geochem/variable/terms/`. Each property and family carries its `skos:prefLabel`
again as `rdfs:label`, and a `skos:note`: EMPTY, a slot for content a person adds later, as
the procedure-parameter properties do, except the six the tool's `NOTES` table fills. The dated snapshot predates all of this and keeps the
old base.

**Analyte, and correction factors (2026-12-30).** Of the 1,431 properties, 647 name their
species with `draft:analyte`, 544 with `draft:constituent` and 240 are ratios. The rule is the
unit type: `analyte` where the `FAMILY` row says Analysis. 156 of the 544 have no `FAMILY` row
and keep `constituent` only because nothing says otherwise.

The three EPMA correction families (`abs-corr`, `Z-corr`, `fluor-corr`: 78 properties, 3,546
instances) now state `quantitykind:DimensionlessRatio` and sit under a parent concept,
`propertyFamily/correction-factor`, so that a reader can tell a correction from a measurement
without reading labels. `PARENTS` in the tool is the authored table for such concepts. That
paragraph is superseded by the next one for everything but the quantity kind and the parent.

**A correction factor is carried by the k-ratio it corrects (Stephen, 2026-12-31).** The three
families are now three PROPERTIES, `property/abs-corr`, `property/Z-corr` and
`property/fluor-corr`, in place of 78 per-element ones and their three families. The element
moved to the carrier: the variable `C (A)` uses `property/abs-corr` and measures the unit type
`unitType/result/unk-k-rat-C`, which is `skos:broader` the new `unitType/result` and
`draft:resultOf` the property `property/unk-k-rat-C`, where `draft:analyte` names carbon. So
there are 26 result unit types, one per element, each shared by its three corrections.
`RESULT_CARRIER` in the tool is the authored table. The count of properties falls from 1,431 to
1,356: 569 `draft:analyte`, 544 `draft:constituent`, 240 ratios, 3 with no species.

**Which k-ratio, and which way the factors run, was MEASURED, and the first reading of the
direction was wrong.** The files carry two k-ratios per element. `NOTES` in the tool states both
in the `skos:note` of their families:

| label | numerator | denominator |
|---|---|---|
| raw k-ratio, `Ix/Istd` | intensity of the element's line on the unknown | intensity of the same line on the standard that was measured |
| unknown k-ratio, `Ix/Ipure` | the same | the intensity the pure element would give: seldom measured, it is the raw k-ratio times the standard k-factor (mass fraction of the element in the standard over its ZAF correction there) |

Three University of Arizona files fetched from the archive (`10.60707/07wx-9c57`, `hksv-r156`,
`zz0q-3p11`; only the tabular CSV of each, by range request) give, over the 480 values with
wt% >= 1:

| tested against the reported wt% | median ratio | range |
|---|---|---|
| 100 x (Ix/Ipure) / (Z x A x F) | 1.000 | 0.975 to 1.017 |
| 100 x (Ix/Ipure) x Z x A x F | 0.59 to 0.78 by file | 0.23 to 1.09 |
| 100 x (Ix/Istd) x Z x A x F | 1.8 to 2.6 by file | 0.68 to 12.0 |

So the carrier is the unknown k-ratio, and the factors DIVIDE: these files report how the
matrix changes the intensity relative to the pure element (`Ix/Ipure = C x Z x A x F`). The
Probe for EPMA manual prints the reciprocal, one factor that multiplies, and reading that
convention into these files predicted concentrations 22 to 41 percent low. All three files are
one laboratory's; the other 64 records were not opened. The standard k-factor, the link between
the two k-ratios, is not among the measured variables.

**What this leaves for a `VariableRelationship`.** The carrier now says what a correction
corrects, so that link no longer needs one. The chain raw k-ratio -> unknown k-ratio -> mass
fraction still has no statement, nor does any uncertainty or detection limit say which result it
qualifies; `docs/VARIABLE_RELATIONSHIP_HANDOVER.md` is the proposal for that, and in a dataset
record the existing `cdif:role: Attribute` and `cdif:qualifies` on the instance variable can say
it.

**Quantity kinds for the concentration families (2026-12-31).** "Concentration" and "abundance"
name no quantity kind. The records use "concentration" for a mass ratio (ppm, wt%), a gas volume
per gram and a count of atoms per gram, and "abundance" for a mass fraction, a mole fraction and
an absolute amount in mol; "abundance in wt%" and "concentration of sample" in wt% are the same
quantity. So each family is read from what its label and unit say the amount is divided by:

| family | unit | quantity kind | variables (instances) |
|---|---|---|---|
| `calc-conc-ppm` | ppm | `MassFraction` | 120 (695) |
| `conc-aliq-ICP` | ppm | `MassFraction` | 11 (44) |
| `conc-sam` | wt%, ppm | `MassFraction` | 11 (44) |
| five emission-line families, and the single-line properties of the same shape (`Fe-conc-line`, `Co-conc-line2286`) | ppm | `MassFraction` | 25 (105) |
| `conc-cm3g-Counter` | 10-8 cm3/g | `AmountOfSubstancePerUnitMass` | 6 (12) |
| `1s-tot-err-conc-cm3g-Counter` | 10-8 cm3/g | `AmountOfSubstancePerUnitMass` | 6 (12) |
| `1s-unc-conc` | none stated | `AmountOfSubstancePerUnitMass` | 3 (8) |

Three calls in that table are arguable, and each is stated beside `FAMILY` in the tool:

- **ppm is read as a mass ratio.** A ppm is a ratio, so it cannot be a per-volume concentration,
  and geochemistry means mass unless it says ppmv or ppma. Not checked for the two families
  measured on a SOLUTION (`calc-conc-ppm`, `conc-aliq-ICP`), where a laboratory may write ppm for
  mg/L.
- **A gas volume per gram is an amount per mass**, not QUDT's kind for the bare unit,
  `SpecificVolume`, which is the volume a material itself occupies. The same technique reports
  mol/g in other records.
- **An absolute uncertainty takes the kind of what it qualifies.** `1s-unc-conc` states no unit;
  one file (`10.60707/1dst-en63`) shows a concentration of 3.50E+10 beside an error of 6.57E+08.

The emission-line tokens come from `ABBREV_PATTERNS`, which `FAMILY` cannot name, so they have a
row in a new `FAMILY_PATTERNS`. That row also gave those 25 variables the Material unit type.
One of them, `Ca-conc-line-Ca3179`, is recorded in `gram` in four instances and is `MassFraction`
all the same: the label says concentration and the record's unit contradicts it.

**The concentration properties outside the families** (one or two species each) take the kind of
the family they are a twin of: 21 more ppm variables are `MassFraction` (the other line-based
and aliquot properties, and `conc-ICP`) and 7 are
`AmountOfSubstancePerUnitMass` (the Faraday-cup twins of the two Counter families, and the
atoms/g properties). `FAMILY` therefore now holds rows for properties that are not families; it
is keyed by token, not by species count. All told, of the 214 concentration variables (999
instances), 188 are `MassFraction` and 22 `AmountOfSubstancePerUnitMass`.

**Four are deliberately left without a kind**: `sig-conc-lines` (three variables) and
`sig-of-sig-conc-lines-1-125`. Each is one column that holds a signal in fA on some lines of the
file and a concentration in mol/g on others, so two quantities share the variable and no one
kind is true of it.

**Corrected descriptions (Stephen, 2026-12-31).** A property label is the record's description,
and the draft tool now reads three of them differently from how the records write them.
`DESCRIPTION_FIXES` holds two, keyed by column name and description so a fix cannot reach
another column: the `ExtCal.Average 140Ce (KED)` column is described in six records as
"calculated concentraions of 140Ca in ppm" and the `Ce` column in six others as "... of Ca in
ppm"; both name calcium on a cerium column. `DESCRIPTION_SPELLING` corrects "concentraions"
wherever it occurs, to the singular "concentration": a species has one concentration at a time. 695 instances are affected (683 by the spelling alone), and the summary
counts them. The two cerium properties had stood apart from their family because the species
in the description did not match the column; they are now members of `calc-conc-ppm`, which is
"calculated concentration of {species} in ppm". **The records themselves are unchanged** and
still say calcium: that is a correction for whoever holds them, not something this draft can
make.

## Known limits

- **The `FAMILY` rows are a first reading, unreviewed.** Putting an uncertainty or a detection
  limit on the Analysis rather than on the Material is the arguable call among them.
- **How a property is composed is barely stated.** `draft:constituent`, `draft:numerator` and
  `draft:denominator` are draft terms; nothing standard covers them. For a concentration only the
  constituent is written: `Fe wt%` does not say mass of iron over mass of what.
- **Candidates with no species are left out**, 930 of them. The model does not exclude them — a
  property needs no species — but they are 612 more property labels with no authored token.
- **What an index IS is not decided.** The 25 series index a particle and a measurement point,
  a mass, an emission line, an aliquot, a pixel size and, in `delta{index}Zn`, an isotope. The
  last is a species the species rule missed. 125 labels still match another once digits are
  masked: series of two, and labels differing in an isotope.
- **The property label is the record's own description**, misspellings included ("Flouresence
  correction"), so two spellings of one property stay apart, except for the three corrections
  described above. 121 properties have exactly one
  species, usually because the description names it in words the split cannot remove.
- **The one- and two-species properties are the noisy end, and the Turtle repeats their errors.**
  A property split by a number the description carries (`voltage recorded for the cup at mass
  53 ...`, one per mass) is now one where three or more share the wording. Some descriptions contradict their column
  (`140Ce/144Nd ratio` on a `146Nd/152Sm` column, `measurement of 109Bi isotope` on `209Bi`), and
  a typo makes a second property (`{species}( ratio measured on Counter`). Nothing corrects them.
- **Units are not normalised.** `um` and `micrometers` both occur; 49 (property, species) pairs
  appear in more than one unit; 169 represented variables carry unit text with no QUDT match.
- **Species are local draft entities**, linked to no external vocabulary.
- **A token with a number of 10 or more that is not an isotope** (`Al3961`, `CO44`) is kept
  verbatim: it may be an emission line or a mass.
- **The split was checked by reading the species lists and the unfactored names**, not by
  reviewing every candidate.
- **The properties were not compared with the TAPP reported-property tables**, which organise the
  procedure side on the same property x species axis.

## Checked against CDIF's schema

Every represented variable in the Turtle, rewritten as a JSON-LD node, validates against the
vendored `cdifRepresentedVariable` schema (`snapshot-2026-12-16`): 1,465 nodes, 0 errors, with a
deliberately wrong node failing as a control. That checks the SHAPE of the five slots. It says
nothing about whether a unit type or quantity kind is the right one.

## Why not I-ADOPT

[I-ADOPT](https://github.com/i-adopt) publishes an ontology for decomposing a variable
(`https://w3id.org/iadopt/ont`, v1.1.0), a set of pattern decision records, and a corpus of 102
worked examples. The second tool first wrote its output in I-ADOPT terms
(`tools/draft_iadopt_variable_sets.py` in git history): the species as `iop:hasObjectOfInterest`
of an `iop:Variable`, an isotope ratio as an `iop:AsymmetricSystem`, one `iop:VariableSet` per
multi-species property. That rendering was dropped on 2026-12-29, for these reasons:

- **The species is not what carries the property.** A concentration is a property of the
  material. I-ADOPT's reading makes the object of interest the species, or a species-in-matrix
  system, and puts the numerator and denominator on the variable. Here they belong to the
  property.
- **Property and quantity kind share one slot.** I-ADOPT has only `iop:hasProperty`, and 61 of its
  102 examples fill it with a QUDT quantity kind.
- **There is no unit.** Its decision record on integrating units (011) is still pending.
- **It excludes the method by design**, and most of what ADA columns report is measurement-side.
  The corpus has no analytical-geochemistry example; its two geology entries are peak ground
  acceleration and strike of bedding.

Reviewed at `ontology` `604a560`, `patterns` `65cb468`, `Corpus` `7893df3` and `terminologies`
`615d527`.

**QUDT terms.** Every unit and quantity kind in the tool's `UNITS` and `FAMILY` tables was checked
against I-ADOPT's unit-to-property lookup (`terminologies/data/unit2property/qudt.csv`) or its
corpus, except `FemtoA`, `NUM` and `UNITLESS`, which were confirmed only against the unit cache in
CDIF4EOSC's `cdif-repository-integrator`.

## Relationship to the other variable tools

- `draft_variable_registry.py` and `variable_similarity.py` (`docs/VARIABLE_SIMILARITY.md`) work
  on the procedure-side registries. These two work on the records.
- CDIF4EOSC's Leppard index holds per-dataset variables and links instance to instance. A
  RepresentedVariable layer is what it lacks, so ADA could contribute at both levels. Whether its
  same-dataset context helps disambiguate headers such as `T` or `Al (Z)` was not tested here.
