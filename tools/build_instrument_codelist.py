#!/usr/bin/env python3
"""Derive the ADA instrument-type and instrument-component-type code lists from the sidecars.

The schema paths select an instrument by a short token —
`schema:instrument[schema:additionalType='SEM']` — and the generated schema turns that token into a
hard `contains` const on schema:additionalType. Until now those tokens were backed by NO controlled
vocabulary (only "EPMA" appeared in any vocab file), so the schema required a literal string that
nothing defined and no lab would know to write. The examples validated only because the generator
emitted the same invented token it then demanded.

This mints the scheme those consts refer to, EMPIRICALLY: the terms are exactly the tokens the
sidecars use, so the vocabulary cannot drift from the paths that depend on it. Re-run it after any
sidecar change that adds or renames an instrument selector.

    python tools/build_instrument_codelist.py            # report
    python tools/build_instrument_codelist.py --write
"""
import argparse
import glob
import json
import os
import re
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
VOCAB = os.path.join(ROOT, "_sources", "registry", "vocab")
# Pinned to the mBB SNAPSHOT tag gBB vendors, not the Pages base: Pages serves mBB's main
# (the cutting edge), so a moving base would change what these code lists validate against
# with no commit here. That reason is the durable one and is unchanged.
#
# The ATTRIBUTION was wrong until 2026-12-15, in two ways at once: it said "release tag" of a
# URI that has only ever named a snapshot, and "the CDIF 1.1 profile family" of a URI now on
# the 2.0 line. gBB's 2.0 line has no release tag to pin to. See docs/RELEASE_LINES.md, which
# has the two-parallel-snapshot-lines story, and agents.md.
CODELIST_SCHEMA = ("https://raw.githubusercontent.com/Cross-Domain-Interoperability-Framework/"
                   "metadataBuildingBlocks/refs/tags/snapshot-2026-12-15/"
                   "_sources/profiles/cdifProfile/cdifCodelist/schema.yaml")
CONTEXT = {"skos": "http://www.w3.org/2004/02/skos/core#",
           "schema": "http://schema.org/",
           "dcterms": "http://purl.org/dc/terms/",
           "ada": "https://ada.astromat.org/metadata/"}

INSTRUMENT = re.compile(r"schema:instrument\[schema:additionalType='([^']*)'\]")
COMPONENT = re.compile(r"schema:instrument\[schema:additionalType='([^']*)'\]"
                       r"\.schema:hasPart\[schema:additionalType='([^']*)'\]")

# skos:notation is the CODE the schema pins; skos:prefLabel is the human-readable preferred label.
# Tokens that are already a readable label (Torch, Collector, Laser Ablation System) keep themselves
# as prefLabel; the split still earns its keep there, because notation preserves the exact token -
# including its warts, e.g. notation "Electron source" with prefLabel "Electron Source".
PREF_LABEL = {
    "SEM": "Scanning Electron Microscope",
    "TEM": "Transmission Electron Microscope",
    "EPMA": "Electron Probe Microanalyser",
    "ICPMS": "Inductively Coupled Plasma Mass Spectrometer",
    "XCT": "X-ray Computed Tomography Scanner",
    "FIBSEM": "Focused Ion Beam Scanning Electron Microscope",
    "EDSDetector": "Energy Dispersive X-ray Spectroscopy Detector",
    "WDSSpectrometer": "Wavelength Dispersive X-ray Spectrometer",
    "BSEDetector": "Backscattered Electron Detector",
    "SEDetector": "Secondary Electron Detector",
    "EELSSpectrometer": "Electron Energy Loss Spectrometer",
    "4DSTEMDetector": "Four-Dimensional Scanning Transmission Electron Microscopy Detector",
    "AberrationCorrector": "Aberration Corrector",
    "ImagingDetector": "Imaging Detector",
    "Electron source": "Electron Source",
    "xrayLine": "X-ray Line",
    "STEM": "Scanning Transmission Electron Microscope",
    "EBSD Detector": "Electron Backscatter Diffraction Detector",
    # A synchrotron beamline, classified by the NeXus base class rather than by a local acronym.
    # The token is a bound CURIE (`nxs:` -> https://manual.nexusformat.org/classes/) and resolves,
    # which is why it stays as the schema's pin; what it cannot do is serve as a LABEL, and without
    # an entry here the scheme published the raw URL as its own skos:prefLabel.
    "nxs:base_classes/NXinstrument.html": "Synchrotron Beamline",
}


# Same shape as check_additionaltype_policy.IRI_LIKE: a scheme/prefix, a colon, then a non-blank
# reference. Tokens like "SEM" (no colon) and "Laser Ablation System" (spaces) are not IRIs.
IRI_TOKEN = re.compile(r'^[A-Za-z][A-Za-z0-9+.\-]*:[^\s"]+$')


def concept_id(scheme_id, token):
    """The concept's identifier.

    A token that is ITSELF a CURIE or IRI already identifies the concept -- it names the published
    class the instrument is being classified as -- so it becomes the @id unchanged. Appending it to
    the scheme nests one CURIE inside another's path, which was the state of
    `ada:vocab/instrumentType/nxs:base_classes/NXinstrument.html` until 2026-12-15: a colon inside a
    URL path segment once expanded, not a usable identifier in either form, and a concept ADA's
    registry would upsert as something distinct from the class it means.
    """
    return token if IRI_TOKEN.match(token) else "%s/%s" % (scheme_id, token)


def pref_label(token):
    """The preferred label for a token: a curated expansion, else the token split on CamelCase."""
    if token in PREF_LABEL:
        return PREF_LABEL[token]
    if " " not in token and not token.isupper():
        spaced = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", token)
        if spaced != token:
            return spaced
    return token


def _current_sidecars():
    """Only the sidecar of each technique's WIRED table, plus the module sidecars.

    docs/ keeps superseded revisions alongside current ones (EPMA v20 beside v25), and scanning
    them published history as vocabulary: `xrayLine` came from EPMA v20 and SEM v17 alone -- the
    current sidecars had already been corrected to route an X-ray line to the channel table, where a
    monitored species belongs. It also double-counted every technique in the scope notes. A code
    list should describe what is in use.
    """
    import build_tapp as b
    import schemapath_io
    out = []
    for t in sorted(b.TAPP_CONFIGS):
        try:
            b.configure(t)
        except Exception:
            continue
        f = schemapath_io.csv_path(b.XLSX)
        if os.path.exists(f):
            out.append(f)
    out += sorted(glob.glob(os.path.join(ROOT, "docs", "modules", "Module_*.schemapaths.csv")))
    return sorted(set(out))


def scan():
    """(instrument -> {sidecar}, component -> {sidecar}, component -> {host instrument})"""
    inst, comp, hosts = defaultdict(set), defaultdict(set), defaultdict(set)
    for f in _current_sidecars():
        tag = os.path.basename(f).replace(".schemapaths.csv", "")
        txt = open(f, encoding="utf-8-sig").read()
        for m in INSTRUMENT.finditer(txt):
            inst[m.group(1)].add(tag)
        for m in COMPONENT.finditer(txt):
            comp[m.group(2)].add(tag)
            hosts[m.group(2)].add(m.group(1))
    return inst, comp, hosts


def concept(scheme_id, token, sidecars, hosts=None):
    label = pref_label(token)
    c = {
        "@id": concept_id(scheme_id, token),
        "@type": ["skos:Concept"],
        "skos:prefLabel": label,
        "skos:notation": token,
        "skos:inScheme": [{"@id": scheme_id}],
    }
    if label != token:
        c["skos:altLabel"] = [token]      # the code is also a usable label in practice
    if hosts:
        # The instrument(s) this component is a part of, as observed in the sidecars. Recorded as
        # skos:related pointing into the instrument-type scheme, so the part/whole pairing a TAPP
        # asserts through its schema paths is available as data rather than only as prose.
        # (SKOS reserves skos:relatedMatch for cross-scheme associations; skos:related is used here
        # as asked, and the two schemes are siblings of one ADA vocabulary rather than independent
        # published thesauri.)
        c["skos:related"] = [{"@id": concept_id("ada:vocab/instrumentType", h)}
                             for h in sorted(hosts)]
    c["skos:scopeNote"] = "Used by %d sidecar(s): %s." % (len(sidecars), ", ".join(sorted(sidecars)[:6]))
    return c


def scheme(scheme_id, label, definition, terms, sidecars, hosts=None):
    return {
        "$schema": CODELIST_SCHEMA,
        "@context": CONTEXT,
        "@id": scheme_id,
        "@type": ["skos:ConceptScheme"],
        "skos:prefLabel": label,
        "skos:definition": definition,
        "schema:identifier": scheme_id,
        "schema:license": ["https://creativecommons.org/licenses/by/4.0/"],
        "skos:hasTopConcept": [
            concept(scheme_id, t, sidecars[t], (hosts or {}).get(t)) for t in sorted(terms)
        ],
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()

    inst, comp, hosts = scan()
    schemes = [
        ("adaInstrumentType.json",
         scheme("ada:vocab/instrumentType", "ADA Instrument Type",
                "The instrument a TAPP schema path selects, as used in "
                "schema:instrument[schema:additionalType='…']. Derived from the schema-path "
                "sidecars, so the vocabulary and the generated consts cannot diverge.",
                inst, inst)),
        ("adaInstrumentComponentType.json",
         scheme("ada:vocab/instrumentComponentType", "ADA Instrument Component Type",
                "A part of an instrument, as used in schema:hasPart[schema:additionalType='…']. "
                "Derived from the schema-path sidecars.",
                comp, comp, hosts)),
    ]
    for fn, doc in schemes:
        n = len(doc["skos:hasTopConcept"])
        print("%-36s %2d concepts" % (fn, n))
        for c in doc["skos:hasTopConcept"]:
            print("     %-28s %s" % (c["skos:notation"], c["skos:scopeNote"][:70]))
        if a.write:
            p = os.path.join(VOCAB, fn)
            with open(p, "w", encoding="utf-8", newline="\n") as f:
                json.dump(doc, f, indent=2, ensure_ascii=False)
                f.write("\n")
            print("     wrote %s" % os.path.relpath(p, ROOT))

    # anomalies worth a human decision rather than silent blessing in a controlled vocabulary.
    # A single capitalised word (Torch, Collector, Monochromator) is NOT a style problem; only an
    # internal capital after a lowercase letter is run-together CamelCase.
    # An IRI-shaped token is EXEMPT from both style rules. It is not a name to be Title Cased --
    # it is a published class identifier (`nxs:base_classes/NXinstrument.html`, the NeXus base
    # class a synchrotron beamline is classified as), so reporting its lowercase prefix and its
    # internal capitals as naming anomalies is a false positive that fires on every run. It fired
    # on every run until 2026-12-15, and the standing warning is what led a reader to propose
    # replacing a correct, bound, resolving identifier with a local acronym. Its readability is
    # handled where readability belongs, by a PREF_LABEL entry; a token with no entry still reads
    # as its raw self, so a NEW IRI token is caught by the scheme's own label rather than here.
    styled = [t for t in list(inst) + list(comp) if not IRI_TOKEN.match(t)]
    camel = sorted(t for t in styled if re.search(r"[a-z][A-Z]", t))
    lower = sorted(t for t in styled if t[:1].islower())
    print("")
    print("ANOMALIES:")
    if camel:
        print("  run-together CamelCase token(s): %s" % ", ".join(camel))
    if lower:
        print("  lowercase-initial token(s): %s" % ", ".join(lower))
    if not camel and not lower:
        print("  none - every token is Title Case or an accepted abbreviation.")
    if not a.write:
        print("\n(dry run — pass --write)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
