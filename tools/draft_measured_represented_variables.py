#!/usr/bin/env python
"""PROTOTYPE: express the measured variables that name a species as CDIF represented variables.

Report-only, and a TRIAL of a modelling, not a registry. Reads the draft that
`draft_measured_variable_registry.py --out` writes and emits Turtle. NOTHING consumes its output,
it is not a stage of `regenerate.py`, and no workflow runs it. Every IRI it writes sits under
`https://w3id.org/geochem/variable/` and is minted nowhere.

THE MODEL. A variable is three things, and CDIF's `cdifRepresentedVariable` building block
already has a slot for each, plus two for the representation:

    the property        cdif:usesConcept            a skos:Concept: `wt% element [Fe]`
    the unit type       cdif:measures               a cdi:UnitType: the kind of thing that
                                                    is the CARRIER of the property the
                                                    variable's value specifies, qualifies
                                                    or quantifies
    the quantity kind   cdif:unitOfMeasureKind      a QUDT quantity kind
    the unit            cdif:describedUnitOfMeasure a QUDT unit, and cdif:simpleUnitOfMeasure,
                                                    the unit text as the records write it

So `Fe wt%` is a cdi:RepresentedVariable using the property `wt% element [Fe]`, measuring the
unit type Material, of kind MassFraction, in PERCENT. `Fe wt%` and the same property in ppm are
two represented variables on one property.

THE SPECIES IS PART OF THE PROPERTY, not a thing the variable is about. The property names it:
`draft:constituent` where the material carries the property (iron in `Fe wt%`), `draft:analyte`
where the analysis does (the element a count rate concerns). A property carried by a RESULT
names no species: its unit type does (below). An isotope RATIO is a property with `draft:numerator` and
`draft:denominator`: how a ratio is formed is a fact about the property, not about the variable.
A property reported for MIN_SPECIES or more species also gets a FAMILY concept (`wt% element`),
which its members point at with skos:broader; a family of one or two would declare nothing.

This REPLACES an I-ADOPT rendering (the species as iop:hasObjectOfInterest of an iop:Variable,
a ratio as an iop:AsymmetricSystem, the unit and quantity kind bolted on outside the ontology).
It was dropped on 2026-12-29: what carries a concentration is the material, not the iron, and
I-ADOPT has no place for the quantity kind except the property slot. That version is in git
history as `tools/draft_iadopt_variable_sets.py`.

UNIT TYPE AND QUANTITY KIND ARE AUTHORED, because no record states either. `FAMILY` gives each
of the multi-species properties a unit type and, where the LABEL states one, a quantity kind:

    material   the property belongs to the material analysed (a concentration, an isotope ratio)
    analysis   the property belongs to one analytical measurement (a count rate, a counting
               time, a detection limit, an uncertainty)
    result     the property belongs to a RESULT the analysis produced, one value of another
               property. `RESULT_CARRIER` says which: the three ZAF correction factors are
               carried by the unknown k-ratio (Ix/Ipure) of an element. Such a property is ONE
               concept (`property/abs-corr`), and each variable measures a unit type of its
               own, `unitType/result/unk-k-rat-C`, that is `draft:resultOf` the carrying
               property, where the element is named

`NOTES` fills the skos:note of the two k-ratio families, the three corrections and their parent
with what each ratio's numerator and denominator are; every other note is empty.

A property with no row carries NO unit type and is counted, so the gap is a number to act on.
The quantity kind is the one the unit text states (`wt%` says mass); failing that the one the
label states (`abundance as weight percent`, reported in `percent`); failing that whatever QUDT
offers for the unit. `ppm` and `percent` alone give DimensionlessRatio, which is true and
uninformative, because the record does not say mass or amount.

WHAT THIS DOES NOT DECIDE, and a reader should not take from the output:

  * The `FAMILY` rows are a first reading, unreviewed. Putting an UNCERTAINTY or a DETECTION
    LIMIT on the analysis rather than on the material is the arguable call among them.
  * `draft:constituent`, `draft:analyte`, `draft:resultOf`, `draft:numerator` and
    `draft:denominator` are draft terms. Nothing
    standard says how a property is composed, and for a concentration only the constituent is
    written: `Fe wt%` does not say mass of iron over mass of what.
  * ONE property can arrive in units that give TWO quantity kinds. A bare `Fe` column in `wt%`
    and in `at%` is two properties under this model; a concentration in `wt%` and in `ppm` may be
    one, the `ppm` basis being unstated. Both are left as one concept and counted.
  * Species are local draft entities. None is linked to ChEBI, Wikidata or any other vocabulary.
  * A candidate with NO species (`Total wt%`, a coordinate, a date) is left out and counted. The
    model does not exclude it -- a property needs no species -- but those are 925 more property
    labels with no authored token.
  * The one- and two-species properties are the noisy end of the draft. Most rest on a single
    record's description, and where that description is wrong (`140Ce/144Nd ratio` on a
    146Nd/152Sm column) the output repeats it rather than correcting it.

IRI TOKENS ARE ABBREVIATED, NOT DERIVED. A token spelled out from the label is too long to read
(`1-sigma-error-of-X-ion-intensity-in-A-measured-on-Faraday-Cup`), and shortening one well takes
judgement a rule does not have -- `measurement of {species} isotope in counts` reads best as
`counts-X-isot`, reordered. So `ABBREV` holds one AUTHORED token per property label, and a
property's token is that token with the species put where `{X}` stands, or appended where the
token has no `{X}`: `Isot-Rat` + `128Xe/132Xe` is `Isot-Rat-128Xe-over-132Xe`. `ABBREV_PATTERNS`
covers the few families that differ only in a number (`voltage recorded for the cup at mass 53
...` is `cup-volt-mass53`). A label neither holds falls back to its spelled-out form and is
REPORTED, so a new property in the records shows up as a count to act on rather than as a
silently long IRI. Tokens are asserted unique. Where a label already names an element or a ratio
the species is still appended (`aluminum-Al`): the label is the record's, and the species is
what the column name gave.

UNITS. `UNITS` maps the unit TEXT the records carry to a QUDT unit and quantity kind. Every IRI
in it, and every quantity kind in `FAMILY`, was checked against I-ADOPT's unit-to-property
lookup or its example corpus; a unit text not in the table keeps its text only.

Usage:
    python tools/draft_measured_represented_variables.py                     # measure and report
    python tools/draft_measured_represented_variables.py --out <file.ttl>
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
# The base draft_variable_registry.py uses for the procedure parameters, so the two lists share
# one namespace and ONE pair of unit-type nodes (`unitType/analysis`, `unitType/material`).
BASE = "https://w3id.org/geochem/variable/"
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
    "calculated concentrations of {species} in ppm": "calc-conc-ppm",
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

    # ---- properties reported for one or two species: no set, and mostly one record's wording.
    # A ratio the label fixes is written A-over-B; a normalisation reference is written A-B.
    "1 sigma total error of {species} concentration in 10-8 cm3/g measured on Faraday Cup": "1s-tot-err-conc-cm3g-Faraday",
    "1 sigma total error of {species} ratio measured on Faraday Cup": "1s-tot-err-rat-Faraday",
    "1 sigma total error of {species} ratio measured on Faraday/Counter": "1s-tot-err-rat-Faraday-Counter",
    "1 sigma total error of {species}( ratio measured on Counter": "1s-tot-err-rat-Counter-paren",
    "1-sigma uncertainty in Blank {species} ratio (10^-15)": "1s-unc-blank-rat",
    "1-sigma uncertainty in Blank {species}/Cl ratio (10^-15)": "1s-unc-blank-{X}-over-Cl-rat",
    "1-sigma uncertainty in Blank-corrected {species} ratio (10^-15)": "1s-unc-blank-corr-rat",
    "1-sigma uncertainty in Blank-corrected {species}/Cl ratio (10^-15)": "1s-unc-blank-corr-{X}-over-Cl-rat",
    "1-sigma uncertainty in {species} ratio (10^-15)": "1s-unc-rat",
    "1-sigma uncertainty in {species}/Cl ratio (10^-15)": "1s-unc-{X}-over-Cl-rat",
    "140Ce/144Nd ratio": "140Ce-over-144Nd-rat",
    "147Sm/144Nd ratio": "147Sm-over-144Nd-rat",
    "16OH/{species}": "16OH-over-{X}",
    "2 standard deviation of the measured 13C/{species} ratio": "2sd-13C-over-{X}-rat",
    "2 standard deviation of the measured {species}/H ratio": "2sd-{X}-over-H-rat",
    u"2 standard deviations of the mean on \u03b5{species}_101corr based on all individual analyses": "2sd-mean-eps{X}-101corr",
    u"2 standard deviations of the mean on \u03b5{species}_99corr based on all individual analyses": "2sd-mean-eps{X}-99corr",
    "2 standard error of the measured hydrogen 13C/{species} ratio": "2se-13C-over-{X}-rat",
    "2 standard error of the measured hydrogen {species}/H ratio": "2se-{X}-over-H-rat",
    u"2 standard errors of the mean on \u03b5{species}_101corr based on all individual analyses": "2se-mean-eps{X}-101corr",
    u"2 standard errors of the mean on \u03b5{species}_99corr based on all individual analyses": "2se-mean-eps{X}-99corr",
    "Aluminum atomic percent": "at-pct-aluminum",
    "Amount of {species} (35Cl+37Cl) atoms in carrier": "atoms-carrier-35Cl-37Cl",
    "Amount of {species} atoms in AMS sample": "atoms-AMS-sam",
    "Amount of {species} atoms in carrier": "atoms-carrier",
    "Atoms of {species}": "atoms",
    "Average 146Nd/144Nd not mass bias corrected": "avg-146Nd-over-144Nd-no-mass-bias-corr",
    "Average intensity of {species} (V)": "avg-inten-V",
    "Average signal intensity of 142Nd (V)": "avg-sig-inten-142Nd-V",
    "Average {species} not mass bias corrected": "avg-no-mass-bias-corr",
    "Blank-corrected {species} ratio (10^-15)": "blank-corr-rat",
    "Blank-corrected {species}/Cl ratio (10^-15)": "blank-corr-{X}-over-Cl-rat",
    "Calculated contribution of 16OH to d17O": "calc-contrib-16OH-d17O",
    "Error on Isotope Ratio 136e/{species} (1 sigma)": "1s-err-Isot-Rat-136e-over-{X}",
    "Fe concentration in aliquot/sample based on {species} line": "Fe-conc-aliq-{X}-line",
    "Interference corrected {species} ratio (10^-15)": "interf-corr-rat",
    "Iron atomic percent": "at-pct-iron",
    "Magnesium atomic percent": "at-pct-magnesium",
    "Measured 18O/16O ratio": "meas-18O-over-16O-rat",
    "Measured {species} ion signal, in counts per second (cps), corrected for CO2++": "ion-sig-cps-CO2-corr",
    "Measured {species} ion signal, in volts (V)": "ion-sig-V",
    "Measured {species} ratio": "meas-rat",
    "Measured {species}++ ion signal at mass 20, in counts per second (cps)": "{X}-2plus-ion-sig-mass20-cps",
    "Nominal Error on Atoms of {species} (1 sigma)": "1s-nom-err-atoms",
    "Normalized {species} ratio (10^-15)": "norm-rat",
    "Normalized {species} ratio of blank Al2O3": "norm-rat-blank-Al2O3",
    "Normalized {species} ratio of blank Be from carrier (10^-15)": "norm-rat-blank-Be-carrier",
    "Normalized {species}/Cl ratio (10^-15)": "norm-{X}-over-Cl-rat",
    "Normalized {species}/Cl ratio of blank AgCl (10^-15)": "norm-{X}-over-Cl-rat-blank-AgCl",
    "Signal intensity on {species}": "sig-inten",
    "Silicon atomic percent": "at-pct-silicon",
    "The 2 standard error uncertainty on the {species} ratio.": "2se-rat",
    u"The 2 standard error uncertainty on \u03b5 {species}.": "2se-eps{X}",
    u"The 2 standard errors of the average for \u03b554Fe/56Fe ratio, internally normalised to {species}, calculated from multiple analyses.": "2se-avg-eps54Fe-over-56Fe-norm-{X}",
    u"The 2 standard errors of the average for \u03b557Fe/56Fe ratio, internally normalised to {species}, calculated from multiple analyses.": "2se-avg-eps57Fe-over-56Fe-norm-{X}",
    u"The 2 standard errors of the average for \u03b5{species} ratio, internally normalised to 54Fe/56Fe, calculated from multiple analyses.": "2se-avg-eps{X}-norm-54Fe-56Fe",
    u"The 2 standard errors of the average for \u03b5{species} ratio, internally normalised to 57Fe/56Fe, calculated from multiple analyses.": "2se-avg-eps{X}-norm-57Fe-56Fe",
    u"The 2 standard errors of the average for \u03b5{species} ratio, internally normalised to 58Fe/57Fe, calculated from multiple analyses.": "2se-avg-eps{X}-norm-58Fe-57Fe",
    u"The 2 standard errors of the average for \u03b5{species}/54Fe ratio, internally normalised to 57Fe/54Fe, calculated from multiple analyses.": "2se-avg-eps{X}-over-54Fe-norm-57Fe-54Fe",
    u"The 2 standard errors unvertainty of the \u03b5 {species} average value.": "2se-avg-eps{X}",
    "The 57Fe/56Fe ratio, internally normalised to {species}, after interference corrections.": "57Fe-over-56Fe-rat-norm-{X}",
    "The 58Fe/56Fe ratio, internally normalised to {species}, after interference corrections.": "58Fe-over-56Fe-rat-norm-{X}",
    u"The average for \u03b554Fe/56Fe ratio, internally normalised to {species}, calculated from multiple analyses.": "avg-eps54Fe-over-56Fe-norm-{X}",
    u"The average for \u03b557Fe/56Fe ratio, internally normalised to {species}, calculated from multiple analyses.": "avg-eps57Fe-over-56Fe-norm-{X}",
    u"The average for \u03b5{species} ratio, internally normalised to 54Fe/56Fe, calculated from multiple analyses.": "avg-eps{X}-norm-54Fe-56Fe",
    u"The average for \u03b5{species} ratio, internally normalised to 57Fe/56Fe, calculated from multiple analyses.": "avg-eps{X}-norm-57Fe-56Fe",
    u"The average for \u03b5{species} ratio, internally normalised to 58Fe/57Fe, calculated from multiple analyses.": "avg-eps{X}-norm-58Fe-57Fe",
    u"The average for \u03b5{species}/54Fe ratio, internally normalised to 57Fe/54Fe, calculated from multiple analyses.": "avg-eps{X}-over-54Fe-norm-57Fe-54Fe",
    u"The average \u03b5 {species} value of all the individual sample measurements.": "avg-eps{X}",
    "The difference between the sample and the bracketing standards in parts per 10000 for the {species} ratio.": "diff-bracket-std-pp10k-rat",
    "The interference corrected and internally normalised {species} ratio of the sample.": "rat-interf-corr-int-norm",
    u"The mean \u03b5{species}_101corr value based on all individual analyses": "mean-eps{X}-101corr",
    u"The mean \u03b5{species}_99corr value based on all individual analyses": "mean-eps{X}-99corr",
    "The observed count rate of 12C12C ions in counts per second for the analysis": "count-rate-12C12C-cps",
    "The {species} ratio, internally normalised to 54Fe/56Fe, after interference corrections.": "rat-norm-54Fe-56Fe",
    "The {species} ratio, internally normalised to 57Fe/54Fe, after interference corrections.": "rat-norm-57Fe-54Fe",
    "The {species} ratio, internally normalised to 57Fe/56Fe, after interference corrections.": "rat-norm-57Fe-56Fe",
    "The {species} ratio, internally normalised to 58Fe/56Fe, after interference corrections.": "rat-norm-58Fe-56Fe",
    "The {species} ratio, internally normalised to 58Fe/57Fe, after interference corrections.": "rat-norm-58Fe-57Fe",
    u"The \u03b554Fe/56Fe ratio, internally normalised to {species}, calculated using the standard bracketing method.": "eps54Fe-over-56Fe-norm-{X}-bracket",
    u"The \u03b557Fe/56Fe ratio, internally normalised to {species}, calculated using the standard bracketing method.": "eps57Fe-over-56Fe-norm-{X}-bracket",
    u"The \u03b5{species} ratio, internally normalised to 54Fe/56Fe, calculated using the standard bracketing method.": "eps{X}-norm-54Fe-56Fe-bracket",
    u"The \u03b5{species} ratio, internally normalised to 57Fe/54Fe, calculated using the standard bracketing method.": "eps{X}-norm-57Fe-54Fe-bracket",
    u"The \u03b5{species} ratio, internally normalised to 57Fe/56Fe, calculated using the standard bracketing method.": "eps{X}-norm-57Fe-56Fe-bracket",
    u"The \u03b5{species} ratio, internally normalised to 58Fe/57Fe, calculated using the standard bracketing method.": "eps{X}-norm-58Fe-57Fe-bracket",
    "Total counts of {species} during measurement": "tot-counts",
    "Uncertainty of the {species} ion signal, in volts (V)": "unc-ion-sig-V",
    u"Uncertainty of the \u03b4{species} value, in permil (\u2030)": "unc-delta{X}-permil",
    "aluminum": "aluminum",
    "average {species} concentration in aliquot/sample based on Co2286 line": "avg-conc-aliq-line-Co2286",
    "average {species} concentration in aliquot/sample based on Fe2382, Fe2598 and Fe2599 lines for {species}<15 ppm and Fe2598 line for {species}>15 ppm": "avg-conc-aliq-lines-Fe2382-Fe2598-Fe2599",
    "carbon isotope value": "C-isot-val",
    "d {species}": "d{X}",
    "d {species} Mean": "d{X}-mean",
    "d {species} Outlier": "d{X}-outlier",
    "d {species} ST. Error": "d{X}-se",
    "d {species} Std.Dev.": "d{X}-sd",
    "fraction of 40Ar blank over 40Ar sample": "blank-over-sam-40Ar",
    "instrument calculated error based on counting statistics only for the sample measurement only": "calc-err-count-stat",
    "iron": "iron",
    "magnesium": "magnesium",
    "measured 13C/{species} ratio": "meas-13C-over-{X}-rat",
    "measured {species}/H ratio": "meas-{X}-over-H-rat",
    "measurement of 109Bi isotope in counts": "counts-109Bi-isot",
    "oxygen isotope value": "O-isot-val",
    "ratio of 3He over 4He signals": "sig-rat-3He-over-4He",
    "ratio of interference count rate to average {species} current": "interf-count-rate-over-avg-curr",
    "signal of {species} signal (lines 1-81), {species} concentration (lines 85-125)": "sig-of-sig-conc-lines-1-125",
    "silicon": "silicon",
    "total number of {species} ion counts in gas ionization detector": "tot-ion-counts-GID",
    "{species} (cps)": "cps",
    "{species} activity": "activ",
    "{species} concentration (atoms/g)": "conc-atoms-per-g",
    "{species} concentration based on {species}_1820 line": "conc-line-{X}1820",
    "{species} concentration in 10-8 cm3/g measured on Faraday Cup": "conc-cm3g-Faraday",
    "{species} concentration measured by ICP": "conc-ICP",
    "{species} decay activity": "decay-activ",
    "{species} ratio": "{X}-rat",
    "{species} ratio measured on Faraday Cup": "rat-Faraday",
    "{species} ratio measured on Faraday/Counter": "rat-Faraday-Counter",
    "{species} ratio of the signal": "rat-of-sig",
    "{species} ratio, normalized to 94Zr/90Zr corrected for background, mass bias and interferences": "rat-norm-94Zr-90Zr",
    "{species} ratio, normalized to 94Zr/90Zr corrected for background, mass bias and interferences, using 101Ru for Ru correction": "rat-norm-94Zr-90Zr-101Ru-corr",
    "{species} ratio, normalized to 94Zr/90Zr corrected for background, mass bias and interferences, using 99Ru for Ru correction": "rat-norm-94Zr-90Zr-99Ru-corr",
    "{species} signal (lines 1-{index}), {species} concentration (lines {index}-{index})": "sig-conc-lines",
    "{species}( ratio measured on Counter": "rat-Counter-paren",
    "{species}/Cl concentration (atoms/g)": "{X}-over-Cl-conc-atoms-per-g",
    u"\u00b5{species}, 142Nd/144Nd normalised to NIST SRM 3147a": "mu{X}-142Nd-144Nd-norm-NIST-SRM3147a",
    u"\u03b4{species} value, in permil (\u2030)": "delta{X}-permil",
    u"\u03b5{species}, 94Zr/90Zr normalized, \u03b5-values using bracketing method": "eps{X}-norm-94Zr-90Zr-bracket",
    u"\u03b5{species}, 94Zr/90Zr normalized, \u03b5-values using bracketing method, using 101Ru for Ru correction": "eps{X}-norm-94Zr-90Zr-bracket-101Ru-corr",
    u"\u03b5{species}, 94Zr/90Zr normalized, \u03b5-values using bracketing method, using 99Ru for Ru correction": "eps{X}-norm-94Zr-90Zr-bracket-99Ru-corr",
}


# The kinds of thing a property is carried by. name, definition, the SOSA class it sits beside.
UNIT_TYPES = {
    "material": ("Material",
                 "A material that is analysed: the sample, or a part or preparation of it. "
                 "The property is a property of that material.",
                 "http://www.w3.org/ns/sosa/Sample"),
    "analysis": ("Analysis",
                 "One analytical measurement: a spot, a run, an acquisition. The property is a "
                 "property of that measurement or of its signal, not of the material.",
                 "http://www.w3.org/ns/sosa/Observation"),
    "result": ("Result",
               "A result an analysis produced: one value of another property. The property is a "
               "property of that result, not of the measurement or of the material.",
               "http://www.w3.org/ns/sosa/Result"),
}

# ABBREV token of a property -> (unit type, the quantity kind its LABEL states). Written for
# the multi-species properties; a concentration reported for one or two species has a row too.
# AUTHORED: no record states either. None where the label does not say.
_M, _A, _R = "material", "analysis", "result"
# THE CONCENTRATION FAMILIES (2026-12-31). "Concentration" names no quantity kind: the records
# use it for a mass ratio, a gas volume per gram and a count of atoms per gram alike, so each
# row is read from what the label and unit say the amount is divided by.
#   `ppm`, and `wt%` beside it     MassFraction. A ppm is a ratio, so it is not a per-volume
#                                  concentration, and in geochemistry it is by mass unless it
#                                  says ppmv or ppma. NOT CHECKED for the two families measured
#                                  on a SOLUTION (`calc-conc-ppm`, `conc-aliq-ICP`), where a
#                                  laboratory may write ppm for mg/L.
#   `10-8 cm3/g`, atoms/g          AmountOfSubstancePerUnitMass. A noble-gas volume at standard
#                                  conditions is an amount of gas, which is why the same
#                                  technique reports mol/g elsewhere; QUDT's kind for the bare
#                                  unit, SpecificVolume, is the volume a material itself
#                                  occupies per mass and would be the wrong concept.
#   an absolute 1-sigma on either  the kind of the quantity it qualifies. `1s-unc-conc` states
#                                  no unit; one file (10.60707/1dst-en63) shows a concentration
#                                  of 3.50E+10 beside an error of 6.57E+08, so it is absolute.
_PER_MASS = "AmountOfSubstancePerUnitMass"
FAMILY = {
    "1s-err-Isot-Rat": (_A, None), "1s-err-ion-inten-A-Faraday": (_A, "ElectricCurrent"),
    "1s-err-ion-inten-cps-Counter": (_A, "Frequency"), "1s-tot-err-conc-cm3g-Counter": (_A, _PER_MASS),
    "1s-tot-err-rat-Counter": (_A, None), "1s-unc-activ": (_A, None), "1s-unc-conc": (_A, _PER_MASS),
    "2sd-mean-eps{X}": (_A, None), "2se-mass-bias-corr-rat": (_A, None),
    "2se-mean-eps{X}": (_A, None), "2se-mu{X}": (_A, None), "Isot-Rat": (_M, None),
    "L-value": (_A, None), "Z-corr": (_R, "DimensionlessRatio"),
    "abs-corr": (_R, "DimensionlessRatio"),
    "abund-in-wt-pct": (_M, "MassFraction"), "abund-mol": (_M, "AmountOfSubstance"),
    "abund-norm-molar": (_M, None), "abund-oxide-wt-pct": (_M, "MassFraction"),
    "abund-wt-pct": (_M, "MassFraction"), "aliq-num-ICP": (_A, None),
    "avg-curr-nA": (_A, "ElectricCurrent"), "avg-sig-inten": (_A, None),
    "bkg-xray-cps": (_A, None), "blank-over-sam": (_A, None), "calc-conc-ppm": (_M, "MassFraction"),
    "calc-err-RSD": (_A, None), "cation": (_M, None), "conc-aliq-ICP": (_M, "MassFraction"),
    "conc-cm3g-Counter": (_M, _PER_MASS), "conc-sam": (_M, "MassFraction"), "count-rate": (_A, "Frequency"),
    "counts-{X}-isot": (_A, "Count"), "det-lim": (_A, None), "det-lim-3s": (_A, None),
    "eps{X}-bracket": (_M, None), "err-pct": (_A, None),
    "fluor-corr": (_R, "DimensionlessRatio"),
    "ion-inten-A-Faraday": (_A, "ElectricCurrent"), "ion-inten-cps-Counter": (_A, "Frequency"),
    "ion-sig-cps": (_A, "Frequency"), "mass-pct-elem": (_M, "MassFraction"),
    "mass-pct-oxide": (_M, "MassFraction"), "max-curr-nA": (_A, "ElectricCurrent"),
    "mean-eps{X}": (_M, None), "min-curr-nA": (_A, "ElectricCurrent"), "mole-pct": (_M, None),
    "mu{X}-norm-Jndi1": (_M, None), "mu{X}-norm-NIST-SRM3147a": (_M, None),
    "norm-pct": (_M, None), "norm-pct-oxide": (_M, None), "peak-count-time": (_A, None),
    "peak-xray-cps": (_A, None), "rat": (_M, None), "rat-Counter": (_M, None),
    "rat-mass-bias-corr": (_M, None), "rat-norm-49Ti-47Ti": (_M, None), "raw-KED": (_A, None),
    "raw-k-rat": (_A, None), "sd-3s": (_A, None), "sig": (_A, None), "sig-rat": (_A, None),
    "unc-ion-sig-cps": (_A, "Frequency"), "unk-k-rat": (_A, None),
    "wt-pct": (_M, "MassFraction"), "wt-pct-elem": (_M, "MassFraction"),
    "wt-pct-oxide": (_M, "MassFraction"), "xray-cps-per-nA": (_A, None), "{X}": (_M, None),
    # concentration properties reported for one or two species: the twins of the families above
    "conc-ICP": (_M, "MassFraction"), "Fe-conc-aliq-{X}-line": (_M, "MassFraction"),
    "avg-conc-aliq-line-Co2286": (_M, "MassFraction"),
    "avg-conc-aliq-lines-Fe2382-Fe2598-Fe2599": (_M, "MassFraction"),
    "conc-atoms-per-g": (_M, _PER_MASS), "{X}-over-Cl-conc-atoms-per-g": (_M, _PER_MASS),
    "conc-cm3g-Faraday": (_M, _PER_MASS), "1s-tot-err-conc-cm3g-Faraday": (_A, _PER_MASS),
    # NOT given a kind: `sig-conc-lines` and `sig-of-sig-conc-lines-1-125`, one column that is a
    # signal in fA on some lines of the file and a concentration in mol/g on others. Two
    # quantities share the variable, so no one kind is true of it.
}
assert set(FAMILY) <= set(ABBREV.values()), sorted(set(FAMILY) - set(ABBREV.values()))
# The same, for a token `ABBREV_PATTERNS` builds and `FAMILY` therefore cannot name: a
# concentration read from emission lines, in ppm (`Fe-conc-line`, `Co-conc-line2286`,
# `conc-line-Al3961`, `conc-aliq-line-Co2286`).
FAMILY_PATTERNS = [(re.compile(r"^(?:[A-Z][a-z]?-)?conc(?:-aliq)?-line"), (_M, "MassFraction"))]

# A concept ABOVE families, so that a reader can tell a kind of property apart without reading
# labels. token -> (label, definition, the FAMILY tokens under it). AUTHORED.
PARENTS = {
    "correction-factor": (
        "Correction factor",
        "A dimensionless factor applied to another result of the same analysis to correct it. "
        "It is not itself a measurement of the material.",
        ("Z-corr", "abs-corr", "fluor-corr")),
}
assert {t for _, _, fam in PARENTS.values() for t in fam} <= set(FAMILY)
assert not set(PARENTS) & set(ABBREV.values())
assert {t for t, _ in FAMILY.values()} <= set(UNIT_TYPES)

# A property carried by a RESULT says which result: FAMILY token -> the FAMILY token of the
# property whose value carries it. The species then belongs to the carrier and the property is
# ONE concept, not one per species: the absorption correction of the unknown k-ratio of carbon.
# AUTHORED (Stephen, 2026-12-31), and MEASURED the same day on three University of Arizona files
# fetched from the archive (10.60707/07wx-9c57, hksv-r156, zz0q-3p11): over the 480 values with
# wt% >= 1, 100 x (Ix/Ipure) / (Z x A x F) is the reported wt% to a median ratio of 1.000
# (0.975 to 1.017, the k-ratios being rounded to four places). Against Ix/Istd nothing fits. The
# factors DIVIDE: these files report how the matrix changes the intensity, where Probe for EPMA
# prints the reciprocal, one factor that multiplies. Assuming the multiplying form gave 0.59-0.78.
RESULT_CARRIER = {"Z-corr": "unk-k-rat", "abs-corr": "unk-k-rat", "fluor-corr": "unk-k-rat"}
assert set(RESULT_CARRIER) == {t for t, (u, _) in FAMILY.items() if u == _R}
assert set(RESULT_CARRIER.values()) <= set(FAMILY)

_ZAF = ("One of the three ZAF matrix correction factors, which relate the unknown k-ratio of an "
        "element (Ix/Ipure) to its mass fraction C in the specimen. As the ADA files report "
        "them, the factor is the amount by which the matrix changes the intensity relative to "
        "the pure element: Ix/Ipure = C x Z x A x F, so C = (Ix/Ipure) / (Z x A x F), and a value "
        "below 1 means the matrix lowers the intensity. Some software reports the reciprocal, a "
        "factor that multiplies the k-ratio. Each depends on the composition of the specimen, so "
        "it is calculated, by iteration, and not measured.")
# skos:note for a family, a parent or a result-carried property, by token. AUTHORED, from the
# Probe for EPMA manual (v. 14.2.6: glossary, and the analysis printout on its pages 250-252).
NOTES = {
    "raw-k-rat": (
        "Ix/Istd. Numerator: the X-ray intensity of the element's line measured on the unknown. "
        "Denominator: the intensity of the same line measured on the standard assigned to that "
        "element, which is often a compound and not the pure element. Both are net count rates, "
        "corrected for background, dead time, beam drift and interferences. No matrix correction "
        "has been applied. Against a pure-element standard it approximates the mass fraction of "
        "the element (Castaing's first approximation)."),
    "unk-k-rat": (
        "Ix/Ipure. Numerator: the X-ray intensity of the element's line measured on the unknown. "
        "Denominator: the intensity the pure element would give under the same conditions. That "
        "is seldom measured: the ratio is the raw k-ratio (Ix/Istd) multiplied by the standard "
        "k-factor, which is the mass fraction of the element in the standard divided by the ZAF "
        "correction for the element in the standard. Divided by the product of the atomic "
        "number, absorption and fluorescence correction factors reported beside it, it gives the "
        "mass fraction of the element: C = (Ix/Ipure) / (Z x A x F). The standard k-factor "
        "itself is not among the measured variables."),
    "Z-corr": (
        "The Z of ZAF: corrects for the effect of the mean atomic number of the specimen on how "
        "many X-rays the beam generates (electron backscatter and stopping power). " + _ZAF),
    "abs-corr": (
        "The A of ZAF: corrects for the absorption, inside the specimen, of the element's "
        "characteristic X-rays on their way to the detector. " + _ZAF),
    "fluor-corr": (
        "The F of ZAF: corrects for characteristic X-rays of the element excited by X-rays from "
        "other elements in the specimen and not by the beam (secondary fluorescence). " + _ZAF),
    "correction-factor": (
        "In electron microprobe analysis the chain is: raw k-ratio (Ix/Istd) x standard k-factor "
        "= unknown k-ratio (Ix/Ipure); unknown k-ratio / (Z x A x F) = mass fraction. The "
        "factors under this concept are carried by the unknown k-ratio they correct, so the "
        "element is named on that carrier and not on the factor."),
}
assert set(NOTES) <= set(FAMILY) | set(PARENTS)


def _lines(m):
    return "conc-line-" + "-".join(re.findall(r"[A-Z][a-z]?\d+", m.group(1)))


# label families that differ only in a number or an element: pattern -> token
ABBREV_PATTERNS = [(re.compile(rx), repl) for rx, repl in (
    (r"^voltage recorded for the cup at mass (\d+) after electronic baseline correction$", r"cup-volt-mass\1"),
    (r"^voltage recorded (?:at|for) mass (\d+) after electronic baseline correction$", r"volt-mass\1"),
    (r"^([A-Z][a-z]?) concentration based on [A-Z][a-z]? (\d+) A line$", r"\1-conc-line\2"),
    # the same three once the draft has factored the number out as `{index}` (three or more
    # labels differing in nothing else); the rows above still serve a series of one or two
    (r"^voltage recorded for the cup at mass \{index\} after electronic baseline correction$", "cup-volt-mass"),
    (r"^voltage recorded (?:at|for) mass \{index\} after electronic baseline correction$", "volt-mass"),
    (r"^([A-Z][a-z]?) concentration based on [A-Z][a-z]? \{index\} A line$", r"\1-conc-line"),
    (r"^([A-Z][a-z]?) abundance as oxide weight percent$", r"\1-abund-oxide-wt-pct"),
    (r"^\{species\} concentration based on ((?:[A-Z][a-z]?\d+(?:, | and )?)+) lines?$", _lines),
    (r"^\{species\} concentration in aliquot/sample based on ([A-Z][a-z]?\d+) line$", r"conc-aliq-line-\1"),
)]

_TRANSLIT = {u"\u00b5": "mu", u"\u03bc": "mu", u"\u03b5": "eps", u"\u03b4": "delta", "%": "-pct"}
_KIND_CLASS = {"element": "Element", "compound": "Compound", "isotope": "Isotope",
               "isotope ratio": "IsotopeRatio", "labelled": "LabelledSpecies"}


def slug(text, slash="-per-"):
    """An ASCII path segment, spelled out. The fallback where no token was authored."""
    for a, b in _TRANSLIT.items():
        text = text.replace(a, b)
    return re.sub(r"[^A-Za-z0-9]+", "-", text.replace("/", slash)).strip("-") or "x"


def token_for(label):
    """The authored token for a property label, or None where nothing was authored."""
    if label in ABBREV:
        return ABBREV[label]
    for rx, repl in ABBREV_PATTERNS:
        if rx.match(label):
            return rx.sub(repl, label)
    return None


def _distinct(tokens, what):
    seen = collections.Counter(tokens)
    twice = sorted(t for t, c in seen.items() if c > 1)
    assert not twice, "two %s share a token: %s" % (what, twice[:5])


def _lit(s):
    return '"%s"' % s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")


def model(draft):
    """Families, properties and represented variables, as plain dicts, plus the species."""
    props = {(p["property"], p["identifiedBy"]): p for p in draft["properties"]}
    no_species = [v for v in draft["variables"] if not v["species"]]
    members = collections.defaultdict(list)
    for v in draft["variables"]:
        if v["species"]:
            members[(v["property"], v["propertyIdentifiedBy"])].append(v)

    abbr = {k: token_for(k[0]) or slug(k[0].replace("{species}", "")) for k in members}
    ftok = {k: a.replace("{X}", "X") for k, a in abbr.items()}
    _distinct(ftok.values(), "property labels")
    species = {}        # the entities a property points at; a ratio contributes its two isotopes
    for mine in members.values():
        for v in mine:
            if v["speciesKind"] == "isotope ratio":
                for part in v["species"].split("/"):
                    species.setdefault(part, "isotope")
            else:
                species[v["species"]] = v["speciesKind"]
    sslug = {sp: slug(sp) for sp in species}
    _distinct(sslug.values(), "species")

    families, properties, represented, carriers = [], {}, [], set()
    for k in sorted(members, key=ftok.get):
        p, mine = props[k], members[k]
        family = ftok[k] if p["species"] >= MIN_SPECIES else None
        unit_type, label_kind = FAMILY.get(abbr[k]) or next(
            (row for rx, row in FAMILY_PATTERNS if rx.match(abbr[k])), (None, None))
        parent = next((t for t, (_, _, fam) in sorted(PARENTS.items()) if abbr[k] in fam), None)
        templates = [t for t in p["templates"] if "{species}" in t]
        carried = RESULT_CARRIER.get(abbr[k])
        if carried:
            family = None       # one property stands where the family and its members stood
        for v in mine:
            sp = slug(v["species"], "-over-")
            token = (abbr[k].replace("{X}", sp) if "{X}" in abbr[k] else "%s-%s" % (abbr[k], sp))
            label = (p["property"].replace("{species}", v["species"])
                     if "{species}" in p["property"] else "%s [%s]" % (p["property"], v["species"]))
            if carried:
                carrier = "%s-%s" % (carried, sp)
                carriers.add(carrier)
                prop = properties.setdefault(abbr[k], {
                    "token": abbr[k], "label": p["property"], "family": None, "of": k,
                    "unitType": unit_type, "species": None, "speciesKind": None,
                    "parent": parent, "templates": templates})
                assert prop["of"] == k, "two properties share the token %s" % abbr[k]
            else:
                carrier = None
                prop = properties.setdefault(token, {
                    "token": token, "label": label, "family": family, "of": k,
                    "unitType": unit_type,
                    "species": v["species"], "speciesKind": v["speciesKind"]})
                assert (prop["of"], prop["species"]) == (k, v["species"]), \
                    "two properties share the token %s" % token
            unit, unit_kind = UNITS.get(v["unit"], (None, None))
            represented.append({
                "token": token + ("-" + (UNIT_TOKENS.get(v["unit"]) or slug(v["unit"]))
                                  if v["unit"] else ""),
                "property": prop["token"], "label": v["names"][0], "names": v["names"][1:],
                "unitType": unit_type, "carrier": carrier, "unitText": v["unit"], "unit": unit,
                # what the unit text states, else what the label states, else what QUDT offers
                "kind": (unit_kind if unit_kind not in (None, "DimensionlessRatio")
                         else label_kind or unit_kind),
                "instances": v["instances"], "records": v["records"]})
        if family:
            families.append({"token": family, "label": p["property"], "parent": parent,
                             # the name patterns of its species members; a pattern without the
                             # placeholder belongs to a candidate that was left out
                             "templates": templates,
                             "instances": sum(v["instances"] for v in mine),
                             "records": p["records"]})
    _distinct([r["token"] for r in represented], "represented variables")
    # a carrier is a result OF a property; one the records never report is counted, not invented
    return {"families": families,
            "carriers": {c: properties[c]["label"] if c in properties else None
                         for c in sorted(carriers)},
            "properties": sorted(properties.values(), key=lambda x: x["token"]),
            "represented": sorted(represented, key=lambda r: r["token"]),
            "species": species, "sslug": sslug, "no_species": no_species,
            "unabbreviated": sorted(k[0] for k in members if not token_for(k[0]))}


def turtle(m):
    w = []
    w.append("""# GENERATED by tools/draft_measured_represented_variables.py from
# docs/measured_variable_registry_draft.json. A TRIAL. Every IRI under the base is a draft and is
# minted nowhere. Read the tool's docstring for what this modelling does NOT decide.
@base <%s> .
@prefix cdi: <http://ddialliance.org/Specification/DDI-CDI/1.1/RDF/> .
@prefix cdif: <https://w3id.org/cdif/> .
@prefix unit: <%s> .
@prefix quantitykind: <%s> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix schema: <http://schema.org/> .
@prefix draft: <%sterms/> .
""" % (BASE, _U, _K, BASE))

    def block(subject, pairs):
        w.append("<%s>" % subject)
        w.append(" ;\n".join("    %s %s" % (p, o) for p, o in pairs) + " .\n")

    w.append("# ---- unit types: the kind of thing that is the carrier of the property a "
             "variable's value specifies, qualifies or quantifies ----\n")
    for token in sorted(UNIT_TYPES):
        name, definition, beside = UNIT_TYPES[token]
        block("unitType/" + token, [("a", "cdi:UnitType"), ("schema:name", _lit(name)),
                                    ("cdif:definition", _lit(definition)),
                                    ("rdfs:seeAlso", "<%s>" % beside)])
    for c, label in m["carriers"].items():
        # the kind of result that carries a property: every value of ONE other property
        block("unitType/result/" + c, [
            ("a", "cdi:UnitType"), ("schema:name", _lit(label or c)),
            ("skos:broader", "<unitType/result>")] + [
            ("draft:resultOf", "<property/%s>" % c)] * bool(label))

    w.append("# ---- properties: a family where %d or more species share one, then its members ----\n"
             % MIN_SPECIES)
    # Not `properties`: under the shared base that is the scheme of the procedure parameters.
    block("measuredProperties", [("a", "skos:ConceptScheme"),
                         ("skos:prefLabel", _lit("ADA measured properties (draft)"))])

    def labelled(label, token=None):
        # As draft_variable_registry.py writes its properties: the preferred label again for a
        # reader that looks for rdfs:label and not SKOS, and a note. The note is EMPTY, a slot
        # for content a person adds later, except where `NOTES` holds one for the token.
        return [("rdfs:label", _lit(label)), ("skos:note", _lit(NOTES.get(token, "")))]

    for token, (name, definition, _) in sorted(PARENTS.items()):
        block("propertyFamily/" + token, [
            ("a", "skos:Concept"), ("skos:inScheme", "<measuredProperties>"),
            ("skos:prefLabel", _lit(name))] + labelled(name, token) + [
            ("skos:definition", _lit(definition))])
    for f in m["families"]:
        block("propertyFamily/" + f["token"], [
            ("a", "skos:Concept"), ("skos:inScheme", "<measuredProperties>"),
            ("skos:prefLabel", _lit(f["label"]))] + labelled(f["label"], f["token"]) + [
            ("skos:broader", "<propertyFamily/%s>" % f["parent"])] * bool(f["parent"]) + [
            ("skos:altLabel", _lit(t)) for t in f["templates"] if t != f["label"]] + [
            ("draft:instances", str(f["instances"])), ("draft:records", str(f["records"]))])
    for p in m["properties"]:
        pairs = [("a", "skos:Concept"), ("skos:inScheme", "<measuredProperties>"),
                 ("skos:prefLabel", _lit(p["label"]))]
        # a result-carried property is ONE concept and takes the note its family would have had
        pairs += labelled(p["label"], p["token"] if not p["species"] else None)
        if p["family"] or p.get("parent"):
            pairs.append(("skos:broader", "<propertyFamily/%s>" % (p["family"] or p["parent"])))
        pairs += [("skos:altLabel", _lit(t)) for t in p.get("templates", ())]
        if not p["species"]:
            pass                # the species is named on the carrier, not here
        elif p["speciesKind"] == "isotope ratio":
            num, den = p["species"].split("/")
            pairs += [("draft:numerator", "<species/%s>" % m["sslug"][num]),
                      ("draft:denominator", "<species/%s>" % m["sslug"][den])]
        else:
            # Carbon is a CONSTITUENT of the material in `C wt%`. It is not a constituent of a
            # count rate or a correction factor: there it is the ANALYTE the measurement
            # concerns. Where no FAMILY row gives a unit type, the first reading is kept.
            pairs.append(("draft:analyte" if p["unitType"] == "analysis" else "draft:constituent",
                          "<species/%s>" % m["sslug"][p["species"]]))
        block("property/" + p["token"], pairs)

    w.append("# ---- species: draft entities, linked to no external vocabulary ----\n")
    for sp in sorted(m["species"], key=lambda x: m["sslug"][x]):
        block("species/" + m["sslug"][sp], [("a", "draft:%s" % _KIND_CLASS[m["species"][sp]]),
                                            ("rdfs:label", _lit(sp))])

    w.append("# ---- represented variables: a property, its unit type, quantity kind and unit ----\n")
    for r in m["represented"]:
        pairs = [("a", "cdi:RepresentedVariable"), ("schema:name", _lit(r["label"]))]
        pairs += [("cdif:displayLabel", _lit(n)) for n in r["names"]]
        pairs.append(("cdif:usesConcept", "<property/%s>" % r["property"]))
        if r["unitType"]:
            pairs.append(("cdif:measures", "<unitType/%s>" % "/".join(
                [r["unitType"]] + [r["carrier"]] * bool(r["carrier"]))))
        if r["kind"]:
            pairs.append(("cdif:unitOfMeasureKind", "quantitykind:" + r["kind"]))
        if r["unit"]:
            pairs.append(("cdif:describedUnitOfMeasure", "unit:" + r["unit"]))
        if r["unitText"]:
            pairs.append(("cdif:simpleUnitOfMeasure", _lit(r["unitText"])))
        pairs += [("draft:instances", str(r["instances"])), ("draft:records", str(r["records"]))]
        block("representedVariable/" + r["token"], pairs)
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

    def line(label, hit):
        print("%-47s%5d  (%d instances)" % (label, len(hit), sum(r["instances"] for r in hit)))

    kinds = collections.Counter(m["species"].values())
    print("property families (%d or more species)           %5d" % (MIN_SPECIES, len(m["families"])))
    print("properties (label x species)                    %5d  (%d in a family)" % (
        len(m["properties"]), sum(1 for p in m["properties"] if p["family"])))
    line("represented variables (property x unit)", rep)
    print("species entities                                %5d  (%s)" % (
        len(m["species"]), ", ".join("%d %s" % (c, k) for k, c in sorted(kinds.items()))))
    for token in sorted(UNIT_TYPES):
        line("  unit type %s" % token, [r for r in rep if r["unitType"] == token])
    line("  NO unit type (property has no FAMILY row)", [r for r in rep if not r["unitType"]])
    print("  result unit types (one per carrying result)   %5d  (%d of them a result of NO "
          "property in the draft)" % (len(m["carriers"]),
                                      sum(1 for v in m["carriers"].values() if not v)))
    line("  a specific quantity kind",
         [r for r in rep if r["kind"] not in (None, "DimensionlessRatio")])
    line("  only DimensionlessRatio", [r for r in rep if r["kind"] == "DimensionlessRatio"])
    line("  NO quantity kind", [r for r in rep if not r["kind"]])
    line("  a QUDT unit", [r for r in rep if r["unit"]])
    line("  no unit text at all", [r for r in rep if not r["unitText"]])
    by_prop = collections.defaultdict(set)
    for r in rep:
        by_prop[r["property"]].add(r["kind"])
    print("properties in more than one unit                %5d" % sum(
        c > 1 for c in collections.Counter(r["property"] for r in rep).values()))
    print("properties whose units give different kinds     %5d  (two properties, or one whose"
          " basis the record leaves unstated)" % sum(len(k) > 1 for k in by_prop.values()))
    unmapped = collections.Counter()
    for r in rep:
        if r["unitText"] and not r["unit"]:
            unmapped[r["unitText"]] += 1
    print("unit texts with no QUDT unit: " + ", ".join(
        "%s (%d)" % kv for kv in sorted(unmapped.items(), key=lambda kv: (-kv[1], kv[0]))))
    print("property labels with no authored token (spelled out instead): %d%s" % (
        len(m["unabbreviated"]), "".join("\n    " + lab for lab in m["unabbreviated"])))
    print("candidates left out, no species: %d candidates, %d instances" % (
        len(m["no_species"]), sum(v["instances"] for v in m["no_species"])))
    if a.out:
        with io.open(a.out, "w", encoding="utf-8", newline="\n") as f:
            f.write(turtle(m))
        print("\nwrote %s" % a.out)
    else:
        print("\ndry run; --out <file.ttl> to write the Turtle")


if __name__ == "__main__":
    sys.exit(main())
