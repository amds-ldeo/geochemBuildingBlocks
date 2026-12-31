#!/usr/bin/env python
"""PROTOTYPE: draft RepresentedVariables from the measured variables ADA records actually carry.

Report-only. Reads `public.json_table` in ada2 (read-only session) and writes nothing unless
`--out` is given. NOTHING consumes its output, it is not a stage of `regenerate.py`, and no
workflow runs it.

WHY THE RECORDS AND NOT THE REGISTRIES. `draft_variable_registry.py` factors `_sources/registry/`,
which holds the PROCEDURE and SESSION parameters a TAPP defines. The variables a DATASET reports
-- the members of `schema:variableMeasured` -- are a different population, defined by no
workbook: they are the column headers of what was deposited. Every one is typed
`cdi:InstanceVariable` and none links to anything shared (no `schema:propertyID`, no unit code),
so the RepresentedVariable layer has to be derived from the corpus.

THE NAMES FACTOR. `Co Bg cnt (cps)`, `Mn Bg cnt (cps)` and `Fe Bg cnt (cps)` are one PROPERTY
(background count rate) reported for three SPECIES. So a name is split into

    species    an element, compound, isotope or isotope ratio found in the name
    template   the name with that token replaced by `{species}`   ->  `{species} Bg cnt (cps)`

and a candidate RepresentedVariable is (property, species, unit). The property is identified by
the DESCRIPTION when the record gives an informative one -- which is how `Al Bg cnt (cps)` and
`Al(BG+)`, two templates, land on one property -- and by the template otherwise.

A SPLIT IS ACCEPTED ON EVIDENCE, NOT ON SHAPE. Element symbols collide with ordinary column
names: `Y` is yttrium or a coordinate, `P1` is a point, `In`, `As` and `No` are words, and `BHVO`
parses as four elements. Three rules, in order:

  * An ISOTOPE or ISOTOPE RATIO (`52Cr`, `40Ar/36Ar`, `AR36`) is taken at sight, provided the
    mass number is one the element could have -- which is what keeps `100K` a temperature.
  * Any other token is a species only when the TEMPLATE it leaves behind is shared by at least
    MIN_SUPPORT distinct species, at least MIN_STRONG of them more than a one-letter symbol.
  * A name that is NOTHING BUT such a token (`Y`, `Ir`, `P1`) leaves no template to test, so its
    RECORD decides: it is a species where the same record carries enough other such names, and
    an ordinary column otherwise.

Whatever fails stays UNFACTORED and is reported as such -- never guessed. A token carrying a
number of 10 or more that is not an isotope (`Al3961`, `CO44`) is kept verbatim as `labelled`:
it may be an emission line or a mass, and a pattern does not get to decide which.

A NUMERIC INDEX IS FACTORED THE SAME WAY. `... at measurement point 1 on particle 47` and `...
point 2 on particle 48` are one property reported per point and particle, so the number becomes
`{index}` where at least MIN_SUPPORT texts differ in nothing else; see index_templates(). The
index stays part of the candidate variable, as the species does. Properties are keyed WITHOUT
REGARD TO CASE (`time`, `Time`), except a name that is nothing but a possible species token.

EACH PROPERTY AND CANDIDATE LISTS ITS `recordIds`, the DOI of every record carrying it, so that
`variable_similarity.py --measured` can ask whether one dataset carries two properties.

Members carrying `schema:value` are excluded and counted: in these records that property holds
the nil token the loader writes for a pinned variable it could not supply, so they are
placeholders, not measured variables.

Usage:
    python tools/draft_measured_variable_registry.py               # measure and report
    python tools/draft_measured_variable_registry.py --out <file.json>
    python tools/draft_measured_variable_registry.py --top 60

Connects with ADA_NAME / DB_2024_USER / DB_2024_PASSWORD / DB_2024_HOST / DB_2024_PORT, as
`build_html_views.py --source ada2` does. Needs psycopg2 (requirements-db.txt).
"""
import argparse
import collections
import io
import json
import os
import re
import sys

MIN_SUPPORT = 3   # distinct species that must share a template
MIN_STRONG = 2    # of which this many must not be a bare single letter

# In order of atomic number, which the isotope plausibility check reads off the position.
_BY_Z = """H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn
Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu
Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm
Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og""".split()
Z = {sym: i + 1 for i, sym in enumerate(_BY_Z)}
ELEMENTS = set(Z)

_EL = "(?:%s)" % "|".join(sorted(ELEMENTS, key=lambda s: (-len(s), s)))
_ISO = r"(\d{1,3})(%s)" % _EL
_B, _E = r"(?<![A-Za-z0-9])", r"(?![A-Za-z0-9])"
_RATIO = re.compile(_B + _ISO + r"\s*/\s*" + _ISO + _E)
_ISOTOPE = re.compile(_B + _ISO + _E)
# AR36, XE126: the noble-gas convention, symbol in capitals and the mass number after it. Only
# for a two-letter symbol -- `K40` and `H2` are left to _FORMULA, where a count decides.
_ISOTOPE_UPPER = re.compile(_B + r"([A-Z]{2})(\d{1,3})" + _E)
_FORMULA = re.compile(_B + r"(?:%s\d*)+" % _EL + _E)
_PART = re.compile(r"(%s)(\d*)" % _EL)

_UNINFORMATIVE = {"", "missing", "n/a", "none", "unknown"}

# A description the records get WRONG, and what this draft reads in its place. AUTHORED
# (Stephen, 2026-12-31). Keyed by (column name, description as the records write it), so a fix
# cannot reach another column. The records themselves are NOT changed and still say calcium on
# a cerium column; the summary counts the rows corrected, so the divergence stays a number.
DESCRIPTION_FIXES = {
    ("ExtCal.Average 140Ce (KED)", "calculated concentraions of 140Ca in ppm"):
        "calculated concentration of 140Ce in ppm",
    ("Ce", "calculated concentraions of Ca in ppm"): "calculated concentration of Ce in ppm",
}
# A misspelling, corrected wherever a description carries it. To the SINGULAR: a species has one
# concentration at a time, so the plural the records meant is wrong as well as misspelled.
DESCRIPTION_SPELLING = {"concentraions": "concentration"}


def corrected(name, desc):
    """The description to read for this column, and whether it differs from the record's."""
    fixed = DESCRIPTION_FIXES.get((name, desc), desc)
    for wrong, right in DESCRIPTION_SPELLING.items():
        fixed = fixed.replace(wrong, right)
    return fixed, fixed != desc
_SURE = ("isotope", "isotope ratio")


def _ws(s):
    return re.sub(r"\s+", " ", s or "").strip()


def _plausible(mass, sym):
    """Could `sym` have this mass number? 2Z-2 <= A <= 3Z (and at least 1), which the isotopes
    anyone measures satisfy and `100K`, `4K` and `20C` do not. The lower bound is what stops
    `CO44` -- CO2 at mass 44 in a noble-gas run -- being read as cobalt-44."""
    return max(1, 2 * Z[sym] - 2) <= int(mass) <= 3 * Z[sym]


def candidates(name):
    """[(species, kind, template, token as written, token length)] for each possible species."""
    out, seen = [], set()

    def add(m, species, kind):
        if m.span() not in seen:
            seen.add(m.span())
            out.append((species, kind, _ws(name[:m.start()] + "{species}" + name[m.end():]),
                        m.group(0), m.end() - m.start()))

    for m in _RATIO.finditer(name):
        if _plausible(m.group(1), m.group(2)) and _plausible(m.group(3), m.group(4)):
            add(m, "%s%s/%s%s" % m.groups(), "isotope ratio")
    for m in _ISOTOPE.finditer(name):
        if _plausible(m.group(1), m.group(2)):
            add(m, m.group(1) + m.group(2), "isotope")
    for m in _ISOTOPE_UPPER.finditer(name):
        sym = m.group(1).capitalize()
        if sym in ELEMENTS and _plausible(m.group(2), sym):
            add(m, m.group(2) + sym, "isotope")
    for m in _FORMULA.finditer(name):
        token = m.group(0)
        counts = [int(c) for _, c in _PART.findall(token) if c]
        if token in ELEMENTS:
            kind = "element"
        elif any(c >= 10 for c in counts):
            kind = "labelled"
        else:
            kind = "compound"
        add(m, token, kind)
    return out


def _weak(label):
    """One one-letter symbol, with or without a number: `Y`, `S`, `P1`, `C2`. The tokens most
    likely to be a coordinate, a point or a channel rather than a species."""
    return re.match(r"^[A-Z]\d*$", label) is not None


_NUMBER = re.compile(r"\d+(?:\.\d+)?")


def numbers(text):
    """[(start, end)] of each number in `text` that could be an INDEX.

    Not a number inside a piece of chemistry: an isotope or isotope ratio (`49Ti/47Ti`), or a
    formula or labelled token (`H2O`, `Mg2852`). Those say WHAT was measured or by which line,
    and stay literal. A one-letter symbol with a number (`P1`, `C2`) is NOT protected: it failed
    as a species, and it is as likely a point or a channel.
    """
    protected = []
    for m in _RATIO.finditer(text):
        if _plausible(m.group(1), m.group(2)) and _plausible(m.group(3), m.group(4)):
            protected.append(m.span())
    for m in _ISOTOPE.finditer(text):
        if _plausible(m.group(1), m.group(2)):
            protected.append(m.span())
    for m in _ISOTOPE_UPPER.finditer(text):
        sym = m.group(1).capitalize()
        if sym in ELEMENTS and _plausible(m.group(2), sym):
            protected.append(m.span())
    for m in _FORMULA.finditer(text):
        if re.search(r"\d", m.group(0)) and not _weak(m.group(0)):
            protected.append(m.span())
    return [m.span() for m in _NUMBER.finditer(text)
            if not any(a <= m.start() < b for a, b in protected)]


def index_templates(texts):
    """{text: (template, index values)} for each text that is one of a numbered SERIES.

    `Biconical reflectance at measurement point 1 on particle 47` and `... point 2 on particle
    48` are one property reported once per point and particle, exactly as `Fe Bg cnt` and `Mn Bg
    cnt` are one property reported once per species. So a number is factored out to `{index}`
    the way a species is factored out to `{species}`, and on the same evidence: only where the
    text it leaves behind is shared by at least MIN_SUPPORT texts that differ in nothing else.
    Two texts differing in a number are left alone, as two species sharing a template are.

    A number that is the SAME in every member of the series is not an index and stays as
    written: the `1` of `accuracy of 1%`, the `10` of `10-8 cm3/g`. Texts are compared without
    regard to case.
    """
    groups = collections.defaultdict(lambda: collections.defaultdict(list))
    for t in sorted(set(texts)):
        spans = numbers(t)
        if spans:
            masked, last = [], 0
            for a, b in spans:
                masked.append(t[last:a])
                last = b
            masked.append(t[last:])
            groups["\x00".join(masked).lower()][t.lower()].append((t, spans))
    out = {}
    for members in groups.values():
        if len(members) < MIN_SUPPORT:
            continue
        every = [ts for same in members.values() for ts in same]
        width = len(every[0][1])
        varies = [len({t[spans[j][0]:spans[j][1]] for t, spans in every}) > 1
                  for j in range(width)]
        for t, spans in every:
            parts, values, last = [], [], 0
            for (a, b), v in zip(spans, varies):
                if v:
                    parts.append(t[last:a] + "{index}")
                    values.append(t[a:b])
                    last = b
            parts.append(t[last:])
            out[t] = ("".join(parts), tuple(values))
    return out


def fetch(limit=None):
    """Yield (record key, [technique names], [variableMeasured members]) from ada2."""
    try:
        import psycopg2
    except ImportError:
        raise SystemExit("needs psycopg2: pip install -r requirements-db.txt")
    conn = psycopg2.connect(database=os.environ.get("ADA_NAME"),
                            user=os.environ.get("DB_2024_USER"),
                            password=os.environ.get("DB_2024_PASSWORD"),
                            host=os.environ.get("DB_2024_HOST"),
                            port=os.environ.get("DB_2024_PORT"))
    conn.set_session(readonly=True)
    cur = conn.cursor()
    cur.execute("SELECT doi, jsonobject -> 'schema:measurementTechnique', "
                "jsonobject -> 'schema:variableMeasured' FROM public.json_table ORDER BY doi"
                + (" LIMIT %d" % limit if limit else ""))
    for doi, tech, vm in cur:
        tech = tech if isinstance(tech, list) else [tech] if tech else []
        vm = vm if isinstance(vm, list) else [vm] if vm else []
        yield (doi,
               sorted({_ws(t.get("schema:name") if isinstance(t, dict) else str(t))
                       for t in tech} - {""}),
               [v for v in vm if isinstance(v, dict)])
    conn.close()


def build(records):
    """The draft, as a plain dict. `records` is what fetch() yields."""
    n_records = with_property = placeholders = n_corrected = 0
    rows = []     # (record, techniques, name, unit, description)
    for key, techs, vm in records:
        n_records += 1
        with_property += bool(vm)
        for v in vm:
            if "schema:value" in v:
                placeholders += 1
                continue
            name = v.get("schema:name")
            if not isinstance(name, str) or not _ws(name):
                continue
            unit = _ws(v.get("schema:unitText") if isinstance(v.get("schema:unitText"), str) else "")
            desc = v.get("schema:description")
            desc, changed = corrected(_ws(name), _ws(desc if isinstance(desc, str) else ""))
            n_corrected += changed
            rows.append((key, techs, _ws(name), "" if unit.lower() == "missing" else unit, desc))

    names = sorted({r[2] for r in rows})
    cands = {n: candidates(n) for n in names}

    # Template support: which distinct species leave this template behind.
    support = collections.defaultdict(set)
    for n in names:
        for label, _, template, _, _ in cands[n]:
            support[template].add(label)

    def accepted(template):
        sp = support[template]
        return len(sp) >= MIN_SUPPORT and sum(not _weak(s) for s in sp) >= MIN_STRONG

    # One choice per name: the best-supported template, the longer token on a tie -- so an
    # isotope RATIO beats the numerator inside it, whose template can never have more support.
    choice, undecided = {}, {}
    for n in names:
        ok = [c for c in cands[n]
              if c[1] in _SURE or (c[2] != "{species}" and accepted(c[2]))]
        if ok:
            choice[n] = max(ok, key=lambda c: (len(support[c[2]]), c[4], c[0]))
        else:
            bare = [c for c in cands[n] if c[2] == "{species}"]
            if bare:
                undecided[n] = bare[0]

    # A name that is nothing but a token is a species only in a record carrying enough of them.
    per_record = collections.defaultdict(set)
    for key, _, name, _, _ in rows:
        if name in undecided:
            per_record[key].add(undecided[name][0])
    bare_ok = {k for k, sp in per_record.items()
               if len(sp) >= MIN_SUPPORT and sum(not _weak(s) for s in sp) >= MIN_STRONG}

    # First pass: the species, per row. The index series are found ACROSS the corpus, so they
    # need every row's template and description before any property is keyed.
    split = []    # (species, kind, template, description with the species factored, informative)
    factored_instances = 0
    for key, techs, name, unit, desc in rows:
        c = choice.get(name)
        if c is None and key in bare_ok:
            c = undecided.get(name)
        if c is None:
            species = kind = None
            template, desc_t = name, desc
        else:
            species, kind, template, token = c[0], c[1], c[2], c[3]
            # As a whole token only: a bare `desc.replace` turns phosphorus's "Peak counting
            # time" into "{species}eak counting time" and splits one property into two.
            desc_t = _ws(re.sub(_B + re.escape(token) + _E, "{species}", desc))
            factored_instances += 1
        informative = (desc_t.lower() not in _UNINFORMATIVE and desc_t.lower() != name.lower()
                       and desc_t.lower() != template.lower())
        split.append((species, kind, template, desc_t, informative))

    # Descriptions and column-name templates are two populations, and a series is looked for
    # within each: a description is not one of a series because three column names are.
    desc_index = index_templates(s[3] for s in split if s[4])
    name_index = index_templates(s[2] for s in split)

    # A name that is nothing but a possible species token keeps its case: `CO` is not `Co`.
    bare_names = {n for n in names if any(c[2] == "{species}" for c in cands[n])}

    props = {}
    variables = {}
    unfactored = collections.defaultdict(lambda: {"instances": 0, "records": set()})
    for (key, techs, name, unit, desc), (species, kind, template, desc_t, informative) in zip(
            rows, split):
        template, name_idx = name_index.get(template, (template, ()))
        desc_t, desc_idx = desc_index.get(desc_t, (desc_t, ())) if informative else (desc_t, ())
        index = desc_idx if informative else name_idx
        # WITHOUT REGARD TO CASE: `time` and `Time` are one property. See bare_names.
        pkey = (("description", desc_t.lower()) if informative
                else ("name", template if species is None and name in bare_names
                      else template.lower()))
        p = props.setdefault(pkey, {
            "labels": collections.Counter(), "templates": collections.Counter(),
            "units": collections.Counter(), "species": set(), "records": set(),
            "indices": set(),
            "techniques": collections.Counter(), "instances": 0})
        if index:
            p["indices"].add(index)
        p["labels"][desc_t if informative else template] += 1
        p["templates"][template] += 1
        p["units"][unit] += 1
        p["instances"] += 1
        p["records"].add(key)
        if species:
            p["species"].add(species)
        for t in techs:
            p["techniques"][t] += 1
        # The index stays part of the VARIABLE, as the species does: a pattern cannot tell a
        # particle number from the mass number in `delta66Zn`, and only the first is safe to
        # collapse.
        v = variables.setdefault((pkey, species, unit, index), {
            "kind": kind, "names": collections.Counter(), "records": set(), "instances": 0})
        v["names"][name] += 1
        v["instances"] += 1
        v["records"].add(key)
        if species is None:
            unfactored[name]["instances"] += 1
            unfactored[name]["records"].add(key)

    def label(pkey):
        return props[pkey]["labels"].most_common(1)[0][0]

    out_props = sorted(({
        "property": label(k), "identifiedBy": k[0],
        "templates": [t for t, _ in sorted(p["templates"].items(), key=lambda kv: (-kv[1], kv[0]))],
        "units": dict(sorted(p["units"].items(), key=lambda kv: (-kv[1], kv[0]))),
        "species": len(p["species"]), "indices": len(p["indices"]),
        "instances": p["instances"], "records": len(p["records"]),
        # The DOI of each record, so that two properties can be asked whether one DATASET
        # carries both -- the fact that separates two columns of one table from two
        # laboratories' words for one column. A count cannot answer that.
        "recordIds": sorted(p["records"]),
        "techniques": dict(sorted(p["techniques"].items(), key=lambda kv: (-kv[1], kv[0]))[:5]),
    } for k, p in props.items()), key=lambda d: (-d["species"], -d["instances"], d["property"]))

    out_vars = sorted(({
        "@type": ["cdi:RepresentedVariable"],
        "property": label(k[0]), "propertyIdentifiedBy": k[0][0],
        "species": k[1], "speciesKind": v["kind"], "unit": k[2], "index": list(k[3]),
        "instances": v["instances"], "records": len(v["records"]),
        "recordIds": sorted(v["records"]),
        "names": [n for n, _ in sorted(v["names"].items(), key=lambda kv: (-kv[1], kv[0]))],
    } for k, v in variables.items()),
        key=lambda d: (-d["instances"], d["property"], d["species"] or "", d["unit"],
                       d["index"]))

    return {
        "generated_by": "tools/draft_measured_variable_registry.py",
        "source": "public.json_table, schema:variableMeasured",
        "summary": {
            "records": n_records,
            "records carrying schema:variableMeasured": with_property,
            "records carrying a measured variable": len({r[0] for r in rows}),
            "placeholder members excluded (carry schema:value)": placeholders,
            "instances": len(rows),
            "distinct names": len(names),
            "names factored": len(choice),
            "names decided per record (a bare token)": len(undecided),
            "instances factored": factored_instances,
            "instances unfactored": len(rows) - factored_instances,
            "property candidates": len(props),
            "properties identified by description": sum(k[0] == "description" for k in props),
            "properties reported for 3+ species": sum(len(p["species"]) >= 3 for p in props.values()),
            "properties that are a numbered series": sum(bool(p["indices"]) for p in props.values()),
            "index values across those series": sum(len(p["indices"]) for p in props.values()),
            "RepresentedVariable candidates": len(variables),
            "instances with no unit": sum(not r[3] for r in rows),
            "instances with no informative description": sum(
                r[4].lower() in _UNINFORMATIVE or r[4].lower() == r[2].lower() for r in rows),
            "instances whose description was corrected (authored)": n_corrected,
        },
        "properties": out_props,
        "variables": out_vars,
        "unfactored": [{"name": n, "instances": u["instances"], "records": len(u["records"])}
                       for n, u in sorted(unfactored.items(),
                                          key=lambda kv: (-kv[1]["instances"], kv[0]))],
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", help="write the draft as JSON")
    ap.add_argument("--top", type=int, default=30, help="properties to print (default 30)")
    ap.add_argument("--limit", type=int, help="read only the first N records, for a quick look")
    a = ap.parse_args()

    draft = build(fetch(a.limit))
    for k, v in draft["summary"].items():
        print("%-52s %s" % (k, v))
    print("\nproperties, by how many species report them:")
    for p in draft["properties"][:a.top]:
        print("  %3d species %5d inst %4d rec  %-44s %s" % (
            p["species"], p["instances"], p["records"], p["property"][:44],
            " | ".join(p["templates"][:3])[:70]))
    print("\nmost-used unfactored names:")
    print("  " + ", ".join("%s (%d)" % (u["name"], u["instances"]) for u in draft["unfactored"][:25]))
    if a.out:
        with io.open(a.out, "w", encoding="utf-8", newline="\n") as f:
            json.dump(draft, f, indent=1, ensure_ascii=False)
            f.write("\n")
        print("\nwrote %s" % a.out)
    else:
        print("\ndry run; --out <file.json> to write the draft")


if __name__ == "__main__":
    sys.exit(main())
