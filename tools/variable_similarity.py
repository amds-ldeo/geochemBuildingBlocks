#!/usr/bin/env python
"""PROTOTYPE: rank pairs of logical variables that may be ONE concept under two labels.

Report-only. NOTHING consumes its output, no schema changes, it is not a stage of
`regenerate.py` and no workflow runs it. Read docs/VARIABLE_SIMILARITY.md before trusting a row.

`draft_variable_registry.py` groups the per-technique registry `$defs` on their EXACT label, so
it finds one label with several definitions. This asks the opposite question, which exact
matching cannot: DIFFERENT labels with one meaning (`Sample Holder` / `Sample Mount` /
`Sample Mounting Method`). The nodes are that tool's logical variables, read live through
`load_defs()`, so the two cannot disagree about what a variable is.

Three signals, each reported per pair:

  label               character-trigram TF-IDF cosine over the two labels
  definition wording  word and bigram TF-IDF cosine over the definitions
  embedding           cosine over vectors from `embed_variable_texts.py` (optional, --vectors)

and one structural fact that turned out to discriminate better than any score: HOW MANY
TECHNIQUES CARRY BOTH LABELS. Two labels a technique carries side by side are usually deliberate
siblings (`Collision Gas Flow Rate` / `Reaction Gas Flow Rate`); two that no technique carries
together are the complementary-distribution signature of one concept named twice. The output is
ordered on that, not on score alone.

A SCORE RANKS, IT DOES NOT ASSERT. `Background Count Time` (the laser gas blank) and
`Background Counting Time` (EPMA off-peak counting) are mutual nearest neighbours at 0.89 and
are different measurands. Every row is therefore written as `skos:relatedMatch`.

Usage:
    python tools/variable_similarity.py                       # lexical pass, report only
    python tools/variable_similarity.py --out <file.sssom.tsv>
    python tools/variable_similarity.py --dump-texts <texts.json>      # input for the embedder
    python tools/variable_similarity.py --vectors <vectors.npz> --out <file.sssom.tsv>

    # the same passes over the PROPERTIES of the measured-variable draft; see
    # load_measured_nodes() for what stands in for a definition there, and why the lexical
    # flags are switched off
    python tools/variable_similarity.py --measured docs/measured_variable_registry_draft.json \
        --vectors <vectors.npz> --min-def 2 --min-name 2 --out <file.sssom.tsv>

    # the measured properties AGAINST the procedure-parameter properties: one of each per pair
    python tools/variable_similarity.py --measured docs/measured_variable_registry_draft.json \
        --cross docs/variable_registry_draft.json --vectors <vectors.npz> \
        --min-def 2 --min-name 2 --out <file.sssom.tsv>

Needs numpy, which requirements.txt does not pin because nothing gated uses it.
"""
import argparse
import collections
import io
import json
import math
import re
import sys

import numpy as np

import draft_variable_registry as dvr

_STOP = set("""a an and are as at be been both but by can each either for from had has have how if
in into is it its may more must no none not of on one only or other over per rather same see so
some such than that the their then there these they this those to under use used using was were
what when where whether which while who with would record recorded describe described field
fields value values e g i""".split())

_COLUMNS = ("subject_id", "subject_label", "predicate_id", "object_id", "object_label",
            "mapping_justification", "similarity_score", "similarity_measure", "comment")


def load_nodes():
    """One node per distinct label, live or retired, from the six registry collections."""
    by = collections.defaultdict(list)
    for d in dvr.load_defs():
        if d["name"]:
            by[d["name"]].append(d)
    nodes = []
    for name in sorted(by):
        rows = by[name]
        live = [r for r in rows if r.get("live", True)]
        # A label no current workbook carries is KEPT, flagged retired: pairing it with its live
        # successor is the cheapest check that the ranking works at all.
        use = live or rows
        variants = collections.Counter(r["definition"] for r in use if r["definition"])
        nodes.append({
            "id": "ada:variable/" + dvr._camel(name),
            "name": name,
            "definitions": [d for d, _ in variants.most_common()],
            "tapps": sorted({r["tapp"] for r in use}),
            "retired": not live,
        })
    return nodes


def load_measured_nodes(path):
    """One node per PROPERTY of the measured-variable draft, for --measured.

    The properties, not the candidate variables: the 2407 candidates differ mostly by species
    (`Fe wt%`, `Mg wt%`), which any text model reports as near-identical and which says nothing.
    A property has the species factored out to `{species}`, written `X` in the text embedded.

    A measured property has NO DEFINITION apart from its label -- 997 of the 1199 labels ARE the
    record's own description of the column. What stands in for the definition here is what else
    the records say: the column-name templates and the units. So the "definition wording" score
    of a measured pair compares column names and units, which is a weaker thing than comparing
    two definitions, and the embedding carries most of the weight.

    `tapps` holds the RECORDS (dataset DOIs) that carry the property, not its techniques. Two
    properties in one record are two columns of one deposited table, which is the measured
    counterpart of two labels in one technique's workbook: deliberate siblings, review group 2.
    Technique would not do: two laboratories describing one column in different words land in
    the same technique, and that is exactly the pair worth finding. So "techniques carrying
    both" in the output reads "records carrying both" for this input.

    A numbered series the draft factored is written with `N` where the number was.
    """
    import draft_measured_represented_variables as dmrv

    doc = json.load(io.open(path, encoding="utf-8"))
    if doc["properties"] and "recordIds" not in doc["properties"][0]:
        sys.exit("%s predates recordIds; re-run draft_measured_variable_registry.py --out" % path)
    nodes, seen = [], set()
    for prop in doc["properties"]:
        label = prop["property"]
        # One label can be two entries, one taken from a description and one from a column
        # name (10 labels today), so the source is part of the identity.
        # `measuredProperty/`, not `property/`: these 856 labels are not the nodes the Turtle
        # tool writes (it writes one property per label AND species), so they must not look it.
        nid = base = "gv:measuredProperty/%s/%s" % (prop["identifiedBy"], dmrv.slug(label))
        # Five labels differ from another ONLY in punctuation (`Temperature of instrument` and
        # `Temperature of instrument.`), which the slug drops. They stay separate nodes, with a
        # numbered id, so that the pass reports each as the pair it is.
        k = 1
        while nid in seen:
            k += 1
            nid = "%s~%d" % (base, k)
        seen.add(nid)
        units = sorted(u for u in prop["units"] if u)
        said = "Columns: %s." % "; ".join(prop["templates"])
        if units:
            said += " Units: %s." % ", ".join(units)
        nodes.append({
            "id": nid,
            "name": label.replace("{species}", "X").replace("{index}", "N"),
            "definitions": [said.replace("{species}", "X").replace("{index}", "N")],
            "tapps": prop["recordIds"],
            "retired": False,
        })
    return nodes


BASE = "https://w3id.org/geochem/variable/"     # `gv:` in the ids


def load_parameter_nodes(path):
    """One node per PROPERTY of the procedure-parameter draft, for --cross.

    Read from `docs/variable_registry_draft.json`, so the ids are the ones that draft mints
    and a split label (`Accelerating Voltage`) is the two properties it was decided to be.
    load_nodes() reads the registries instead and carries the superseded `ada:variable/` ids.
    """
    doc = json.load(io.open(path, encoding="utf-8"))
    techs = collections.defaultdict(set)
    for n in doc["@graph"]:
        if "cdi:RepresentedVariable" in n.get("@type", []):
            for c in n["cdif:usesConcept"]:
                techs[c["@id"]].update(u["technique"] for u in n["usages"])
    nodes = []
    for n in doc["@graph"]:
        if "skos:Concept" not in n.get("@type", []):
            continue
        if "skos:definition" in n:
            defs = [n["skos:definition"]]
        elif "definitionVariants" in n:
            defs = [v["definition"] for v in n["definitionVariants"]]
        else:
            defs = sorted(n.get("definitionBySide", {}).values())
        name = n["skos:prefLabel"]
        if n.get("skos:altLabel"):
            name += " (%s)" % n["skos:altLabel"]
        nodes.append({"id": "gv:" + n["@id"][len(BASE):], "name": name, "definitions": defs,
                      "tapps": sorted(techs[n["@id"]]), "retired": False})
    return nodes


def node_text(node):
    """The text embedded for a node. `embed_variable_texts.py` reads it from --dump-texts."""
    return "%s. %s" % (node["name"], " ".join(node["definitions"]))


def _words(text):
    toks = [t for t in re.findall(r"[a-z][a-z0-9\-]+", text.lower()) if t not in _STOP]
    return toks + ["%s_%s" % p for p in zip(toks, toks[1:])]


def _chargrams(text, n=3):
    s = " " + re.sub(r"[^a-z0-9]+", " ", text.lower()).strip() + " "
    return [s[i:i + n] for i in range(len(s) - n + 1)]


def _tfidf(docs):
    """Row-normalised TF-IDF matrix, so `m @ m.T` is cosine similarity."""
    df = collections.Counter(t for d in docs for t in set(d))
    vocab = {t: i for i, t in enumerate(df)}
    n = len(docs)
    m = np.zeros((n, len(vocab)), dtype=np.float32)
    for i, d in enumerate(docs):
        for t, c in collections.Counter(d).items():
            m[i, vocab[t]] = (1 + math.log(c)) * math.log((1 + n) / (1 + df[t]))
    norm = np.linalg.norm(m, axis=1, keepdims=True)
    return m / np.where(norm == 0, 1, norm)


def load_vectors(path, nodes):
    """Unit vectors row-aligned with `nodes`, or exit 1 if the file was built for other nodes."""
    z = np.load(path, allow_pickle=False)
    ids = [str(i) for i in z["ids"]]
    if ids != [x["id"] for x in nodes]:
        # A count check alone would pass a file whose rows are in another order, and every score
        # would then be a real cosine between the wrong two variables.
        sys.exit("%s was embedded for a different node list than the registries give now "
                 "(%d ids there, %d nodes here). Re-run --dump-texts and "
                 "embed_variable_texts.py." % (path, len(ids), len(nodes)))
    v = z["vectors"].astype(np.float32)
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def find_pairs(nodes, vectors, min_def, min_name, min_emb, mutual_k, cross=False):
    """`cross`: keep only a pair with one node from each list (`node["list"]`), and rank each
    node's neighbours WITHIN THE OTHER LIST. Ranked over everything, a node's nearest three are
    its own list's near-duplicates and no cross-list pair is ever mutual."""
    n = len(nodes)
    other = np.ones((n, n), dtype=bool)
    if cross:
        lists = np.array([x["list"] for x in nodes])
        other = lists[:, None] != lists[None, :]
    name_sim = _tfidf([_chargrams(x["name"]) for x in nodes])
    name_sim = name_sim @ name_sim.T
    lex_sim = _tfidf([_words(" ".join(x["definitions"])) for x in nodes])
    lex_sim = lex_sim @ lex_sim.T
    emb_sim = rank = None
    if vectors is not None:
        emb_sim = vectors @ vectors.T
        # rank[i, j] = position of j among i's neighbours. An ABSOLUTE cosine threshold does not
        # work on these vectors: the scores are compressed (the median pair is ~0.69) and a few
        # generic definitions sit near everything. Mutual rank is robust to both.
        order = np.argsort(-np.where(other, emb_sim - 2 * np.eye(n), -2.0), axis=1)
        rank = np.empty_like(order)
        rank[np.arange(n)[:, None], order] = np.arange(n)[None, :]

    pairs = []
    for i in range(n):
        for j in range(i + 1, n):
            if not other[i, j]:
                continue
            ls, ns = float(lex_sim[i, j]), float(name_sim[i, j])
            why = []
            if ls >= min_def:
                why.append("definition wording")
            if ns >= min_name:
                why.append("label")
            es = mr = None
            if emb_sim is not None:
                es, mr = float(emb_sim[i, j]), int(max(rank[i, j], rank[j, i])) + 1
                if mr <= mutual_k and es >= min_emb:
                    why.append("embedding")
            if not why:
                continue
            ti, tj = set(nodes[i]["tapps"]), set(nodes[j]["tapps"])
            pairs.append({"i": i, "j": j, "lex": ls, "name": ns, "emb": es, "mrank": mr,
                          "why": why, "co": len(ti & tj), "union": len(ti | tj)})
    return pairs, emb_sim


def review_group(nodes, p):
    """0: live, no technique carries both. 1: a retired label is involved. 2: carried together."""
    if nodes[p["i"]]["retired"] or nodes[p["j"]]["retired"]:
        return 1
    return 0 if p["co"] == 0 else 2


def write_sssom(path, nodes, pairs, key, measure, mode="registry"):
    measured = mode != "registry"
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("# curie_map:\n")
        if measured:
            f.write("#   gv: %s\n" % BASE)
        else:
            f.write("#   ada: https://ada.astromat.org/metadata/\n")
        f.write("#   skos: http://www.w3.org/2004/02/skos/core#\n")
        f.write("#   semapv: https://w3id.org/semapv/vocab/\n")
        f.write("# mapping_set_title: Candidate same-concept pairs among %s\n"
                % ({"measured": "properties of ADA measured variables",
                    "cross": "ADA measured properties (subject) and procedure-parameter "
                             "properties (object)"}.get(mode, "gBB logical variables")))
        f.write("# mapping_set_description: MACHINE-PREDICTED CANDIDATES FOR REVIEW. "
                "Every row is skos:relatedMatch; a score ranks, it does not assert "
                "equivalence. Subject and object ids are %s and are not minted anywhere.\n"
                % ({"measured": "built from the property labels of "
                                "tools/draft_measured_variable_registry.py",
                    "cross": "built from the measured property labels (subject) and taken "
                             "from docs/variable_registry_draft.json (object)"}.get(
                       mode, "the PROPOSED ids of tools/draft_variable_registry.py")))
        # No mapping_date: the file is a function of the registries and the vectors, not of when
        # it was written, so two runs over the same inputs are byte-identical.
        f.write("# mapping_tool: tools/variable_similarity.py (%s)\n" % measure)
        f.write("\t".join(_COLUMNS) + "\n")
        for p in pairs:
            x, y = nodes[p["i"]], nodes[p["j"]]
            note = "flagged by %s; definition-wording similarity %.2f; label similarity %.2f" % (
                " and ".join(p["why"]), p["lex"], p["name"])
            if p["mrank"] is not None:
                note += "; each is within the other's %d nearest" % p["mrank"]
            if mode != "cross":     # the two lists share no context to count
                note += "; %s carrying both %d of %d" % (
                    "records" if measured else "techniques", p["co"], p["union"])
            for z in (x, y):
                if z["retired"]:
                    note += "; '%s' is carried by no current workbook" % z["name"]
            f.write("\t".join([
                x["id"], x["name"], "skos:relatedMatch", y["id"], y["name"],
                "semapv:SemanticSimilarityThresholdMatching" if "embedding" in p["why"]
                else "semapv:LexicalMatching",
                "%.3f" % p[key], measure, note]) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--measured", metavar="DRAFT.json",
                    help="take the nodes from the measured-variable draft's properties "
                         "(docs/measured_variable_registry_draft.json) instead of the registries")
    ap.add_argument("--cross", metavar="PARAMETERS.json",
                    help="with --measured: compare the measured properties AGAINST the "
                         "procedure-parameter properties (docs/variable_registry_draft.json) "
                         "and keep only pairs with one of each")
    ap.add_argument("--out", help="write the candidates as an SSSOM TSV")
    ap.add_argument("--dump-texts", help="write [{id, text}] for embed_variable_texts.py")
    ap.add_argument("--vectors", help="the .npz embed_variable_texts.py wrote")
    ap.add_argument("--top", type=int, default=40, help="pairs to print (default 40)")
    ap.add_argument("--min-def", type=float, default=0.30,
                    help="definition-wording cosine that flags a pair (default 0.30)")
    ap.add_argument("--min-name", type=float, default=0.55,
                    help="label cosine that flags a pair (default 0.55)")
    ap.add_argument("--min-emb", type=float, default=0.80,
                    help="embedding cosine floor, applied WITH --mutual-k (default 0.80)")
    ap.add_argument("--mutual-k", type=int, default=3,
                    help="each label must be within the other's K nearest (default 3)")
    a = ap.parse_args()

    if a.cross and not a.measured:
        ap.error("--cross needs --measured")
    nodes = load_measured_nodes(a.measured) if a.measured else load_nodes()
    for x in nodes:
        x["list"] = "measured"
    if a.cross:
        nodes += [dict(x, list="parameter") for x in load_parameter_nodes(a.cross)]
    mode = "cross" if a.cross else "measured" if a.measured else "registry"
    n = len(nodes)
    if a.dump_texts:
        with io.open(a.dump_texts, "w", encoding="utf-8") as f:
            json.dump([{"id": x["id"], "text": node_text(x)} for x in nodes], f, indent=1)

    vectors = load_vectors(a.vectors, nodes) if a.vectors else None
    pairs, emb_sim = find_pairs(nodes, vectors, a.min_def, a.min_name, a.min_emb, a.mutual_k,
                                bool(a.cross))
    key = "lex" if vectors is None else "emb"
    said = {"measured": "label + column names + units", "registry": "name + definition",
            "cross": "label + column names + units against name + definition"}[mode]
    measure = ("TF-IDF cosine over definition words and bigrams" if vectors is None
               else "embedding cosine, nomic-embed-text-v1.5 over " + said)
    pairs.sort(key=lambda p: (review_group(nodes, p), -p[key], -p["name"]))

    print("nodes %d (retired %d); score: %s" % (n, sum(x["retired"] for x in nodes), measure))
    if a.cross:
        nm = sum(x["list"] == "measured" for x in nodes)
        print("measured %d x parameter %d = %d cross-list pairs" % (nm, n - nm, nm * (n - nm)))
    c = collections.Counter(review_group(nodes, p) for p in pairs)
    print("pairs kept %d of %d: never together %d, retired %d, together %d" %
          (len(pairs), n * (n - 1) // 2, c[0], c[1], c[2]))
    print("flagged by:", dict(collections.Counter("+".join(p["why"]) for p in pairs)))
    if emb_sim is not None:
        print("embedding cosine quantiles p50 %.3f p90 %.3f p99 %.3f p99.9 %.3f" %
              tuple(np.quantile(
                  emb_sim[np.array([x["list"] == "measured" for x in nodes])][
                      :, np.array([x["list"] == "parameter" for x in nodes])].ravel()
                  if a.cross else emb_sim[np.triu_indices(n, 1)], [.5, .9, .99, .999])))
    print()
    for p in pairs[:a.top]:
        x, y = nodes[p["i"]], nodes[p["j"]]
        print("g%d %s lex %.2f name %.2f r%s co=%d/%d [%s]  %s%s  <->  %s%s" % (
            review_group(nodes, p), ("emb %.2f" % p["emb"]) if p["emb"] is not None else "",
            p["lex"], p["name"], p["mrank"], p["co"], p["union"],
            ",".join(w[0] for w in p["why"]),
            x["name"], " [retired]" if x["retired"] else "",
            y["name"], " [retired]" if y["retired"] else ""))

    if a.out:
        write_sssom(a.out, nodes, pairs, key, measure, mode)
        print("\nwrote %d rows to %s" % (len(pairs), a.out))


if __name__ == "__main__":
    main()
