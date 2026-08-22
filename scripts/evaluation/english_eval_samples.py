"""Evaluation labels grounded in the direct-English literature and Thesis KBs."""


def build_synthesis_samples(EvalSample):
    return [
        EvalSample(
            question="How can functionalization improve silica dispersion in SSBR compounds?",
            ground_truth=(
                "The direct-English literature supports several interface strategies. "
                "MPTES-derived alkoxysilane groups form strong covalent interactions with silica; "
                "the highest MPTES level in SSBR-005 gives the best dispersion and lowest reported "
                "silica-flocculation dDeltaG' in that series, but compromises mechanical strength. "
                "Amino-functionalized SSBR-018 and SSBR-021 reduce silica aggregates from about "
                "200 nm to 90-125 nm. Epoxy-functionalized SSBR-062 also gives good dispersion "
                "through epoxy-silanol reaction without volatile byproducts."
            ),
            ground_truth_context=[
                "SSBR-005: MPTES alkoxysilane functionalization gives best dispersion in its series, bound rubber 80.20%, and dDeltaG' 51.14 kPa, with a mechanical-strength trade-off.",
                "SSBR-018: chain-end amino functionalization reduces silica aggregates from about 200 nm to 90-125 nm and gives the smallest Payne effect among the compared compounds.",
                "SSBR-021: in-chain amino functionalization reduces silica aggregates from about 200 nm to 90-125 nm.",
                "SSBR-062: 20% epoxy-functionalized SSBR gives good silica dispersion and avoids volatile byproducts.",
            ],
            expected_samples=["SSBR-005", "SSBR-018", "SSBR-021", "SSBR-062"],
            category="dispersion",
            difficulty="medium",
        ),
        EvalSample(
            question="What trade-off is observed as MPTES functionalization increases in the SSBR-003 to SSBR-005 series?",
            ground_truth=(
                "Increasing MPTES grafting from SSBR-003 through SSBR-005 improves silica "
                "dispersion and lowers silica flocculation: dDeltaG' falls from 398.85 kPa "
                "to 285.96 kPa and then 51.14 kPa, while bound rubber rises from 46.23% "
                "to 57.61% and 80.20%. At the highest level, excessively strong rubber-rubber "
                "networks compromise mechanical strength."
            ),
            ground_truth_context=[
                "SSBR-003: 1.7% MPTES grafting, bound rubber 46.23%, dDeltaG' 398.85 kPa.",
                "SSBR-004: 5.8% MPTES grafting, bound rubber 57.61%, dDeltaG' 285.96 kPa.",
                "SSBR-005: 9.5% MPTES grafting, bound rubber 80.20%, dDeltaG' 51.14 kPa, but compromised mechanical strength.",
            ],
            expected_samples=["SSBR-003", "SSBR-004", "SSBR-005"],
            category="functionalization degree",
            difficulty="medium",
        ),
        EvalSample(
            question="Compare carboxyl and high-level alkoxysilane functionalization for silica-filled SSBR.",
            ground_truth=(
                "Carboxyl-functionalized SSBR-002 provides the better overall balance of "
                "mechanical performance, rolling resistance, and wet-skid resistance through "
                "dual hydrogen and covalent interactions. High-level MPTES-functionalized "
                "SSBR-005 provides the best dispersion and dynamic performance in the series, "
                "but its excessively strong rubber-rubber network compromises mechanical strength."
            ),
            ground_truth_context=[
                "SSBR-002: MUA carboxyl groups provide dual hydrogen/covalent interactions and the best overall balance in the study.",
                "SSBR-005: high-level MPTES gives best dispersion and dynamic performance but inferior strength to SSBR-002.",
            ],
            expected_samples=["SSBR-002", "SSBR-005"],
            category="comparison",
            difficulty="medium",
        ),
        EvalSample(
            question="How can SSBR formulations balance wet grip and low rolling resistance using the direct-English evidence?",
            ground_truth=(
                "The most direct retrieved example is SSBR-046, a SiO2/CB 20/50 dual-filler "
                "system reporting the highest tan delta at 0 C (0.23) and lowest tan delta at "
                "60 C (0.11) in its formulation set, together with good dispersion and wear "
                "resistance. SSBR-062 provides a silica-focused alternative with tan delta "
                "values of 0.467 at 0 C and 0.103 at 60 C."
            ),
            ground_truth_context=[
                "SSBR-046: SiO2/CB 20/50 dual filler gives tan delta at 0 C of 0.23 and tan delta at 60 C of 0.11, balancing wet skid, rolling resistance, wear, and antistatic performance.",
                "SSBR-062: tan delta at 0 C is 0.467 versus 0.433 for TESPD; tan delta at 60 C is 0.103 versus 0.105 for TESPD.",
            ],
            expected_samples=["SSBR-046", "SSBR-062"],
            category="tire performance",
            difficulty="hard",
        ),
        EvalSample(
            question="Compare chain-end and in-chain amino functionalization for silica-filled SSBR.",
            ground_truth=(
                "Both strategies improve silica dispersion and lower rolling-resistance potential. "
                "Chain-end SSBR-018 has 0.09 wt% DPE content with 83% end-capping efficiency and "
                "the smallest Payne effect among the compared compounds. In-chain SSBR-021 contains "
                "4.8 wt% DPE, reduces aggregate size to 90-125 nm, and has Tg of -20.8 C. Exact "
                "mechanical and DMA numbers are not reported in the direct-English summaries."
            ),
            ground_truth_context=[
                "SSBR-018: chain-end DPE-(NMe2)2, 0.09 wt% DPE, 83% end-capping, improved dispersion and smallest Payne effect.",
                "SSBR-021: in-chain DPE-NMe2, 4.8 wt% DPE, aggregate size 90-125 nm, Tg -20.8 C.",
            ],
            expected_samples=["SSBR-018", "SSBR-021"],
            category="molecular architecture",
            difficulty="hard",
        ),
        EvalSample(
            question="How do the English thesis records extend the evidence on functionalized S-SBR in silica-filled tire compounds?",
            ground_truth=(
                "The Thesis KB adds long-form dissertation evidence. Chigusa Yamada's thesis "
                "studies differently functionalized S-SBRs with alkoxy silyl and amine groups, "
                "including linear, branched, and star-shaped architectures, to clarify filler-polymer "
                "interactions with silica and silanes. Somayeh Maghami's thesis connects "
                "functionalized SBRs in silica-filled tire treads to viscoelastic behavior, rolling "
                "resistance, wet skid resistance, zinc oxide effects, and resin effects."
            ),
            ground_truth_context=[
                "THESIS-4E18519220FC: functionalized S-SBR with alkoxy silyl and amine groups, multiple architectures, silica, TESPT/TESPD/Si363, Payne effect, bound rubber, tan delta.",
                "THESIS-FDB583170EF8: silica-filled tire tread compounds, functionalized SBRs, viscoelastic properties, rolling resistance, wet skid resistance, ZnO addition, oligomeric resins.",
            ],
            expected_samples=["THESIS-4E18519220FC", "THESIS-FDB583170EF8"],
            category="thesis evidence extension",
            difficulty="hard",
        ),
        EvalSample(
            question="What processing guidance do the thesis records give for silica-silane-rubber mixing?",
            ground_truth=(
                "The thesis evidence emphasizes reactive processing control. Reuvekamp reports "
                "that silica/TESPT/S-SBR/BR mixing needs a dump-temperature window around "
                "130-160 C, at least 10 minutes at 150 C for complete coupling, and delayed zinc "
                "oxide addition to reduce scorch and interference with silanization. Mihara adds "
                "that silica-rubber interaction is time- and temperature-dependent, bound rubber "
                "increases with higher dump temperature, and amine accelerators with pKa above "
                "about 6.5 can catalyze silanization."
            ),
            ground_truth_context=[
                "THESIS-201642CB237B: silica/TESPT/S-SBR/BR tyre tread compound, 130-160 C dump-temperature window, at least 10 minutes at 150 C, zinc oxide added later.",
                "THESIS-D3542CB6ACCD: time- and temperature-dependent silica-rubber interaction, bound rubber, silica flocculation, amine effects, DPG alternatives.",
            ],
            expected_samples=["THESIS-201642CB237B", "THESIS-D3542CB6ACCD"],
            category="thesis processing",
            difficulty="hard",
        ),
        EvalSample(
            question="Is SSBR-100 valid evidence for an SSBR formulation recommendation?",
            ground_truth=(
                "No. SSBR-100 is rejected as ordinary SSBR evidence because the source paper "
                "studies ENR/NR/silica composites and contains no experimental SSBR formulation. "
                "SSBR appears only as the conventional material being replaced."
            ),
            ground_truth_context=[
                "SSBR-100: the paper studies ENR33 and ENR50 blended with NR/silica, not SSBR.",
                "SSBR-100: DOI-to-formulation mapping is ambiguous and the manifest status is rejected.",
            ],
            expected_samples=["SSBR-100"],
            category="evidence validity",
            difficulty="easy",
        ),
    ]


def build_single_samples(EvalSample):
    return [
        EvalSample(
            question="What reagent and functional group are reported for SSBR-001?",
            ground_truth="SSBR-001 uses 3-mercaptopropanol (MPL) to introduce hydroxyl (-OH) groups by thiol-ene click addition.",
            ground_truth_context=["SSBR-001: reagent 3-mercaptopropanol (MPL); functional group hydroxyl (-OH); thiol-ene click addition."],
            expected_samples=["SSBR-001"],
            category="functionalization",
            difficulty="easy",
        ),
        EvalSample(
            question="What performance balance is reported for carboxyl-functionalized SSBR-002?",
            ground_truth=(
                "SSBR-002 uses MUA-derived carboxyl groups and is reported to provide the best "
                "overall balance of high strength, low rolling resistance, and high wet-skid "
                "resistance in its comparison set. Its bound rubber content is 67.82%."
            ),
            ground_truth_context=["SSBR-002: MUA carboxyl functionalization, bound rubber 67.82%, optimal overall performance balance."],
            expected_samples=["SSBR-002"],
            category="mechanical performance",
            difficulty="easy",
        ),
        EvalSample(
            question="What dDeltaG' values are reported for SSBR-003, SSBR-004, and SSBR-005?",
            ground_truth="The reported silica-flocculation dDeltaG' values are 398.85 kPa, 285.96 kPa, and 51.14 kPa, respectively.",
            ground_truth_context=[
                "SSBR-003: dDeltaG' 398.85 kPa.",
                "SSBR-004: dDeltaG' 285.96 kPa.",
                "SSBR-005: dDeltaG' 51.14 kPa.",
            ],
            expected_samples=["SSBR-003", "SSBR-004", "SSBR-005"],
            category="Payne effect",
            difficulty="easy",
        ),
        EvalSample(
            question="What does the direct-English knowledge base report about SSBR-021?",
            ground_truth=(
                "SSBR-021 is in-chain amino-functionalized SSBR made with DPE-NMe2 at 4.8 wt% "
                "DPE content. It reduces silica aggregate size from about 200 nm to 90-125 nm "
                "and reports Tg of -20.8 C."
            ),
            ground_truth_context=["SSBR-021: in-chain DPE-NMe2, 4.8 wt%, silica aggregate size 90-125 nm, Tg -20.8 C."],
            expected_samples=["SSBR-021"],
            category="sample fact",
            difficulty="easy",
        ),
        EvalSample(
            question="What tire-performance values are reported for epoxy-functionalized SSBR-062?",
            ground_truth=(
                "SSBR-062 reports tan delta at 0 C of 0.467 and tan delta at 60 C of 0.103. "
                "The values indicate improved wet-skid resistance and rolling resistance "
                "comparable to the TESPD reference."
            ),
            ground_truth_context=["SSBR-062: tan delta at 0 C 0.467; tan delta at 60 C 0.103; TESPD reference 0.433 and 0.105."],
            expected_samples=["SSBR-062"],
            category="dynamic performance",
            difficulty="easy",
        ),
        EvalSample(
            question="What bio-based modification and filler are studied in SSBR-026?",
            ground_truth=(
                "SSBR-026 uses beta-myrcene as a bio-based comonomer and studies carbon-black-filled "
                "rubber. The modification improves carbon black dispersion and wet-skid resistance "
                "without impairing low rolling resistance."
            ),
            ground_truth_context=["SSBR-026: beta-myrcene anionic copolymerization; improved carbon black dispersion and wet-skid resistance."],
            expected_samples=["SSBR-026"],
            category="sustainability",
            difficulty="easy",
        ),
        EvalSample(
            question="What modifier is used for nanosilica in SSBR-043?",
            ground_truth=(
                "SSBR-043 uses [3-(2-aminoethyl) aminopropyl] trimethoxy silane (AMMO) "
                "at 7% of nanosilica mass as a coating modifier."
            ),
            ground_truth_context=["SSBR-043: AMMO silane modifier, 7% of nanosilica mass, applied as a nanosilica coating."],
            expected_samples=["SSBR-043"],
            category="filler modification",
            difficulty="easy",
        ),
        EvalSample(
            question="Why is SSBR-100 marked as rejected?",
            ground_truth=(
                "It is rejected because the associated paper contains no experimental SSBR "
                "formulation; it studies ENR/NR/silica composites and mentions SSBR only as a "
                "conventional material to replace."
            ),
            ground_truth_context=["SSBR-100: no SSBR formulation; ENR/NR/silica study; DOI-to-formulation ambiguity."],
            expected_samples=["SSBR-100"],
            category="evidence validity",
            difficulty="easy",
        ),
        EvalSample(
            question="What does the Chigusa Yamada thesis report about functionalized S-SBR with silica?",
            ground_truth=(
                "THESIS-4E18519220FC reports a 2023 PhD study on differently functionalized "
                "S-SBRs in silica-filled compounds. It compares alkoxy silyl and amine groups, "
                "linear, branched, and star-shaped architectures, and silane systems such as "
                "TESPT, TESPD, and Si363. The evidence focuses on filler-polymer interaction, "
                "Payne effect, bound rubber, tan delta, and tensile behavior."
            ),
            ground_truth_context=[
                "THESIS-4E18519220FC: Chigusa Yamada, Influence of functionalized S-SBR on silica-filled rubber compound properties, University of Twente, 2023.",
                "THESIS-4E18519220FC: alkoxy silyl and amine functional groups; linear, branched, and star-shaped SBRs; TESPT, TESPD, and Si363.",
            ],
            expected_samples=["THESIS-4E18519220FC"],
            category="thesis functionalized ssbr",
            difficulty="easy",
        ),
        EvalSample(
            question="What sustainable filler is studied in the Priyanka Sekar thesis for SSBR/BR tire compounds?",
            ground_truth=(
                "THESIS-AB1AB6BCDE52 studies hydrothermally treated Kraft lignin as a sustainable "
                "reinforcing filler for SSBR/BR tire compounds. It evaluates unmodified HTT lignin "
                "and surface-modified variants using silane modifiers such as TESPT, MPMEPS, "
                "OTPTES, and non-silane thiol or epoxy modifiers such as MEE, LPST, and AGE."
            ),
            ground_truth_context=[
                "THESIS-AB1AB6BCDE52: hydrothermally treated Kraft lignin in SSBR/BR tire compounds.",
                "THESIS-AB1AB6BCDE52: TESPT, MPMEPS, OTPTES, MEE, LPST, and AGE surface modification routes.",
            ],
            expected_samples=["THESIS-AB1AB6BCDE52"],
            category="thesis sustainable filler",
            difficulty="easy",
        ),
        EvalSample(
            question="What does the Somayeh Maghami thesis cover about silica-filled tire tread compounds?",
            ground_truth=(
                "THESIS-FDB583170EF8 covers viscoelastic properties of silica-filled tire tread "
                "compounds and their relationship to rolling resistance and wet skid resistance. "
                "It includes silica-filler network effects, stress-based viscoelastic master curves, "
                "functionalized SBR interactions with silica and zinc oxide, hardness adjustment, "
                "and oligomeric resin effects."
            ),
            ground_truth_context=[
                "THESIS-FDB583170EF8: silica-filled tire tread compounds, viscoelastic properties, rolling resistance, wet skid resistance.",
                "THESIS-FDB583170EF8: functionalized SBRs with silica and ZnO, hardness adjustment, oligomeric resins.",
            ],
            expected_samples=["THESIS-FDB583170EF8"],
            category="thesis tire performance",
            difficulty="easy",
        ),
        EvalSample(
            question="What reactive mixing conditions are reported in the Reuvekamp thesis for silica/TESPT/S-SBR/BR compounds?",
            ground_truth=(
                "THESIS-201642CB237B reports a three-stage silica/TESPT/S-SBR/BR mixing route. "
                "For the TESPT-silica reaction, it identifies about 130 C as the minimum dump "
                "temperature for sufficient coupling, warns against exceeding 160 C because of "
                "pre-crosslinking risk, reports that at least 10 minutes at 150 C is needed for "
                "complete coupling, and recommends adding zinc oxide after internal mixing."
            ),
            ground_truth_context=[
                "THESIS-201642CB237B: minimum dump temperature 130 C, maximum 160 C, at least 10 minutes at 150 C.",
                "THESIS-201642CB237B: zinc oxide omitted during internal mixing and added later on a two-roll mill lowers scorch tendency.",
            ],
            expected_samples=["THESIS-201642CB237B"],
            category="thesis reactive mixing",
            difficulty="medium",
        ),
    ]
