#!/usr/bin/env python3
"""Validate _sources/registry/vocab/*.json against the pinned CDIF codelist profile.

WHY THIS EXISTS: these 92 files declare conformance to cdifCodelist in their own `$schema`, and
until 2026-12-15 NOTHING in this repo checked them. `validate_examples.py` globs `example*.json`,
`audit_building_blocks.py` walks building-block directories, and `registry/vocab/` is neither -- it
holds no `schema.yaml` and no `bblock.json`, so every per-block tool skips it by construction. The
gap was found while bumping the mBB pin to snapshot-2026-12-15, which made a concept's `@type`
required (review G2). All 92 files happened to satisfy it, because `build_tapp` and
`build_parameter_codelist` already emitted the right shape -- but that was the GENERATORS being
right, not the repo enforcing it, and the next upstream tightening would have been invisible here
until ADA's registry ingest hit it.

TWO CHECKS, because they fail differently:

  1. PIN AGREEMENT. Each file's `$schema` must equal `_tapp_lib.CODELIST_SCHEMA_URI`. These files
     are generated, so a stale URL means a pin bump did not regenerate them -- the artifact claims
     conformance to a tag the repo no longer vendors. Read from _tapp_lib rather than restated here:
     one home for the pin, or this check becomes the second place to forget to update.

  2. SCHEMA CONFORMANCE against the VENDORED copy of that schema, never the network. An offline
     check is reproducible and survives a CI runner with no egress; fetching would also silently
     validate against whatever upstream's tag points at today rather than the bytes this repo
     locked. A missing vendored file is a REFUSAL (exit 1 naming it), not a skip -- the same
     convention resolve_schema.py uses for an unresolved $ref, and for the same reason: a check
     that quietly validates nothing reads exactly like a check that passed.
"""
import argparse
import json
import os
import sys
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = Path(__file__).resolve().parent.parent
VOCAB_DIR = ROOT / "_sources" / "registry" / "vocab"


def vendored_path_for(uri: str) -> Path:
    """The on-disk vendored copy of a remote schema URL.

    Mirrors resolve_schema's cache layout (vendor/remote/<host>/<url path>) rather than importing
    its private helper, which is keyed on fetch state rather than on a URL.
    """
    u = urlparse(uri)
    return ROOT / "vendor" / "remote" / u.netloc / u.path.lstrip("/")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--filter", help="only files whose name contains this substring")
    ap.add_argument("--list", action="store_true", help="list the files that would be checked")
    a = ap.parse_args()

    import _tapp_lib as L
    expected_uri = L.CODELIST_SCHEMA_URI

    files = sorted(VOCAB_DIR.glob("*.json"))
    if a.filter:
        files = [f for f in files if a.filter in f.name]
    if a.list:
        for f in files:
            print(f"  {f.relative_to(ROOT).as_posix()}")
        print(f"{len(files)} file(s)")
        return 0

    # An EMPTY set is a refusal, not a pass: the directory is committed and non-empty on every
    # branch, so finding nothing means the glob or the path is wrong, which is precisely the
    # "green because it looked at nothing" failure this check was written to close.
    if not files:
        print(f"REFUSING: no vocabulary files under {VOCAB_DIR.relative_to(ROOT).as_posix()} "
              f"-- expected 92+. The glob or the path is wrong.", file=sys.stderr)
        return 1

    vendored = vendored_path_for(expected_uri)
    if not vendored.exists():
        print(f"REFUSING: the pinned codelist schema is not vendored at\n"
              f"  {vendored.relative_to(ROOT).as_posix()}\n"
              f"Run: python tools/resolve_schema.py --all --refresh-remote", file=sys.stderr)
        return 1

    import jsonschema
    import resolve_schema as rs
    schema = rs.resolve_file(vendored, set())
    broken = rs.find_unresolved(schema)
    if broken:
        print(f"REFUSING: the vendored codelist schema has {len(broken)} unresolved $ref(s); "
              f"validating against it would check less than it appears to.", file=sys.stderr)
        for ref, path in broken[:5]:
            print(f"    {path}: {ref}", file=sys.stderr)
        return 1

    validator = jsonschema.Draft202012Validator(schema)
    stale, failed, ok = [], [], 0

    for f in files:
        rel = f.relative_to(ROOT).as_posix()
        try:
            doc = json.loads(f.read_text(encoding="utf-8"))
        except Exception as exc:
            failed.append((rel, [f"unparsable: {exc}"]))
            continue

        got = doc.get("$schema")
        if got != expected_uri:
            stale.append((rel, got))

        # The instance's own `$schema` is data to the validator, not a directive -- it never
        # triggers a fetch. Left in place deliberately: the codelist profile has to admit it,
        # since every generated file here carries one.
        errs = sorted(validator.iter_errors(doc), key=lambda e: list(e.absolute_path))
        if errs:
            msgs = []
            for e in errs[:4]:
                where = "/" + "/".join(str(x) for x in e.absolute_path)
                msgs.append(f"{where}: {e.message[:160]}")
            if len(errs) > 4:
                msgs.append(f"... and {len(errs) - 4} more")
            failed.append((rel, msgs))
        else:
            ok += 1

    print(f"codelist schema: {vendored.name} (vendored, {len(schema.get('$defs', {}))} $defs)")
    print(f"{len(files)} vocabulary file(s): {ok} passed, {len(failed)} failed")

    if stale:
        print(f"\nSTALE $schema ({len(stale)}) -- generated files still name a superseded pin.")
        print(f"  expected: {expected_uri}")
        for rel, got in stale[:10]:
            print(f"  {rel}\n      got: {got}")
        if len(stale) > 10:
            print(f"  ... and {len(stale) - 10} more")
        print("  Fix by regenerating, not by editing these files: the URL comes from "
              "_tapp_lib.CODELIST_SCHEMA_URI.")

    if failed:
        print(f"\nFAILED ({len(failed)}):")
        for rel, msgs in failed:
            print(f"  {rel}")
            for m in msgs:
                print(f"      {m}")

    if stale or failed:
        return 1
    print("\nvocabulary codelists OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
