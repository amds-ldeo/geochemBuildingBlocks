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
