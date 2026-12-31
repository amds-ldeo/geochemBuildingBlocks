# Variable similarity — finding one concept under two labels

**PROTOTYPE, report-only.** Two tools, `tools/variable_similarity.py` and
`tools/embed_variable_texts.py`, rank pairs of logical variables that may be the same concept
under different labels. Nothing consumes their output: no schema reads it, neither is a stage of
`regenerate.py`, and no workflow runs them. Every number below was measured on 2026-12-29;
re-measure before quoting one.

## The question it answers

`tools/draft_variable_registry.py` groups the six per-technique registries on the EXACT label
(`schema:name`, the workbook's Metadata Item). That finds one label carrying several definitions.
It cannot find the opposite: several labels carrying one meaning, because exact matching sees
`Sample Holder`, `Sample Mount` and `Sample Mounting Method` as three unrelated strings.

`variable_similarity.py` takes that tool's logical variables as its nodes — it calls
`load_defs()`, so the two cannot disagree about what a variable is — and scores every pair.
285 labels (275 live, 10 retired) give 40,470 pairs.

## What it measures

| signal | how | finds |
|---|---|---|
| label | character-trigram TF-IDF cosine over the two labels | near-identical names |
| definition wording | word and bigram TF-IDF cosine over the definitions | shared phrasing |
| embedding (optional) | cosine over `nomic-embed-text-v1.5` vectors of label + definition | shared meaning in different words |
| techniques carrying both | count of techniques whose registry defs include both labels | deliberate siblings |

The last row is not a score and discriminates better than any of them. Two labels a technique
carries side by side are usually distinct on purpose (`Collision Gas Flow Rate` and
`Reaction Gas Flow Rate`). Two that no technique carries together show the
complementary-distribution signature of one concept named twice. The output is ordered on it:

1. live pairs no technique carries together,
2. pairs involving a label no current workbook carries (retired),
3. pairs some technique carries together.

A pair is kept when any one signal flags it. The embedding signal uses mutual rank, not a
threshold: each label must be within the other's three nearest (`--mutual-k`), above a floor of
0.80 (`--min-emb`). An absolute cosine threshold does not work on these vectors — the median pair
scores 0.687 and the 99th percentile only 0.832, so same-topic pairs crowd the useful ones.

## How to run it

**Lexical pass.** Needs `numpy` on top of `requirements.txt`; numpy is not pinned there because
nothing gated uses it.

```
python tools/variable_similarity.py                                   # report only
python tools/variable_similarity.py --out docs/variable_similarity_candidates.sssom.tsv
```

**Embedding pass.** `embed_variable_texts.py` needs `fastembed`, which brings onnxruntime and its
own numpy. Install it in a SEPARATE virtual environment, never into the one the generators use:
the generator pins are exact because their output is committed and diffed. The first run downloads
the model from Hugging Face, about 520 MB. The paths below are Windows; the interpreter is under
`<venv>/bin/` on Linux and macOS.

```
python -m venv <venv>
<venv>/Scripts/python -m pip install fastembed==0.10.0

python tools/variable_similarity.py --top 0 --dump-texts <texts.json>
<venv>/Scripts/python tools/embed_variable_texts.py <texts.json> <vectors.npz> --cache-dir <dir>
python tools/variable_similarity.py --vectors <vectors.npz> \
    --out docs/variable_similarity_candidates.embedding.sssom.tsv
```

The `.npz` carries the node ids beside the vectors. `variable_similarity.py` exits 1 if they do
not match the node list the registries give now, so re-run all three steps after any registry
change. A count check alone would accept a file whose rows are in another order, and every score
would then be a real cosine between the wrong two variables.

## Reading the output

Both files are [SSSOM](https://mapping-commons.github.io/sssom/) TSV. The embedding file is a
superset: it holds every pair the lexical pass flags plus the embedding-only ones.

| column | |
|---|---|
| `subject_id`, `object_id` | the PROPOSED `ada:variable/<name>` ids of `draft_variable_registry.py`. They are minted nowhere |
| `predicate_id` | always `skos:relatedMatch` |
| `mapping_justification` | `semapv:LexicalMatching`, or `semapv:SemanticSimilarityThresholdMatching` when the embedding flagged the pair |
| `similarity_score` | embedding cosine in the embedding file, definition-wording cosine in the lexical one |
| `comment` | which signals flagged it, the other two scores, the mutual rank, and how many techniques carry both |

**A score ranks; it does not assert.** `Background Count Time` (the laser gas blank) and
`Background Counting Time` (EPMA off-peak counting) are mutual nearest neighbours at 0.89 and are
different measurands. Of 16 pairs whose definitions were read against each other, 7 looked like
one concept, 6 were clearly different and 3 were arguable. Promote a row to `skos:closeMatch` or
`skos:exactMatch` only after reading both definitions.

Measured results:

| | lexical | with embeddings |
|---|---|---|
| pairs kept | 114 | 287 |
| live, no technique carries both | 35 | 80 |
| involving a retired label | 19 | 29 |
| some technique carries both | 60 | 178 |

Retired labels are kept as nodes on purpose, as the check that the ranking works at all: each of
the 10 has a first- or second-nearest neighbour at 0.90 or above, and `Analyte Estimation Method` lands
on `Target Species Estimation Method`, a rename the registry prototype already documents.

## The same pass over the measured variables

`--measured docs/measured_variable_registry_draft.json` takes the nodes from the PROPERTIES of
the measured-variable draft (`docs/MEASURED_VARIABLES.md`) instead of the registries: 856
properties against 285 labels. Run 2026-12-30.

```
python tools/variable_similarity.py --measured docs/measured_variable_registry_draft.json \
    --top 0 --dump-texts <texts.json>
<venv>/Scripts/python tools/embed_variable_texts.py <texts.json> <vectors.npz> --cache-dir <dir>
python tools/variable_similarity.py --measured docs/measured_variable_registry_draft.json \
    --vectors <vectors.npz> --min-def 2 --min-name 2 \
    --out docs/variable_similarity_candidates.measured.embedding.sssom.tsv
```

Four things differ from the registry run, and they change what a row means:

- **The properties are embedded, not the 2,395 candidate variables.** The candidates differ
  mostly by species or index, which a text model reports as near-identical. `{species}` is
  written `X` and `{index}` is written `N`.
- **There is no definition.** 687 of the 856 labels ARE the record's description of the column.
  The text embedded is the label, the column-name templates and the units.
- **`--min-def 2 --min-name 2` switches the lexical flags off.** Left on, the "definition
  wording" score compares column names and units and flags 4,205 pairs.
- **The context is the RECORD, not the technique.** Two properties in one dataset are two
  columns of one deposited table: deliberate siblings, the counterpart of two labels in one
  technique's workbook. Technique would not do, because two laboratories describing one column
  in different words land in the same technique, and that is the pair worth finding. The draft
  lists each property's record DOIs (`recordIds`) for this.

**Result: 810 pairs.**

| | pairs | a sample of 30, taken evenly through the ranking |
|---|---|---|
| no record carries both | 450 | 11 one property, 7 one property at another index, 6 different, 6 arguable |
| some record carries both | 360 | 0 one property |

Record co-occurrence discriminates: every sampled pair found together in one dataset was a pair
of siblings. They are a value and its error, an X and a Z coordinate, a sample and its blank,
one ratio under two normalisations, a standard error and a standard deviation. So the review
queue is the 450.

"Another index" means the two labels differ in something the draft does not factor: a sample
name (`... of aggregate sample OREX-...`), a gas (`Number of cycles for the argon analysis` /
`... neon analysis`), an element written as a word. The different pairs in the 450 are mostly
one emission line against two (`Mn concentration based on Mn 2576 A line` / `X concentration
based on Mn2576 and Mn2605 lines`). The score ranks; it does not assert, here as above.

**Before the draft factored a numeric index, this pass found that first.** Run over the 1,199
properties the draft then had, 364 of 1,125 pairs differed only in a number and 28 only in case
or punctuation, and 959 shared a technique, which showed technique does not discriminate. The
draft tool now factors the index and ignores case, which is the 1,199 to 856. 14 pairs
differing only in punctuation or a number remain among the 450: a series of one or two is not
factored.

The median pair scores 0.739 and the 99th percentile 0.884.

## Comparing the two lists

`--cross docs/variable_registry_draft.json`, with `--measured`, compares the measured
properties AGAINST the procedure-parameter properties and keeps only pairs with one of each:
856 x 273 = 233,688 pairs. Run 2026-12-30. Dump the texts and embed them with the same two
options, because the node list is both lists together.

```
python tools/variable_similarity.py --measured docs/measured_variable_registry_draft.json \
    --cross docs/variable_registry_draft.json --vectors <vectors.npz> \
    --min-def 2 --min-name 2 \
    --out docs/variable_similarity_candidates.cross.embedding.sssom.tsv
```

- The parameter nodes are read from the draft, not from the registries, so they carry the ids
  that draft mints and a split label is the two properties it was decided to be.
- Each node's neighbours are ranked WITHIN THE OTHER LIST. Ranked over everything, a node's
  nearest three are its own list's near-duplicates and no cross-list pair is ever mutual.
- There is no shared context to count: one list knows records, the other techniques.
- Both lists' ids are under `https://w3id.org/geochem/variable/` (`gv:`). The measured ids are
  `gv:measuredProperty/...`, built from the label, and are not nodes of the Turtle.

**Result: 156 pairs, all read.** 107 measured labels against 76 parameter properties.

| reading | pairs |
|---|---|
| one property | 16 |
| arguable | 32 |
| different | 108 |

**The two lists barely overlap.** The 16 land on 11 parameter properties: `Sample Mass`,
`Sample Aliquot Mass or Volume`, `Sample Dimensions`, `Sample Temperature`, `Chamber
Pressure`, `Peak Counting Time`, `Beam Dwell Time Per Pixel`, `Mass Resolution Setting`,
`Counting Statistics Error`, `Detection Limit` and `Goodness-of-Fit or Dispersion Statistic`.
They are facts about the sample or the session, and quality statistics the workbooks key as
reported properties. Nothing a dataset reports about its chemistry (a concentration, a ratio,
a count rate) has a counterpart among the procedure parameters, which is as it should be.

The arguable pairs are mostly one quantity at two scopes or in two forms: `Detection limit (3
sigma)` / `EDS Detection Limit`, `power of the laser` / `Laser Energy`, `Sample ID during
isotopic analysis` / `Sample Persistent Identifier`. The different pairs share a word and
nothing else: `Peak x-ray count rate` / `Peak Counting Time`, `Reflectance at corresponding
wavelength` / `Reflectance Standard`, `voltage recorded for mass N` / `X-ray Power`.

Cross-list scores are lower than within either list: the median pair is 0.665, the 99th
percentile 0.767 and the best pair 0.89. So the 0.80 floor binds here, where within a list the
mutual rank does the work.

**The label pass finds a few the embedding misses.** A one-word column name has too little
text to be anyone's nearest neighbour: `Mount` / `Sample Mount`, `preparation` / `Sample
Preparation Method`, `Number of cycles` / `Number of Cycles per Block` and `Temperature` /
`Sample Temperature` are flagged by label similarity alone (run with `--min-emb 2` and the
default `--min-name`, 77 pairs).

## Known limits

- **Vocabulary concepts are not nodes.** Most `registry/vocab` concepts carry a label and no
  definition, which leaves nothing to compare.
- **Units and data types are not in the embedded text**, only label and definition. Only 19 of
  the 275 live labels carry a unit as a `const` in their registry def.
- **The 24 labels with unresolved definition conflicts** are embedded with all their variant
  definitions concatenated, so their scores blend several readings.
- **The outputs are not gated and not regenerated.** If they are committed they will go stale
  silently when the registries change.

## Relationship to CDIF4EOSC `cdif-repository-integrator`

[CDIF4EOSC](https://github.com/CDIF4EOSC) publishes
[`cdif-repository-integrator`](https://github.com/CDIF4EOSC/cdif-repository-integrator)
(Apache-2.0), a CLI suite for cross-repository variable discovery built on
[`codata/cdif-leppard`](https://huggingface.co/codata/cdif-leppard), a precomputed index of 1.68
million variables harvested from Hugging Face, Kaggle, Dataverse and OpenML. These two tools were
written after reviewing that repository at commit `c114f9b` (2026-12-28). They borrow its
technique and conventions and share none of its code or infrastructure.

**Taken from it**

- The recipe: embed each variable's name and description, and treat nearest neighbours as
  candidate links between variables that are named differently.
- The model and library: `nomic-ai/nomic-embed-text-v1.5` through `fastembed`, as in its
  `cli/build_cdif_gnn.py`.
- The mapping policy stated in its `AGENTS.md`: machine-predicted mappings are
  `skos:relatedMatch` in SSSOM, and a similarity score decides ranking, not equivalence.

**Deliberately different**

| | `cdif-repository-integrator` | here |
|---|---|---|
| corpus | 1.68M variables from public repositories | 285 gBB registry labels |
| node text | name, unit, description, data type | label and definition |
| task prefix | `search_document:` / `search_query:` (asymmetric retrieval) | `clustering:` (symmetric similarity) |
| graph propagation | two rounds over same-dataset and nearest-neighbour edges (`H_gnn`) | none |
| co-occurrence | pulls variables of one dataset TOGETHER, as context | evidence that two labels are DISTINCT |
| selection | cosine threshold (0.72 by default for linking) | mutual rank, then human review |
| asserted relation | `schema:sameAs` in generated CDIF | `skos:relatedMatch` only |
| justification term | proposes `cdif:AIPredictionMatching` | published `semapv:` terms |
| runtime | Elasticsearch, Qdrant, Ollama, the Leppard index | numpy, plus fastembed for one step |

Three of those differences have consequences:

- **The vectors are not interchangeable with Leppard's.** The model is the same but the task
  prefix differs, so a vector written here cannot be compared with a row of its `H_raw`.
- **Co-occurrence is used in the opposite direction.** In a corpus of uncurated column names,
  what a variable is measured beside disambiguates it. In a curated registry, two labels in one
  workbook were put there as two things. Its propagation step was not tried here.
- **No `sameAs`.** Its published example links a sub-basin identifier to a survey question at
  0.75 cosine as `schema:sameAs`; the `Background Count Time` pair above is the same hazard in
  this corpus, which is why nothing here asserts more than `skos:relatedMatch`.

**Not used:** the Leppard index, its Elasticsearch knowledge base, its LLM description
restoration, its join and SPARQL workflow, its MCP server, and its proposed `semanticCroissant`
building block and `cdif:` AI vocabulary.
