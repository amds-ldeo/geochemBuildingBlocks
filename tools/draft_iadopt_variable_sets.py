#!/usr/bin/env python
"""PROTOTYPE: express the multi-species measured properties as I-ADOPT variable sets.

Report-only, and a TRIAL of a modelling, not a registry. Reads the draft that
`draft_measured_variable_registry.py --out` writes and emits Turtle. NOTHING consumes its output,
it is not a stage of `regenerate.py`, and no workflow runs it. Every IRI it writes sits under
`https://ada.astromat.org/metadata/draft/` and is minted nowhere.

THREE LAYERS, because I-ADOPT (https://w3id.org/iadopt/ont, v1.1.0) describes WHAT is observed
and deliberately leaves the unit out:

    iop:VariableSet           one per property reported for MIN_SPECIES or more species
                              iop:hasApplicableProperty, iop:hasApplicableObjectOfInterest
    iop:Variable              property x species, unit-free          (ro:hasMember of its set)
    cdi:RepresentedVariable   that variable in ONE unit, carrying the unit and the quantity kind
                              (skos:broader to its variable)

So `Fe wt%` and a `Fe` column in ppm are two represented variables under one variable. The
quantity kind lives on the represented variable, not in `iop:hasProperty`: the I-ADOPT corpus
puts a QUDT quantity kind in that slot in 61 of its 102 examples, which is the conflation of
property and quantity kind this trial is meant to avoid.

WHAT THIS DOES NOT DECIDE, and a reader should not take from the output:

  * The species is the object of interest EVERYWHERE, including for count rates, counting times
    and correction factors, whose object is arguably the signal or the measurement. That is the
    mechanical reading of a column header, kept uniform so the strain is visible.
  * The SAMPLE is absent. `Fe wt%` does not say what the iron is in, so no matrix or denominator
    is written. An isotope RATIO is the one system the header does give, and is written as an
    iop:AsymmetricSystem with its numerator and denominator.
  * Species are local draft entities. None is linked to ChEBI, Wikidata or any other vocabulary.
  * `skos:broader` from represented variable to variable is a placeholder: I-ADOPT uses it
    between a variable and its specialisation, and nothing standard links the two layers.
  * A member with NO species (`Total wt%`) has no object of interest, so it cannot be an
    iop:Variable. It is left out and counted.

IRI TOKENS ARE ABBREVIATED, NOT DERIVED. A token spelled out from the label is too long to read
(`1-sigma-error-of-X-ion-intensity-in-A-measured-on-Faraday-Cup`), and shortening one well takes
judgement a rule does not have -- `measurement of {species} isotope in counts` reads best as
`counts-X-isot`, reordered. So `ABBREV` holds one AUTHORED token per property label, and a
variable's token is that token with the species put where `{X}` stands, or appended where the
token has no `{X}`: `Isot-Rat` + `128Xe/132Xe` is `Isot-Rat-128Xe-over-132Xe`. A property whose
label is not in the table falls back to its spelled-out label and is REPORTED, so a new property
in the records shows up as a count to act on rather than as a silently long IRI. Tokens are
asserted unique.

UNITS. `UNITS` maps the unit TEXT the records carry to a QUDT unit and quantity kind. A quantity
kind is given only where the text itself states it (`wt%` says mass) or QUDT offers one for the
unit; `ppm` and `percent` get DimensionlessRatio, which is true and uninformative, because the
record does not say mass or amount. Every IRI in the table was checked against I-ADOPT's
unit-to-property lookup or its example corpus; a unit text not in the table keeps its text only.

Usage:
    python tools/draft_iadopt_variable_sets.py                     # measure and report
    python tools/draft_iadopt_variable_sets.py --out <file.ttl>
"""
import argparse
import collections
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DRAFT = os.path.join(ROOT, "docs", "measured_variable_registry_draft.json")
BASE = "https://ada.astromat.org/metadata/draft/"
MIN_SPECIES = 3

_U, _K = "http://qudt.org/vocab/unit/", "http://qudt.org/vocab/quantitykind/"
# unit text as the records write it -> (QUDT unit, QUDT quantity kind); None where neither the
# text nor QUDT settles it.
UNITS = {
    "wt%": ("PERCENT", "MassFraction"),
    "mass%": ("PERCENT", "MassFraction"),
    "mole%": ("PERCENT", "DimensionlessRatio"),
    "at%": ("PERCENT", "DimensionlessRatio"),
    "norm%": ("PERCENT", "DimensionlessRatio"),
    "error%": ("PERCENT", "DimensionlessRatio"),
    "percent": ("PERCENT", "DimensionlessRatio"),
    "ppm": ("PPM", "DimensionlessRatio"),
    "counts": ("NUM", "Count"),
    "counts/second": ("NUM-PER-SEC", "Frequency"),
    "seconds": ("SEC", "Time"),
    "millimeters": ("MilliM", "Length"),
    "fA": ("FemtoA", "ElectricCurrent"),
    "dimensionless": ("UNITLESS", None),
}

# unit text -> the token it contributes to a represented variable's IRI
UNIT_TOKENS = {
    "wt%": "wt-pct", "mass%": "mass-pct", "mole%": "mole-pct", "at%": "at-pct",
    "norm%": "norm-pct", "error%": "err-pct", "percent": "pct", "counts/second": "cps",
    "counts/second/nanoAmp": "cps-per-nA", "seconds": "s", "millimeters": "mm",
    "dimensionless": "dimless", "epsilon": "eps", "integer": "int",
}

# property label, exactly as the draft carries it -> AUTHORED token. `{X}` marks where the
# species goes in a variable's token; a token without it has the species appended.
ABBREV = {
    "1 sigma error of {species} ion intensity in A measured on Faraday Cup": "1s-err-ion-inten-A-Faraday",
    "1 sigma error of {species} ion intensity in cps measured on Counter": "1s-err-ion-inten-cps-Counter",
    "1 sigma total error of {species} concentration in 10-8 cm3/g measured on Counter": "1s-tot-err-conc-cm3g-Counter",
    "1 sigma total error of {species} ratio measured on Counter": "1s-tot-err-rat-Counter",
    "1-sigma uncertainty in {species} activity": "1s-unc-activ",
    "1-sigma uncertainty in {species} concentration": "1s-unc-conc",
    u"2 standard deviations of the mean on \u03b5{species} based on all individual analyses": "2sd-mean-eps{X}",
    u"2 standard errors of the mean on \u03b5{species} based on all individual analyses": "2se-mean-eps{X}",
    "Absorption correction": "abs-corr",
    "Abundance of {species} in wt%": "abund-in-wt-pct",
    "Aliquot number used for ICP {species} measurement": "aliq-num-ICP",
    "Atomic number correction": "Z-corr",
    "Average {species} current of the sample during the run (in nano-Ampere)": "avg-curr-nA",
    "Average {species} signal intensity": "avg-sig-inten",
    "Background x-ray count rate": "bkg-xray-cps",
    "calculated concentraions of {species} in ppm": "calc-conc-ppm",
    "cation": "cation",
    "detection limit": "det-lim",
    "Detection limit (3 sigma)": "det-lim-3s",
    "Error on Isotope Ratio {species} (1 sigma)": "1s-err-Isot-Rat",
    "error%": "err-pct",
    "Flouresence correction": "fluor-corr",
    "fraction of {species} blank over {species} sample": "blank-over-sam",
    "Give the {species} count rates": "count-rate",
    "instrament calculated error (RSD) for {species}": "calc-err-RSD",
    "Isotope Ratio {species}": "Isot-Rat",
    "L-value": "L-value",
    "mass% element": "mass-pct-elem",
    "mass% oxide": "mass-pct-oxide",
    "Maximum {species} current of the sample during the run (in nano-Ampere)": "max-curr-nA",
    "Measured {species} ion signal, in counts per second (cps)": "ion-sig-cps",
    "measurement of {species} isotope in counts": "counts-{X}-isot",
    "Minimum {species} current of the sample during the run (in nano-Ampere)": "min-curr-nA",
    "mole%": "mole-pct",
    "norm%": "norm-pct",
    "norm% oxide": "norm-pct-oxide",
    "Peak counting time": "peak-count-time",
    "Peak x-ray count rate": "peak-xray-cps",
    "ratio of {species}": "rat",
    "raw k-ratio": "raw-k-rat",
    "raw {species} data measured in KED mode": "raw-KED",
    "standard deviation (3 sigma)": "sd-3s",
    "The 2 standard error uncertainty on the {species} mass bias corr ratio": "2se-mass-bias-corr-rat",
    u"The 2 standard error uncertainty on the \u00b5{species} ratio": "2se-mu{X}",
    u"The mean \u03b5{species} value based on all individual analyses": "mean-eps{X}",
    "Uncertainty of the {species} ion signal, in counts per second (cps)": "unc-ion-sig-cps",
    "unknown k-ratio": "unk-k-rat",
    "wt% element": "wt-pct-elem",
    "wt% oxide": "wt-pct-oxide",
    "x-ray count rate per nA": "xray-cps-per-nA",
    "{species}": "{X}",
    "{species} abundance as normalised molar abundance": "abund-norm-molar",
    "{species} abundance as oxide weight percent": "abund-oxide-wt-pct",
    "{species} abundance as weight percent": "abund-wt-pct",
    "{species} abundance, in mol": "abund-mol",
    "{species} concentration in 10-8 cm3/g measured on Counter": "conc-cm3g-Counter",
    "{species} concentration in aliquot measured by ICP": "conc-aliq-ICP",
    "{species} concentration of sample": "conc-sam",
    "{species} ion intensity in A measured on Faraday Cup": "ion-inten-A-Faraday",
    "{species} ion intensity in cps measured on Counter": "ion-inten-cps-Counter",
    "{species} ratio corrected for interferences and mass bias": "rat-mass-bias-corr",
    "{species} ratio measured on Counter": "rat-Counter",
    "{species} ratio, normalized to 49Ti/47Ti corrected for background, mass bias and interferences": "rat-norm-49Ti-47Ti",
    "{species} signal": "sig",
    "{species} signal ratio": "sig-rat",
    "{species} wt.%": "wt-pct",
    u"\u00b5{species}, {species} normalised to Jndi-1 standard": "mu{X}-norm-Jndi1",
    u"\u00b5{species}, {species} normalised to NIST SRM 3147a": "mu{X}-norm-NIST-SRM3147a",
    u"\u03b5{species}, 49Ti/47Ti normalized, \u03b5-values using bracketing method": "eps{X}-bracket",
}

_TRANSLIT = {u"\u00b5": "mu", u"\u03bc": "mu", u"\u03b5": "eps", u"\u03b4": "delta", "%": "-pct"}
_KIND_CLASS = {"element": "Element", "compound": "Compound", "isotope": "Isotope",
               "isotope ratio": "IsotopeRatio", "labelled": "LabelledSpecies"}


def slug(text, slash="-per-"):
    """An ASCII path segment, spelled out. The fallback where no token was authored."""
    for a, b in _TRANSLIT.items():
        text = text.replace(a, b)
    return re.sub(r"[^A-Za-z0-9]+", "-", text.replace("/", slash)).strip("-") or "x"


def _distinct(tokens, what):
    seen = collections.Counter(tokens)
    twice = sorted(t for t, c in seen.items() if c > 1)
    assert not twice, "two %s share a token: %s" % (what, twice[:5])


def _lit(s):
    return '"%s"' % s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")


def model(draft):
    """The three layers, as plain dicts, plus the counts a reader needs to judge them."""
    sets = [p for p in draft["properties"] if p["species"] >= MIN_SPECIES]
    keys = {(p["property"], p["identifiedBy"]) for p in sets}
    members = [v for v in draft["variables"]
               if (v["property"], v["propertyIdentifiedBy"]) in keys]
    no_species = [v for v in members if not v["species"]]
    members = [v for v in members if v["species"]]

    abbr = {k: ABBREV.get(k[0]) or slug(k[0].replace("{species}", "")) for k in keys}
    pslug = {k: a.replace("{X}", "X") for k, a in abbr.items()}
    _distinct(pslug.values(), "properties")
    species = {}
    for v in members:
        species.setdefault(v["species"], v["speciesKind"])
    for sp, kind in list(species.items()):
        if kind == "isotope ratio":
            for part in sp.split("/"):
                species.setdefault(part, "isotope")
    sslug = {sp: slug(sp, "-over-") for sp in species}
    _distinct(sslug.values(), "species")

    out_sets = []
    variables, represented = {}, []
    for p in sorted(sets, key=lambda p: pslug[(p["property"], p["identifiedBy"])]):
        ps = pslug[(p["property"], p["identifiedBy"])]
        mine = [v for v in members
                if (v["property"], v["propertyIdentifiedBy"]) == (p["property"], p["identifiedBy"])]
        for v in mine:
            token = abbr[(p["property"], p["identifiedBy"])]
            token = (token.replace("{X}", sslug[v["species"]]) if "{X}" in token
                     else "%s-%s" % (token, sslug[v["species"]]))
            vid = "variable/" + token
            label = (p["property"].replace("{species}", v["species"])
                     if "{species}" in p["property"] else "%s [%s]" % (p["property"], v["species"]))
            var = variables.setdefault(vid, {"id": vid, "label": label, "property": ps,
                                             "species": v["species"], "set": ps})
            assert (var["property"], var["species"]) == (ps, v["species"]), \
                "two variables share the token %s" % token
            unit, kind = UNITS.get(v["unit"], (None, None))
            represented.append({
                "id": "representedVariable/%s%s" % (
                    token, "-" + (UNIT_TOKENS.get(v["unit"]) or slug(v["unit"])) if v["unit"] else ""),
                "variable": var["id"], "label": v["names"][0], "names": v["names"][1:],
                "unitText": v["unit"], "unit": unit, "kind": kind,
                "instances": v["instances"], "records": v["records"]})
        out_sets.append({"id": "variableSet/" + ps, "property": ps, "label": p["property"],
                         # the name patterns of its species members; a pattern without the
                         # placeholder belongs to a member that was left out
                         "templates": [t for t in p["templates"] if "{species}" in t],
                         "species": sorted({v["species"] for v in mine}),
                         "instances": sum(v["instances"] for v in mine),
                         "records": p["records"]})
    _distinct([r["id"] for r in represented], "represented variables")
    return {"sets": out_sets, "variables": sorted(variables.values(), key=lambda v: v["id"]),
            "represented": sorted(represented, key=lambda r: r["id"]),
            "species": species, "sslug": sslug, "no_species": no_species,
            "unabbreviated": sorted(k[0] for k in keys if k[0] not in ABBREV)}


def turtle(m):
    w = []
    w.append("""# GENERATED by tools/draft_iadopt_variable_sets.py from docs/measured_variable_registry_draft.json.
# A TRIAL. Every IRI under the base is a draft and is minted nowhere. Read the tool's docstring
# for what this modelling does NOT decide before using any of it.
@base <%s> .
@prefix iop: <https://w3id.org/iadopt/ont/> .
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/> .
@prefix qudt: <http://qudt.org/schema/qudt/> .
@prefix unit: <%s> .
@prefix quantitykind: <%s> .
@prefix ro: <http://purl.obolibrary.org/obo/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix schema: <http://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix draft: <%sterms/> .
""" % (BASE, _U, _K, BASE))

    def block(subject, pairs):
        w.append("<%s>" % subject)
        w.append(" ;\n".join("    %s %s" % (p, o) for p, o in pairs) + " .\n")

    def refs(ids):
        return " ,\n        ".join("<%s>" % i for i in ids)

    w.append("# ---- variable sets: one property, the species it is reported for ----\n")
    by_set = collections.defaultdict(list)
    for v in m["variables"]:
        by_set[v["set"]].append(v["id"])
    for s in m["sets"]:
        block(s["id"], [
            ("a", "iop:VariableSet"),
            ("rdfs:label", _lit(s["label"]))] + [
            ("skos:altLabel", _lit(t)) for t in s["templates"] if t != s["label"]] + [
            ("iop:hasApplicableProperty", "<property/%s>" % s["property"]),
            ("iop:hasApplicableObjectOfInterest",
             refs("species/" + m["sslug"][sp] for sp in s["species"])),
            ("ro:RO_0002351", refs(by_set[s["property"]])),
            ("draft:instances", str(s["instances"])),
            ("draft:records", str(s["records"]))])

    w.append("# ---- properties ----\n")
    for s in m["sets"]:
        block("property/" + s["property"], [("a", "iop:Property"), ("rdfs:label", _lit(s["label"]))])

    w.append("# ---- species: draft entities, linked to no external vocabulary ----\n")
    for sp in sorted(m["species"], key=lambda x: m["sslug"][x]):
        kind = m["species"][sp]
        pairs = [("a", "iop:Entity , draft:%s" % _KIND_CLASS[kind]
                  + (" , iop:AsymmetricSystem" if kind == "isotope ratio" else "")),
                 ("rdfs:label", _lit(sp))]
        if kind == "isotope ratio":
            num, den = sp.split("/")
            pairs += [("iop:hasNumerator", "<species/%s>" % m["sslug"][num]),
                      ("iop:hasDenominator", "<species/%s>" % m["sslug"][den])]
        block("species/" + m["sslug"][sp], pairs)

    w.append("# ---- variables: property x species, no unit ----\n")
    for v in m["variables"]:
        block(v["id"], [
            ("a", "iop:Variable"),
            ("rdfs:label", _lit(v["label"])),
            ("iop:hasProperty", "<property/%s>" % v["property"]),
            ("iop:hasObjectOfInterest", "<species/%s>" % m["sslug"][v["species"]])])

    w.append("# ---- represented variables: a variable in one unit ----\n")
    for r in m["represented"]:
        pairs = [("a", "cdi:RepresentedVariable"),
                 ("rdfs:label", _lit(r["label"]))]
        pairs += [("skos:altLabel", _lit(n)) for n in r["names"]]
        pairs.append(("skos:broader", "<%s>" % r["variable"]))
        if r["unitText"]:
            pairs.append(("schema:unitText", _lit(r["unitText"])))
        if r["unit"]:
            pairs.append(("qudt:hasUnit", "unit:" + r["unit"]))
        if r["kind"]:
            pairs.append(("qudt:hasQuantityKind", "quantitykind:" + r["kind"]))
        pairs += [("draft:instances", str(r["instances"])), ("draft:records", str(r["records"]))]
        block(r["id"], pairs)
    return "\n".join(w)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--in", dest="src", default=DRAFT,
                    help="the draft from draft_measured_variable_registry.py --out")
    ap.add_argument("--out", help="write the Turtle")
    a = ap.parse_args()
    if not os.path.exists(a.src):
        sys.exit("no draft at %s: run tools/draft_measured_variable_registry.py --out first" % a.src)
    with io.open(a.src, encoding="utf-8") as f:
        m = model(json.load(f))

    rep = m["represented"]
    kinds = collections.Counter(m["species"].values())
    print("variable sets                                  %d" % len(m["sets"]))
    print("variables (property x species)                 %d" % len(m["variables"]))
    print("represented variables (x unit)                 %d" % len(rep))
    print("instances they stand for                       %d" % sum(r["instances"] for r in rep))
    print("species entities                               %d  (%s)" % (
        len(m["species"]), ", ".join("%d %s" % (c, k) for k, c in sorted(kinds.items()))))
    print("variables reported in more than one unit       %d" % sum(
        c > 1 for c in collections.Counter(r["variable"] for r in rep).values()))
    for label, test in (("with a QUDT unit", lambda r: r["unit"]),
                        ("with a quantity kind", lambda r: r["kind"]),
                        ("  of which only DimensionlessRatio", lambda r: r["kind"] == "DimensionlessRatio"),
                        ("with no unit text at all", lambda r: not r["unitText"])):
        hit = [r for r in rep if test(r)]
        print("represented variables %-25s%5d  (%d instances)" % (
            label, len(hit), sum(r["instances"] for r in hit)))
    unmapped = collections.Counter()
    for r in rep:
        if r["unitText"] and not r["unit"]:
            unmapped[r["unitText"]] += 1
    print("unit texts with no QUDT unit: " + ", ".join(
        "%s (%d)" % kv for kv in sorted(unmapped.items(), key=lambda kv: (-kv[1], kv[0]))))
    print("properties with no authored token (spelled out instead): %d%s" % (
        len(m["unabbreviated"]), "".join("\n    " + lab for lab in m["unabbreviated"])))
    print("members left out, no species (no object of interest): %d candidates, %d instances" % (
        len(m["no_species"]), sum(v["instances"] for v in m["no_species"])))
    if a.out:
        with io.open(a.out, "w", encoding="utf-8", newline="\n") as f:
            f.write(turtle(m))
        print("\nwrote %s" % a.out)
    else:
        print("\ndry run; --out <file.ttl> to write the Turtle")


if __name__ == "__main__":
    sys.exit(main())
