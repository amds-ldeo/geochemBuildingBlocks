#!/usr/bin/env python3
"""Carry a schema-path sidecar from one revision of a TAPP source table to the next.

A sidecar is hand-curated — 996 paths across nine techniques, many of them corrected by a human
after the bootstrap guessed wrong. When the library ships a new revision of a workbook, almost all
of that work still applies: the 2026-08 delivery renames Protocol to Procedure and adds rows, but it
does not re-plan where anything lives. Re-bootstrapping would throw the corrections away, so this
carries them across instead, and flags only what is genuinely new.

Three things move, and they must move together:

  Metadata Item   renamed by the delivery's own rules (Protocol -> Procedure, slash spacing)
  Schema Path     selector literals quote the item name, e.g.
                    schema:additionalProperty[schema:name='Cross Validation Protocol Requirement']
                  so a renamed item whose selector is left alone silently splits into two parameters
  tiers/Data Type refreshed from the new source (context columns, not authoritative)

Matching is tried exact, then by rename rule, then normalized (case- and punctuation-insensitive) —
the last because selectors and item names have drifted apart on punctuation already: the XCT item is
`Cross-Validation Protocol Requirement` while its own selector reads `Cross Validation …`.

`Source` and `Notes` are preserved verbatim: they record WHY a path is what it is, and a migration
is not new evidence. New rows arrive as `flagged` with a blank path, which is the existing signal
for "a human still has to place this".

    python tools/migrate_sidecar.py <tapp> --source <new table>          # report only
    python tools/migrate_sidecar.py <tapp> --source <new table> --write
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_tapp as b
import schemapath_io
import tapp_source
import _tapp_lib


# Renames the mechanical rules cannot see, confirmed one at a time against the new table's own
# Description column. Without these the old item looks deleted and its authored paths are discarded,
# which is the one outcome this tool exists to prevent — so a rename is only listed here once the
# new row is confirmed to describe the same thing.
ALIASES = {
    # generalised: "International Geo Sample Number (IGSN) or other persistent identifier"
    "Sample IGSN": "Sample Persistent Identifier",
    # "Description of the measurement order within a session: how samples, blanks … are ordered"
    "Sample Sequence Design": "Analysis Sequence",
    # "Target thickness of the electron-transparent TEM lamella after final FIB polishing"
    "Target Foil Thickness": "Foil Thickness",
    # 2026-08-13 delivery MERGES two Lab-XCT resolution fields into one, confirmed by Stephen. Both
    # carried the same tiers (N/A/Advanced) and the same dataset-parameter shape, so the merge is
    # clean — but two olds mapping to one new is why migrate() de-duplicates: each old path names
    # its own item in a selector literal, and rewriting both produces the identical row twice.
    "Spatial Resolution": "Effective Spatial Resolution (PSF/MTF)",
    "Minimum Resolvable Feature Size": "Effective Spatial Resolution (PSF/MTF)",
    # Solution SF-ICP-MS: "Mass resolution mode assigned to each acquired mass" — same Basic/Read-Only
    # tiers and the same analyte-column placement as the old per-analyte field. Not to be confused
    # with `Mass Resolution Setting`, which is Basic/Editable and states the procedure's mode.
    "Mass Resolution per Analyte": "Mass Resolution Assignment",

    # --- 2026-08 delivery (amds-ldeo/tapp @ baf33dc). Each confirmed against the new table's own
    # Description column; see the intake report for the per-technique counts. ---

    # "All software applied to the data after acquisition in order to produce the reported
    # quantities, including version numbers." Explicitly distinguished there from Acquisition
    # Software. The single most widespread rename in this delivery: 15 of 16 tables.
    "Data Reduction Software": "Data Processing Software(s)",

    # Solution Q-ICP-MS v17 -> v34, the only DROPPED item in the Solution trio. The new table's
    # Description is the old one almost verbatim - old: "Number of complete mass scans (sweeps)
    # accumulated per analytical replicate."; new: "Number of complete mass scans accumulated per
    # analytical replicate. A scan - also called a sweep or mass cycle - ...", which names the old
    # term explicitly. Same quantity, renamed to the term the other Solution tables already use.
    "Mass Cycles per Replicate": "Number of Scans per Replicate",

    # "Specific masses monitored in this procedure, grouped by the analyte element they serve where
    # they serve one. Covers atomic isotopes and, where a reaction cell shifts an analyte onto a
    # different mass, the product mass actually measured." Two olds, one new — the generalisation
    # from isotope to mass is exactly what the reaction-cell clause is for.
    "Monitored Isotopes": "Monitored Masses",
    "Masses Measured": "Monitored Masses",

    # "Supplementary gas added to the sample-carrying stream between the sample introduction system
    # and the plasma, with its identity and the procedure-registered target flow rate." One new
    # field absorbs the old identity/addition field and the two flow-rate spellings.
    "Plasma / Make-up Gas Addition": "Make-up Gas and Flow Rate",
    "Make-up Gas Flow Rate": "Make-up Gas and Flow Rate",
    "Make-up Gas Flow (L min⁻¹)": "Make-up Gas and Flow Rate",

    # "Instrument sensitivity achieved in the session, with the isotope or channel it was measured
    # on and the conditions it applies to." Drops the 'useful yield' framing but measures the same
    # quantity; both old spellings map on.
    "Sensitivity as Useful Yield": "Instrument Sensitivity",
    "'Sensitivity' as Useful Yield (%, element)": "Instrument Sensitivity",

    # "Dead time of each ion-counting detector channel, used in the dead-time correction applied to
    # high count rates." Same field, units moved out of the label.
    "IC Dead Time (ns)": "Ion Counter Dead Time",

    # The delivery splits reproducibility into a within-measurement and a between-session field,
    # each naming its assessment method. "Precision of a single measurement, derived from the
    # scatter of the cycles, sweeps or integrations that make it up" / "Reproducibility of
    # measurements across multiple analytical sessions over weeks to months".
    "In-Run Isotope Ratio Reproducibility and Assessment Method":
        "Internal (Within-Measurement) Analytical Precision and Assessment Method",
    "Between-Session Reproducibility and Assessment Method":
        "Between-Session (Long-Term) Analytical Precision and Assessment Method",

    # "Number of replicate analyses performed on the same sample (or same nominal location for spot
    # analysis) in this session" — the per-sample qualifier moved into the description.
    "Number of Replicates per Sample": "Number of Replicates",

    # PARTIAL: the delivery splits one make-and-model field into two. ALIASES is 1->1, so only the
    # model side carries here — which is the right half, because every authored path for these olds
    # targets `schema:instrument[...].schema:model.schema:name`. `Instrument Manufacturer` arrives
    # as a new flagged row; author it as the sibling `...schema:manufacturer.schema:name`, the form
    # the EPMA/SEM/TEM sidecars already use. `CT System Manufacturer and Model` is deliberately NOT
    # aliased: its path is `inferred`, not authored, and names a placeholder ada: property, so
    # carrying it would preserve a guess rather than curation. Let it drop and author both XCT rows.
    "ICP-MS Manufacturer & Model": "Instrument Model",
    # tapp #22 (2a96259) replaces two standards fields with a standards DOMAIN: `Reference
    # Materials` identifies each material once (keyed `defines: standard`), and the per-target
    # assignment is separate (keyed `target material x target species`). Only ONE of the two olds
    # can carry, and the keys are what decide it.
    #
    # `Primary Calibration Standard Name` -> `Calibration Standard` carries: both are keyed
    # `target material x target species`, and the new Description is a near-rewrite of the old
    # ("converting raw signal intensities to concentrations, or anchoring an isotope ratio as the
    # bracketing standard" appears in both). All 12 sidecar rows are `Source = keyed` on
    # `$MethodDefinition.ada:targetMaterialTemplate.ada:targetMaterialColumns[]`, so the placement
    # is derived rather than curated and the same key keeps it correct.
    "Primary Calibration Standard Name": "Calibration Standard",
    # `Secondary Reference Materials` is deliberately NOT aliased, for the reason
    # `CT System Manufacturer and Model` above is not: carrying it would preserve a placement the
    # new structure contradicts. It was keyed `defines: standard`, and that key now belongs to
    # `Reference Materials`, while its quality-control SEMANTICS went to `Quality-Control
    # Standards`, keyed `target material x target species`. It is a 1->2 split with the key moving,
    # so neither target is the node its authored path names:
    # `$MethodDefinition.ada:targetSpeciesTemplate.ada:targetSpeciesColumns[]`, carried by 3
    # AUTHORED rows (EPMA, SEM, SEM_Composition; the other 9 are module-owned and blank).
    #
    # Those 3 Notes are the evidence to read before placing the new rows, because they record a
    # decision the split re-asks rather than answers: "per-element in electron-beam techniques;
    # ICP-MS keeps the per-run scalar". Per-element is `targetSpecies`, whereas
    # `Quality-Control Standards` is keyed `target material x target species` -- so an alias would
    # have silently answered it the new table's way and discarded the curation.
    "Instrument Make and Model": "Instrument Model",

    # --- 2026-09 delivery (amds-ldeo/tapp @ af3f7bc). Every key below is confirmed absent as an
    # item from all sixteen new tables, so no alias can shadow a field that is still live. ---

    # "Target" carried two incompatible senses; the type-level ones (Target Material, Target
    # Feature(s)) stay, and this instance-level one is renamed. Description is the old one with
    # "which part of the sample" replaced by "which sampling unit(s) within a sample"; tiers and
    # Keyed By unchanged. 13 tables, the widest rename in the delivery. Module_TargetSelection
    # became Module_SamplingUnitSelection v3 in the same commit.
    "Target Selection Criteria": "Sampling Unit Selection Criteria",

    # "Whether mathematical corrections for isobaric, polyatomic or residual interferences are
    # applied in data reduction" - the old field said "isobaric or polyatomic", so the rename
    # widens the label to what the description already covered. Same Basic/Read-Only, same
    # `(none)` keying. 9 ICP-MS tables.
    "Isobaric Interference Corrections Applied": "Spectral Interference Corrections Applied",

    # Electron-beam pair; the two are NOT interchangeable, so both are listed explicitly.
    # Descriptions are carried over verbatim from the old rows, which is what pins the pairing:
    #   background (Basic/Editable) -> X-ray Background Correction Method, re-keyed (none) ->
    #     channel by Rule 7 in the same delivery, so its authored path needs the keyed route
    #   line overlap (Basic/Read-Only, keyed analyte) -> X-ray Line Overlap Corrections Applied
    "Background Correction Method": "X-ray Background Correction Method",
    "Interference Corrections Applied": "X-ray Line Overlap Corrections Applied",

    # "Method and software used to separate distinct phases or features in the reconstructed 3D
    # volume." The 3D qualifier moved into the description. SEM_FIBSEM and SEM.
    "3D Segmentation Method": "Segmentation Method",

    # Lab-XCT only: "Type of X-ray detector used to record projection images", the old description
    # trimmed to its first sentence. Same Basic/Read-Only, same `(none)` keying.
    "Detector Type": "X-ray Detector Type",

    # TEM. "Time spent acquiring signal at each pixel during STEM scanning in milliseconds" is
    # word-for-word the old opening; the new row adds that it also governs STEM-EDS and STEM-EELS,
    # which is why the STEM qualifier left the label.
    "STEM Dwell Time per Pixel": "Dwell Time per Pixel",

    # TEM, renamed explicitly upstream in 2773f17 ("Rule 1: TEM EDS Quantification Method ->
    # Matrix Correction Method"). Same Basic/Read-Only, same `(none)` keying; the new description
    # generalises from EDS intensities to the EDS-or-WDS matrix correction algorithm.
    "EDS Quantification Method": "Matrix Correction Method",

    # TEM, from 5dcb33a ("EELS split"). The old field conflated two quantities; the new row is its
    # detection-limit half, verbatim ("Estimated detection limit or minimum detectable
    # concentration for target edges under this procedure. Record 'N/A' where EELS is not listed
    # in Spectroscopic Detector(s)."). Nothing is lost by aliasing to it: the energy-resolution
    # half already existed as its own field, `EELS Energy Resolution` (ZLP FWHM). Same
    # Advanced/Basic tiers, same `channel` keying.
    "EELS Sensitivity and Detection Limit": "EELS Detection Limit",

    # --- 2026-09-01 delivery (amds-ldeo/tapp @ aafd6d3): Analyte -> Target Species ---
    #
    # Ruolin renamed the TAPP field and the Rule 7 key together, deliberately, so the two
    # could not drift apart. The KEY half needs nothing here: migrate() refreshes Key by from
    # the new source, so `analyte` -> `target species` arrives on its own. The FIELD half does
    # need these, because build_rename_map cannot see a rename this unmechanical -- without
    # them the old items look deleted and their authored paths are discarded, which is the
    # outcome this table exists to prevent. EPMA alone reported three such drops.
    #
    # Each confirmed against the new tables' own Description column, which carries the old
    # wording with the term substituted and nothing else changed.
    "Analyte": "Target Species",
    "Analyte Estimation Method": "Target Species Estimation Method",
    "Per-Analyte Calibration Strategy": "Calibration Strategy per Target Species",
    "Technique per Analyte": "Technique per Target Species",
    "EPMA Technique per Analyte": "EPMA Technique per Target Species",

    # --- 2026-09-25 delivery (amds-ldeo/tapp @ 1999114): the sampling-unit split ---
    #
    # PARTIAL, like the make-and-model pair above: `Sampling Unit` becomes TWO fields, and ALIASES
    # is 1->1. The TYPE half carries here, which is the right half -- it keeps the old field's
    # Controlled list / Text content and its C=Basic tier, and the authored path
    # `$MethodDefinition.ada:samplingUnit` describes a type once the property is renamed
    # `ada:samplingUnitType`. `Sampling Unit Name` is genuinely new (C=N/A, D=Basic, Text (free),
    # `defines: sample > sampling unit`) and arrives as a flagged row to be authored, because it
    # needs a container the schema has never had.
    #
    # Aliasing matters less here than usual and is still worth doing: every TECHNIQUE row for this
    # field is `Source = module` with a blank path, so no authored path is at risk -- Core owns the
    # placement. What the alias buys is that intake reads "1 renamed + 1 new" instead of "1 dropped
    # + 2 new", so a reviewer is not asked to confirm a discard that never happens.
    #
    # Upstream rationale: Project Files/Design Notes/Proposal_Sampling_Unit_Identity_2026-09-15.md,
    # raised as amds-ldeo/tapp#8. `Sampling Unit` was keyed `defines: sampling unit` while holding
    # a TYPE from a controlled list, so the domain's 44 consumers were keyed on something nothing
    # enumerated.
    "Sampling Unit": "Sampling Unit Type",

    # --- 2026-10-01 delivery (amds-ldeo/tapp @ 94fa379): keyed notation enforced on all 16 ---
    #
    # ONE alias, out of six candidates. The other five are deliberately NOT aliased, and the
    # reason is the same each time: carrying a path that is no longer right is worse than losing
    # it, because a wrong authored path survives review while a flagged new row does not. This is
    # the `CT System Manufacturer and Model` rule applied five more times.
    #
    # `Combination Method` generalises `Age Model` from "a single reported age" to any reported
    # variable -- same Basic/Editable tiers, same Text (free) type, same `reported property` key,
    # and the new Description carries the old wording almost verbatim with the scope widened.
    # Geochronology and UPb both renamed it, 3 tables. The technique rows are `Source = module`
    # with blank paths, so nothing authored is at risk here; the real placements are in those two
    # module sidecars and the rename has to be applied there too.
    "Age Model": "Combination Method",

    # NOT aliased, with the evidence:
    #
    # `Technique per Target Species` / `EPMA Technique per Target Species` ->
    #   `X-ray Detection Method per Monitored Element`. Re-keyed `target species` ->
    #   `monitored property`, and all three rows sit on
    #   ada:targetSpeciesTemplate.ada:targetSpeciesColumns[] -- the wrong domain now. Two are
    #   `Source = keyed`, so the routing re-derives them from the new key by itself; EPMA's is
    #   authored and would carry the stale path. Let all three drop and route to
    #   ada:monitoredPropertyColumns[] from the key.
    #
    # `Beam Current` -> `Mapping Beam Current`. Not a rename at all: the delivery SPLIT EPMA's
    #   beam conditions into point and map fields, and 15 tables keep both -- `Beam Current`
    #   re-keyed to `target material`, `Mapping Beam Current` new beside it on
    #   `sample > sampling unit`. Only SEM_FIBSEM lost the general field, and its authored path is
    #   a targetSpecies column while the new field is sampling-unit keyed. A 1->1 alias cannot
    #   express a split, and here it would also cross domains.
    #
    # `Sample Form / Analytical Substrate` (6 tables, 12 authored rows, plus 2 in
    #   Module_LaserAblation) and `Sample Preparation Notes` (Lab-XCT, 2 authored rows). Both are
    #   RETIRED with their values folded into `Sample Preparation Method`, which already exists in
    #   every one of those tables with its own placement. Aliasing would stack a second and third
    #   authored path onto one item.

    # --- 2026-10-29 delivery (amds-ldeo/tapp @ 33eb679). Rule 14, "rules in the TAPP, results
    # in the dataset", NARROWS one item rather than deleting it. ---

    # The item keeps the RULE and sheds the VALUES. Purpose text and Data Type (`Text (free)`)
    # are identical word for word across v96 -> v98; only the Description moves, from "...is
    # defined for this procedure, AND THE DISCORDANCE VALUES OBTAINED" to "...is defined for
    # this procedure: STATE THE FORMULA USED". The definition half survives and keeps its
    # authored placement; the values half is what Rule 14 sends to the dataset. 3 UPb tables.
    "Discordance Definition and Values": "Discordance Definition",

    # NOT aliased, and confirmed by Stephen 2026-10-29 as correct deletions: `Combined Results`
    # and `Other Statistics` (13 tables each), and `Radiogenic Fraction of Measured Signal` (3).
    # All three are RESULTS rather than rules, which is what Rule 14 removes from the plan side,
    # and the intake reports no `new` item in any affected technique besides the Discordance
    # rename above -- so there is nothing for them to be a rename OF. Each was verified present
    # in the OLD delivery and absent from the NEW, which is what separates a real removal from a
    # stale sidecar row. Their authored paths are discarded deliberately. The structural half of
    # the same change shows up in `Key by`: `combined result` disappears as a keying dimension
    # across 34 rows.
    # --- 2026-11-25 delivery (amds-ldeo/tapp @ 8d3f8de), issues #13/#15: "map grids one shape,
    # X first". The only rename in it, in SEM v92->v93 and SEM_Composition v90->v91. ---

    # Confirmed against both new tables' own Description, which is the old one GENERALISED and
    # then given the axis convention: old "Number of pixels in the EDS map in the X and Y
    # directions. Based on the area of interest and selected pixel size." -> new "Number of
    # pixels in the X-ray map (EDS or WDS), given as X x Y: X is the number of pixels along a
    # scan line, Y the number of lines. Based on the area of interest and selected pixel size."
    # The second sentence is word-for-word identical, and Data Type (`Numeric pair (pixels x
    # pixels)`), Example, Analysis-Level Tier (Basic) and Procedure Value (Not carried over) are
    # all unchanged -- so this is one item widened from EDS-only to EDS-or-WDS, not a deletion
    # plus an addition. epmaTAPP already carries `Map Dimensions` and has no `EDS Map
    # Dimensions`, so the alias cannot collide there: migrate() applies an alias only when the
    # old item is present in the sidecar AND the new one in the table.
    "EDS Map Dimensions": "Map Dimensions",
}
# Items that DROP in the 2026-09 deliveries and are deliberately not aliased. Recorded
# because a drop looks like an oversight, and the next migration would otherwise re-open
# each one. The bar this table sets is that the new row describes the SAME THING; these
# three do not clear it, so their rows arrive flagged for a human to place, which costs
# 11 authored paths and is the cheaper mistake.
#
#   Detector Configuration            LA-MC-ICPMS pair. Genuinely removed, not renamed:
#                                     it moved into the new Module_SingleCollector, which
#                                     a multi-collector TAPP does not compose, and no row
#                                     matching /Detector/ remains in either table.
#
#   Multi-Run Sequential Analysis     One-to-many, so no single successor can inherit the
#   Design                            path. Replaced by three fields with different
#                                     shapes: `Acquisition Pass` (definer, Text),
#                                     `Number of Acquisition Passes` (Integer, (none))
#                                     and `Inter-Pass Data Dependency` (keyed by the
#                                     pass). Aliasing to any one would assert a
#                                     correspondence the delivery does not make.
#
#   Number of Digestion Steps         Same subject, different quantity. The old field was
#                                     a COUNT (Integer, scalar); `Digestion Step` is an
#                                     ENUMERATION (Text, `defines: preparation step`).
#                                     Carrying a scalar's authored path onto a definer
#                                     would mis-shape it silently, and no route exists for
#                                     `defines: preparation step` to correct it.
NOT_ALIASED = {
    "Detector Configuration",
    "Multi-Run Sequential Analysis Design",
    "Number of Digestion Steps",
}


# What a merged field is CALLED in the schema, where that should differ from the table's label. The
# Metadata Item must stay whatever the source table says or the row matches nothing, but the
# selector literal is the parameter's own name and need not carry a table's parenthetical. Both
# Lab-XCT resolution fields merge onto one parameter named `Spatial Resolution`; forcing the same
# literal for both is also what lets the two rewritten rows collapse into one.
SELECTOR_NAME = {
    "Effective Spatial Resolution (PSF/MTF)": "Spatial Resolution",
}


# The tier pairs the matrix says are dual-homed: a procedure default plus a per-analysis value.
# Mirrors bootstrap_schemapaths.DUAL_HOMED; kept here so callers that only need the rule do not
# have to import the bootstrapper.
DUAL_HOMED = {("Advanced", "Editable"), ("Advanced", "Advanced"), ("Advanced", "Basic"),
              ("Basic", "Editable")}


def _norm(s):
    """Case- and punctuation-insensitive form, for matching names that have drifted."""
    return re.sub(r"[^a-z0-9]+", " ", str(s).lower()).strip()


def rename(s):
    """The delivery's own two rules."""
    out = re.sub(r"\bProtocol\b", "Procedure", str(s))
    out = re.sub(r"\s*/\s*", " / ", out)
    return " ".join(out.split())


def source_items(path):
    """[(item, procedure tier, analysis tier, data type)] from a TAPP table, in file order."""
    rows = tapp_source.rows(path)
    hdr = [b.norm(v).lower() for v in rows[0]]

    def col(*pfx):
        return next((i for i, h in enumerate(hdr) for p in pfx if h.startswith(p)), None)

    ci = {"P": col("procedure-level", "protocol-level"), "A": col("analysis-level"),
          "dt": col("data type"),
          "pv": col("procedure value")}      # Column K (tapp b6af32d)
    out = []
    for r in rows[1:]:
        it = b.norm(r[0]) if r and r[0] else ""
        if not it or re.match(r"^\d+\.\s", it):      # group header, e.g. "3. Instrument Setup"
            continue
        g = lambda k: (b.norm(r[ci[k]]) if ci[k] is not None and ci[k] < len(r) else "")
        out.append((it, g("P"),
                    _tapp_lib._derive_analysis_tier(g("P"), g("A"), g("pv"), it),
                    g("dt")))
    return out


def source_keyedby(path):
    """{item -> the table's `Keyed By` declaration}, or {} when the table has no such column.

    Separate from source_items() on purpose: five call sites in the module tooling unpack that as a
    4-tuple, and widening it for one caller would break all of them.
    """
    rows = tapp_source.rows(path)
    hdr = [b.norm(v).lower() if v is not None else "" for v in rows[0]]
    ki = next((i for i, h in enumerate(hdr) if h.startswith("keyed")), None)
    if ki is None:
        return {}
    out = {}
    for r in rows[1:]:
        it = b.norm(r[0]) if r and r[0] else ""
        if not it or re.match(r"^\d+\.\s", it) or len(r) <= ki:
            continue
        kb = b.norm(r[ki]) or ""
        out[it] = "" if kb.strip().lower() in ("", "(none)") else kb.strip()
    return out


def build_rename_map(old_items, new_items):
    """{old item -> new item} plus the old items with no counterpart."""
    new_exact = {i: i for i in new_items}
    new_norm = {}
    for i in new_items:
        new_norm.setdefault(_norm(i), i)

    mapping, dropped = {}, []
    for o in old_items:
        if o in ALIASES and ALIASES[o] in new_exact:
            mapping[o] = ALIASES[o]
        elif o in new_exact:
            mapping[o] = o
        elif rename(o) in new_exact:
            mapping[o] = new_exact[rename(o)]
        elif _norm(rename(o)) in new_norm:
            mapping[o] = new_norm[_norm(rename(o))]
        elif _norm(o) in new_norm:
            mapping[o] = new_norm[_norm(o)]
        else:
            dropped.append(o)
    return mapping, dropped


def rewrite_selectors(path, by_norm):
    """Rewrite quoted selector literals that name a renamed item.

    Only literals matching an old item are touched — vocabulary tokens like
    schema:linkRelationship='coupledProtocol' are values in a controlled list, not item names, and
    renaming those would change the vocabulary rather than follow it.
    """
    if not path:
        return path, 0
    n = [0]

    def sub(m):
        lit = m.group(1)
        tgt = by_norm.get(_norm(lit))
        if tgt and tgt != lit:
            n[0] += 1
            return f"'{tgt}'"
        return m.group(0)

    return re.sub(r"'([^']*)'", sub, path), n[0]


def migrate(tapp, new_source, write=False, seed=None):
    b.configure(tapp)
    old_csv = schemapath_io.csv_path(b.XLSX)
    if seed:
        # Seed from ANOTHER technique's sidecar. A table new to the pipeline has no prior sidecar of
        # its own, but it is rarely new content: SEM v17 shares 70% of its fields with EPMA, Solution
        # MC 76% with Solution Q. Starting from the nearest curated neighbour carries those
        # placements instead of re-deriving them, and the report still shows every rename and every
        # row left flagged, so nothing arrives unexamined.
        b.configure(seed)
        old_csv = schemapath_io.csv_path(b.XLSX)
        b.configure(tapp)
        print(f"  seeded from {seed} ({os.path.basename(old_csv)})")
    new_csv = schemapath_io.csv_path(new_source)
    if not os.path.exists(old_csv):
        print(f"{tapp}: no existing sidecar at {os.path.relpath(old_csv)}")
        return 1

    rows = schemapath_io.read(old_csv)
    new_rows_src = source_items(new_source)
    new_kb = source_keyedby(new_source)
    drift = {"fill": [], "loss": [], "conflict": []}
    new_meta = {i: (p, a, dt) for i, p, a, dt in new_rows_src}
    new_order = [i for i, _, _, _ in new_rows_src]

    old_items = []
    for r in rows:
        it = (r.get("Metadata Item") or "").strip()
        if it and it not in old_items:
            old_items.append(it)
    mapping, dropped = build_rename_map(old_items, new_order)

    # selector rewriting keys on the OLD name, normalized, so drifted punctuation still matches
    by_norm = {_norm(o): SELECTOR_NAME.get(mapping[o], mapping[o])
               for o in mapping if mapping[o] != o}

    renamed = {o: v for o, v in mapping.items() if v != o}
    sel_hits = 0
    out = []
    for r in rows:
        it = (r.get("Metadata Item") or "").strip()
        if it in dropped:
            continue
        new_it = mapping.get(it, it)
        row = dict(r)
        row["Metadata Item"] = new_it
        p, k = rewrite_selectors((r.get("Schema Path") or "").strip(), by_norm)
        row["Schema Path"] = p
        sel_hits += k
        if new_it in new_meta:
            # Refresh every column that MIRRORS the source table, and record what changed. These
            # used to be overwritten in silence, which hides the drift this tool exists to surface:
            # a re-tier changes requiredness in the generated schema, and a Keyed By change re-routes
            # a template family to a different canonical path. Both are as consequential as a rename.
            tp, ta, tdt = new_meta[new_it]
            for col, was, now in (("Protocol Tier", row.get("Protocol Tier"), tp),
                                  ("Analysis Tier", row.get("Analysis Tier"), ta),
                                  ("Data Type", row.get("Data Type"), tdt),
                                  ("Key by", row.get("Key by"), new_kb.get(new_it, ""))):
                was = (was or "").strip()
                now = (now or "").strip()
                if _norm(was) == _norm(now):
                    continue
                # A fill is the table supplying something the sidecar never carried — routine, and
                # the whole point of re-reading the table. The other two directions are a CONFLICT:
                # curation and table disagree, and only a human knows which is right.
                drift["fill" if not was else "loss" if not now else "conflict"].append(
                    (col, new_it, was, now))
                row[col] = now
        out.append(row)

    # Two items merging onto one produce the same row twice, once their selectors are rewritten to
    # the same literal. Collapse on (item, path); the first row keeps its Notes, which record why
    # the placement is what it is.
    seen, deduped = set(), []
    for r in out:
        key = (r["Metadata Item"], (r.get("Schema Path") or "").strip())
        if key[1] and key in seen:
            continue
        seen.add(key)
        deduped.append(r)
    merged = len(out) - len(deduped)
    out = deduped

    carried = {r["Metadata Item"] for r in out}
    added = [i for i in new_order if i not in carried]
    for i in added:
        tp, ta, tdt = new_meta[i]
        out.append({"Metadata Item": i, "Protocol Tier": tp, "Analysis Tier": ta, "Data Type": tdt,
                    "Schema Path": "", "Source": "flagged", "Scope": "",
                    "Notes": "new in this revision (needs mapping)",
                    "Key by": new_kb.get(i, "")})

    print(f"=== {tapp}: {os.path.basename(b.XLSX)} -> {os.path.basename(new_source)} ===")
    print(f"  rows        {len(rows)} -> {len(out)}")
    print(f"  items       {len(old_items)} carried, {len(renamed)} renamed, "
          f"{len(dropped)} dropped, {len(added)} new (flagged)")
    print(f"  selectors   {sel_hits} literal(s) rewritten")
    if any(drift.values()):
        from collections import Counter
        fills = Counter(c for c, _, _, _ in drift["fill"])
        print(f"  columns     {len(drift['fill'])} filled from the table "
              f"({', '.join(f'{n} {c}' for c, n in sorted(fills.items())) or 'none'}), "
              f"{len(drift['conflict'])} conflict(s), {len(drift['loss'])} loss(es)")
    if merged:
        print(f"  merged      {merged} duplicate row(s) collapsed by an alias merge")
    for o in sorted(renamed):
        print(f"      rename  {o!r} -> {renamed[o]!r}")
    # Conflicts and losses are itemised; plain fills are only counted. A fill is the table telling
    # us something we never recorded, and at 348 of them across the delivery an itemised list would
    # bury the handful of rows where curation and table actually disagree.
    for col, item, was, now in drift["conflict"] + drift["loss"]:
        print(f"      {col:<14s} {item!r}: {was!r} -> {now!r}"
              f"{'  (table clears it — confirm)' if not now else ''}")
    for d in dropped:
        # In seed mode these are simply fields the neighbour has and this technique does not, which
        # is expected and not a loss. Saying "confirm this item really is gone" there would send a
        # reviewer chasing thirteen phantom deletions, so the two cases are worded apart.
        if seed:
            print(f"      seed-only {d!r}  (not in this table; nothing carried)")
        else:
            print(f"      DROPPED {d!r}  (paths discarded — confirm this item really is gone)")
    for a in added:
        print(f"      new     {a!r}")

    if write:
        schemapath_io.write(new_csv, out)
        print(f"  wrote {os.path.relpath(new_csv)}")
    else:
        print("  (dry run — pass --write to create the sidecar)")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tapp")
    ap.add_argument("--source", required=True, help="the new TAPP table (.csv or .xlsx)")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--seed", help="take the starting sidecar from this TAPP instead")
    a = ap.parse_args()
    if a.tapp not in b.TAPP_CONFIGS:
        raise SystemExit(f"unknown tapp {a.tapp!r}; one of {', '.join(sorted(b.TAPP_CONFIGS))}")
    if not os.path.exists(a.source):
        raise SystemExit(f"no such source table: {a.source}")
    return migrate(a.tapp, a.source, a.write, a.seed)


if __name__ == "__main__":
    sys.exit(main())
