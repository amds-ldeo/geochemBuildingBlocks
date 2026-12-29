#!/usr/bin/env python
"""Embed the texts `variable_similarity.py --dump-texts` wrote, for its `--vectors` pass.

RUN THIS IN ITS OWN VIRTUAL ENVIRONMENT, not the one the generators use. It needs `fastembed`,
which pulls in onnxruntime and its own numpy and is in none of this repo's requirements files on
purpose: nothing gated depends on it, and the pinned generator environment must not move because
an experiment was installed beside it. docs/VARIABLE_SIMILARITY.md has the commands.

The first run DOWNLOADS the model from Hugging Face (about 520 MB) into --cache-dir, or into
fastembed's default cache when that is omitted.

Writes an .npz holding `ids` and `vectors`, row-aligned. The ids travel WITH the vectors so that
`variable_similarity.py` can refuse a file embedded for a different node list; a bare array could
only be checked for its row count.

Usage:
    python tools/embed_variable_texts.py <texts.json> <vectors.npz> [--cache-dir DIR]
"""
import argparse
import io
import json

import numpy as np
from fastembed import TextEmbedding

# The model cdif-repository-integrator embeds with, through the same library, so a vector here is
# the same kind of object as a row of its H_raw -- but see PREFIX.
MODEL = "nomic-ai/nomic-embed-text-v1.5"

# The model's documented task prefix for symmetric similarity. cdif-repository-integrator indexes
# with "search_document: " and queries with "search_query: ", an ASYMMETRIC retrieval pairing, so
# these vectors are not interchangeable with codata/cdif-leppard's.
PREFIX = "clustering: "


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("texts", help="the [{id, text}] file variable_similarity.py --dump-texts wrote")
    ap.add_argument("out", help="the .npz to write")
    ap.add_argument("--cache-dir", help="where the model is downloaded to and read from")
    a = ap.parse_args()

    with io.open(a.texts, encoding="utf-8") as f:
        items = json.load(f)
    model = TextEmbedding(model_name=MODEL, cache_dir=a.cache_dir)
    vectors = np.asarray(list(model.embed([PREFIX + x["text"] for x in items], batch_size=16)),
                         dtype=np.float32)
    np.savez(a.out, ids=np.asarray([x["id"] for x in items]), vectors=vectors)
    print("embedded %d texts into %s, %d dimensions" % (vectors.shape[0], a.out, vectors.shape[1]))


if __name__ == "__main__":
    main()
