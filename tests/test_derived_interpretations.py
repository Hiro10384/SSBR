from __future__ import annotations

import hashlib
import json
from pathlib import Path

from scripts.derived_contract import (
    INTERPRETATION_TYPES,
    parse_derived_document,
    validate_derived_bundle,
)
from scripts.derived_interpretations import (
    PageText,
    _deterministic_mechanical_table_results,
    _normalize_pdf_block_text,
    _numeric_keys_from_text,
    _unit_is_supported,
    _validate_model_payload,
    classify_availability,
    extract_domain_candidates,
    generate_package_bundle,
    parse_full_text_pages,
)


def _package(tmp_path: Path, full_text: str) -> Path:
    package = tmp_path / "journal" / "Journal-900"
    package.mkdir(parents=True)
    source = b"%PDF synthetic"
    (package / "source.pdf").write_bytes(source)
    full_text_path = package / "full_text.md"
    full_text_path.write_text(full_text, encoding="utf-8")
    record = {
        "schema_version": 1,
        "internal_id": "internal-900",
        "visible_id": "Journal-900",
        "library": "journal",
        "document_type": "journal_article",
        "language": "en",
        "title": "Synthetic SSBR Study",
        "title_zh": "合成 SSBR 研究",
        "author": "A. Author",
        "year": 2026,
        "doi": "10.1000/example",
        "source_sha256": hashlib.sha256(source).hexdigest(),
        "extraction": {
            "full_text_sha256": hashlib.sha256(
                full_text_path.read_bytes()
            ).hexdigest()
        },
        "quality_status": "accepted",
        "assets": [],
    }
    (package / "record.json").write_text(
        json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (package / "summary_zh.md").write_text("# 合成 SSBR 研究\n", encoding="utf-8")
    (package / "summary_en.md").write_text("# Synthetic SSBR Study\n", encoding="utf-8")
    (package / "summary.md").write_text("# 合成 SSBR 研究\n", encoding="utf-8")
    return package


RICH_FULL_TEXT = """<!-- PDF_PAGE:1 -->

## PDF p.1

Tensile tests were conducted according to ASTM D412. The functionalized
compound reached a tensile strength of 18.2 MPa and an elongation at break of
520%, compared with 14.1 MPa and 610% for the control.

<!-- PDF_PAGE:2 -->

## PDF p.2

Differential scanning calorimetry (DSC) was performed under nitrogen at
10 °C/min. The glass-transition temperature (Tg) increased from -42 °C for the
control to -38 °C for the functionalized SSBR.

<!-- PDF_PAGE:3 -->

## PDF p.3

The 1H NMR spectrum showed a new signal at 3.56 ppm assigned to methoxy
protons. Its disappearance after silica addition supported condensation with
surface silanol groups.

<!-- PDF_PAGE:4 -->

## PDF p.4

TEM micrographs showed uniformly distributed silica particles below 50 nm in
the functionalized compound, whereas the control contained large agglomerates.
"""


def test_page_parser_and_domain_candidate_extraction_are_package_local(
    tmp_path: Path,
) -> None:
    pages = parse_full_text_pages(RICH_FULL_TEXT)
    assert [page.page_number for page in pages] == [1, 2, 3, 4]

    by_domain = {
        domain: extract_domain_candidates(pages, domain)
        for domain in INTERPRETATION_TYPES
    }
    assert {domain: rows[0].page_number for domain, rows in by_domain.items()} == {
        "mechanical": 1,
        "dsc": 2,
        "nmr": 3,
        "tem": 4,
    }
    all_text = "\n".join(
        row.text for values in by_domain.values() for row in values
    )
    assert "outside package" not in all_text


def test_section_context_excludes_dma_cross_references_from_dsc_and_nmr() -> None:
    dma_text = (
        "The Tg increments were 4.1, 5.9, and 5.5 C, and there is a similar "
        "feature between this result and DSC data, as supported by NMR "
        "experiments."
    )
    pages = [
        PageText(
            page_number=9,
            content=dma_text,
            blocks=(dma_text,),
            block_sections=(
                "3. Results and discussion > 3.4. Dynamic mechanical "
                "properties > 3.4.1. Temperature sweep",
            ),
        )
    ]

    assert extract_domain_candidates(pages, "dsc") == []
    assert extract_domain_candidates(pages, "nmr") == []


def test_tem_acronym_does_not_match_lowercase_temperature_fragment() -> None:
    text = (
        "The sample tem- perature was increased from 20 to 80 C during the "
        "calorimetric measurement."
    )
    pages = [PageText(page_number=2, content=text, blocks=(text,))]

    assert extract_domain_candidates(pages, "tem") == []


def test_pdf_control_glyphs_preserve_scientific_signs_and_units() -> None:
    normalized, _raw = _normalize_pdf_block_text(
        "from \x0380 to 40 \x04C at 10 \x04C/min; 25 \x06 2 \x04C; "
        "5 \x05 104; cm\x031; 3e6 mg; 71e76%; 3.40e 3.60 ppm"
    )

    assert normalized == (
        "from -80 to 40 °C at 10 °C/min; 25 ± 2 °C; 5 × 10⁴; cm-1; "
        "3-6 mg; 71-76%; 3.40-3.60 ppm"
    )


def test_pdf_control_glyph_variant_restores_minus_and_degree_by_context() -> None:
    normalized, _raw = _normalize_pdf_block_text(
        "from \x02100 \x03C to 100 \x03C at 3 \x03C/min"
    )

    assert normalized == "from -100 °C to 100 °C at 3 °C/min"


def test_publisher_font_temperature_glyphs_are_restored_before_hashing() -> None:
    normalized, _raw = _normalize_pdf_block_text(
        "temperature range of 2808C to \u00fe808C at 38C/min; "
        "ambient conditions 25 6 28C; tan delta at 08C"
    )

    assert normalized == (
        "temperature range of -80 °C to +80 °C at 3 °C/min; "
        "ambient conditions 25 ± 2 °C; tan delta at 0 °C"
    )


def test_direct_domain_sections_remain_eligible() -> None:
    dsc = (
        "Differential scanning calorimetry (DSC) showed that Tg increased "
        "from -42 C to -38 C."
    )
    nmr = "The 1H NMR spectrum showed a new signal at 3.56 ppm."
    tem = "TEM micrographs showed smaller silica aggregates below 50 nm."
    pages = [
        PageText(
            page_number=4,
            content=dsc,
            blocks=(dsc,),
            block_sections=(
                "2. Characterization > 2.4.7. Differential scanning "
                "calorimetry (DSC)",
            ),
        ),
        PageText(
            page_number=6,
            content=nmr,
            blocks=(nmr,),
            block_sections=(
                "3. Results > 3.1.2. 1H NMR characterization",
            ),
        ),
        PageText(
            page_number=10,
            content=tem,
            blocks=(tem,),
            block_sections=("3. Results > 3.6. Microstructure",),
        ),
    ]

    assert extract_domain_candidates(pages, "dsc")[0].page_number == 4
    assert extract_domain_candidates(pages, "nmr")[0].page_number == 6
    assert extract_domain_candidates(pages, "tem")[0].page_number == 10


def test_availability_requires_explicit_dsc_evidence() -> None:
    rheology = (
        "A strain sweep from 0.01 to 100% was conducted at 150 °C, far above "
        "the glass-transition temperature, and the modulus decreased."
    )
    rheology_candidates = extract_domain_candidates(
        [PageText(page_number=2, content=rheology, blocks=(rheology,))],
        "dsc",
    )
    assert rheology_candidates
    assert classify_availability(rheology_candidates) == "insufficient_evidence"

    calorimetry = (
        "Differential scanning calorimetry (DSC) showed a Tg of -38 °C."
    )
    calorimetry_candidates = extract_domain_candidates(
        [PageText(page_number=3, content=calorimetry, blocks=(calorimetry,))],
        "dsc",
    )
    assert classify_availability(calorimetry_candidates) == "available"


def test_availability_rejects_literature_only_nmr_mentions() -> None:
    historical = (
        "Recent studies28,29 using NMR techniques have confirmed three rubber "
        "regions, with fast relaxation near 20 and a mobile fraction above 100."
    )
    historical_candidates = extract_domain_candidates(
        [PageText(page_number=4, content=historical, blocks=(historical,))],
        "nmr",
    )
    assert historical_candidates
    assert (
        classify_availability(historical_candidates)
        == "insufficient_evidence"
    )

    current_measurement = (
        "The 1H NMR spectrum of the current sample showed a new signal at "
        "3.56 ppm."
    )
    current_candidates = extract_domain_candidates(
        [
            PageText(
                page_number=5,
                content=current_measurement,
                blocks=(current_measurement,),
            )
        ],
        "nmr",
    )
    assert classify_availability(current_candidates) == "available"


def test_stress_relaxation_is_a_mechanical_candidate() -> None:
    text = (
        "The nonlinear shear stress relaxation experiment was conducted at "
        "150 °C and the relaxation modulus decreased with strain."
    )

    candidates = extract_domain_candidates(
        [PageText(page_number=2, content=text, blocks=(text,))],
        "mechanical",
    )

    assert candidates
    assert classify_availability(candidates) == "available"


def test_numeric_result_table_is_prioritized_over_generic_narrative() -> None:
    narrative = (
        "Mechanical properties showed tensile strength, tear strength, and "
        "Shore A hardness trends for the vulcanizates."
    )
    table = (
        "Tensile strength (MPa) 14.3 17.6 16.0 Elongation at break (%) "
        "593 440 459 Permanent set (%) 18 10 10 Tear strength (kN/m) "
        "31.9 38.0 37.4"
    )
    pages = [
        PageText(
            page_number=10,
            content=narrative + "\n" + table,
            blocks=(narrative, table),
            block_sections=(
                "3. Results > 3.5. Mechanical properties",
                "3. Results > 3.5. Mechanical properties",
            ),
        )
    ]

    candidates = extract_domain_candidates(pages, "mechanical", limit=1)
    assert len(candidates) == 1
    assert "14.3 17.6 16.0" in candidates[0].text


def test_table_candidate_keeps_adjacent_sample_headers() -> None:
    blocks = (
        "Table 8 Mechanical properties of vulcanizates.",
        "Mechanical parameter Sample no.",
        "1# vulcanizate 2# vulcanizate 3# vulcanizate",
        "Tensile strength (MPa) 14.3 17.6 16.0 Elongation at break (%) "
        "593 440 459 Tear strength (kN/m) 31.9 38.0 37.4",
    )
    section = "3. Results > 3.5. Mechanical properties"
    pages = [
        PageText(
            page_number=10,
            content="\n".join(blocks),
            blocks=blocks,
            block_sections=tuple(section for _ in blocks),
        )
    ]

    candidates = extract_domain_candidates(pages, "mechanical", limit=4)
    table_candidates = [
        candidate
        for candidate in candidates
        if "14.3 17.6 16.0" in candidate.text
    ]
    assert table_candidates
    assert "1# vulcanizate 2# vulcanizate 3# vulcanizate" in (
        table_candidates[0].text
    )


def test_cross_page_full_width_nmr_table_keeps_short_headers_and_units() -> None:
    blocks = (
        "Table 6 Relaxation parameters of rubbers.",
        "Sample no Parameter",
        "Chemical XLD x 10-5",
        "Physical XLD x 10-5",
        "1# compound 7.64 - 12.43 35.49 2.12 64.50 62.43 "
        "2# vulcanizate 3.18 5.68 10.72 60.08 1.44 39.55 84.06",
        "Molecular weight between crosslinking points.",
        "Mc",
        "(kg/mol)",
        "A(Mc)",
        "(%)",
        "T2",
        "(ms)",
    )
    # The table is physically above the new section but inherits its
    # breadcrumb because the heading was encountered in the opposite column
    # on the preceding PDF page.
    wrong_section = (
        "3. Results > 3.4. Dynamic mechanical properties > "
        "3.4.1. Temperature sweep"
    )
    bboxes = (
        (42.0, 66.0, 145.0, 81.0),
        (48.0, 89.0, 173.0, 96.0),
        (235.0, 101.0, 304.0, 109.0),
        (142.0, 101.0, 207.0, 109.0),
        (48.0, 124.0, 539.0, 173.0),
        (48.0, 194.0, 197.0, 221.0),
        (332.0, 102.0, 340.0, 110.0),
        (332.0, 111.0, 358.0, 118.0),
        (386.0, 101.0, 406.0, 110.0),
        (386.0, 111.0, 395.0, 118.0),
        (435.0, 102.0, 441.0, 110.0),
        (435.0, 111.0, 448.0, 118.0),
    )
    pages = [
        PageText(
            page_number=9,
            content="\n".join(blocks),
            blocks=blocks,
            block_sections=tuple(wrong_section for _ in blocks),
            block_columns=(0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1),
            block_bboxes=bboxes,
            page_width=600.0,
        )
    ]

    candidates = extract_domain_candidates(pages, "nmr", limit=4)
    table_candidates = [
        candidate for candidate in candidates if "12.43" in candidate.text
    ]
    assert table_candidates
    assert "Mc" in table_candidates[0].text
    assert "(kg/mol)" in table_candidates[0].text


def test_reference_list_is_not_treated_as_domain_evidence() -> None:
    references = (
        "[63] Payne AR. J Appl Polym Sci 1962;6(19):57-63. "
        "[64] Harwood JAC, Mullins L, Payne AR. J Appl Polym Sci."
    )
    pages = [
        PageText(
            page_number=12,
            content=references,
            blocks=(references,),
            block_sections=("References",),
        )
    ]

    assert extract_domain_candidates(pages, "mechanical") == []


def test_generate_extractive_bundle_creates_twelve_valid_bilingual_files(
    tmp_path: Path,
) -> None:
    package = _package(tmp_path, RICH_FULL_TEXT)
    output = tmp_path / "output"
    result = generate_package_bundle(package, output_dir=output, use_model=False)

    assert result.ok is True
    assert result.skipped is False
    assert result.file_count == 12
    assert set(result.availability) == set(INTERPRETATION_TYPES)
    assert set(result.availability.values()) == {"available"}

    record = json.loads((package / "record.json").read_text(encoding="utf-8"))
    valid = validate_derived_bundle(
        output,
        visible_id=record["visible_id"],
        internal_id=record["internal_id"],
        valid_pages={1, 2, 3, 4},
        valid_evidence_hashes=result.evidence_hashes,
    )
    assert valid.ok is True

    for domain in INTERPRETATION_TYPES:
        assert (output / f"{domain}.md").read_bytes() == (
            output / f"{domain}_zh.md"
        ).read_bytes()
        en = (output / f"{domain}_en.md").read_text(encoding="utf-8")
        assert "PDF_PAGE:" in en
        assert not any("\u4e00" <= char <= "\u9fff" for char in en)


def test_not_reported_and_insufficient_evidence_are_distinct(tmp_path: Path) -> None:
    package = _package(
        tmp_path,
        """<!-- PDF_PAGE:1 -->
## PDF p.1
The polymer was examined by 1H NMR spectroscopy.
<!-- PDF_PAGE:2 -->
## PDF p.2
General synthesis details are reported here.
""",
    )
    output = tmp_path / "output"
    result = generate_package_bundle(package, output_dir=output, use_model=False)

    assert result.availability["nmr"] == "insufficient_evidence"
    assert result.availability["tem"] == "not_reported"
    nmr = parse_derived_document((output / "nmr.md").read_text(encoding="utf-8"))
    tem = parse_derived_document((output / "tem.md").read_text(encoding="utf-8"))
    assert nmr.metadata["evidence_count"] >= 1
    assert tem.metadata["evidence_count"] == 0
    assert "0 MPa" not in nmr.body + tem.body


def test_generation_is_resumable_by_input_and_pipeline_hash(tmp_path: Path) -> None:
    package = _package(tmp_path, RICH_FULL_TEXT)
    output = tmp_path / "output"
    first = generate_package_bundle(package, output_dir=output, use_model=False)
    mtimes = {
        path.name: path.stat().st_mtime_ns for path in output.glob("*.md")
    }
    second = generate_package_bundle(package, output_dir=output, use_model=False)

    assert first.skipped is False
    assert second.skipped is True
    assert mtimes == {
        path.name: path.stat().st_mtime_ns for path in output.glob("*.md")
    }


def test_published_derived_assets_do_not_invalidate_input_signature(
    tmp_path: Path,
) -> None:
    package = _package(tmp_path, RICH_FULL_TEXT)
    output = tmp_path / "output"
    first = generate_package_bundle(package, output_dir=output, use_model=False)
    record_path = package / "record.json"
    record = json.loads(record_path.read_text(encoding="utf-8"))
    record["assets"].append(
        {
            "asset_type": "text",
            "relative_path": "mechanical.md",
            "source_sha256": "0" * 64,
        }
    )
    record["derived_interpretations"] = {
        "pipeline_version": "published-metadata"
    }
    record_path.write_text(
        json.dumps(record, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    second = generate_package_bundle(package, output_dir=output, use_model=False)

    assert first.input_signature == second.input_signature
    assert second.skipped is True


def test_validated_model_payload_adds_professional_bilingual_sections(
    tmp_path: Path,
) -> None:
    package = _package(tmp_path, RICH_FULL_TEXT)

    def model_generator(_record, candidates_by_domain, _model):
        payload = {}
        for domain, candidates in candidates_by_domain.items():
            evidence_id = candidates[0].evidence_id
            payload[domain] = {
                "summary_zh": "原文提供了可追溯的专业表征结果。",
                "summary_en": "The source provides a traceable characterization result.",
                "methods": [
                    {
                        "name_zh": "文献报告的方法",
                        "name_en": "Source-reported method",
                        "condition_zh": "条件按原文保留",
                        "condition_en": "Conditions retained from the source",
                        "evidence_ids": [evidence_id],
                    }
                ],
                "results": [],
                "interpretations": [
                    {
                        "text_zh": "该结论仅限原文比较体系。",
                        "text_en": "The conclusion is limited to the source comparison.",
                        "evidence_ids": [evidence_id],
                    }
                ],
                "limitations_zh": ["未进行曲线数字化。"],
                "limitations_en": ["No curve digitization was performed."],
            }
        return payload, "test-model"

    output = tmp_path / "model-output"
    result = generate_package_bundle(
        package,
        output_dir=output,
        use_model=True,
        model="test-model",
        model_generator=model_generator,
    )

    assert result.model == "test-model"
    assert "原文提供了可追溯的专业表征结果" in (
        output / "mechanical.md"
    ).read_text(encoding="utf-8")
    assert "traceable characterization result" in (
        output / "mechanical_en.md"
    ).read_text(encoding="utf-8")


def test_invalid_model_payload_is_retried_and_never_cached(
    tmp_path: Path,
) -> None:
    package = _package(tmp_path, RICH_FULL_TEXT)
    calls = 0

    def model_generator(_record, candidates_by_domain, _model):
        nonlocal calls
        calls += 1
        payload = {}
        for domain, candidates in candidates_by_domain.items():
            evidence_id = candidates[0].evidence_id
            summary_en = (
                "Unsupported summary value: 999 MPa"
                if calls == 1
                else "Only the cited evidence is summarized."
            )
            payload[domain] = {
                "summary_zh": "仅概括所引证据。",
                "summary_en": summary_en,
                "methods": [
                    {
                        "name_zh": "原文方法",
                        "name_en": "Source method",
                        "condition_zh": "条件见所引证据",
                        "condition_en": (
                            "Conditions retained exactly from the cited evidence"
                        ),
                        "evidence_ids": [evidence_id],
                    }
                ],
                "results": [],
                "interpretations": [],
                "limitations_zh": ["未外推。"],
                "limitations_en": ["No extrapolation."],
            }
        return payload, "retry-test-model"

    output = tmp_path / "retry-output"
    result = generate_package_bundle(
        package,
        output_dir=output,
        use_model=True,
        model="retry-test-model",
        model_generator=model_generator,
    )

    assert result.ok is True
    assert calls == 2
    cached = json.loads(
        (output / "_derived_model_response.json").read_text(encoding="utf-8")
    )
    assert "999 MPa" not in json.dumps(cached, ensure_ascii=False)


def test_nmr_payload_rejects_gpc_only_molecular_weight_metrics() -> None:
    pages = parse_full_text_pages(RICH_FULL_TEXT)
    candidates_by_domain = {
        domain: extract_domain_candidates(pages, domain)
        for domain in INTERPRETATION_TYPES
    }
    payload = {}
    for domain, candidates in candidates_by_domain.items():
        evidence_id = candidates[0].evidence_id
        payload[domain] = {
            "summary_zh": "仅使用所引证据。",
            "summary_en": "Only cited evidence is used.",
            "methods": [],
            "results": [],
            "interpretations": [],
            "limitations_zh": [],
            "limitations_en": [],
        }
        if domain == "nmr":
            payload[domain]["results"] = [
                {
                    "metric_zh": "数均分子量",
                    "metric_en": "Number-average molecular weight (Mn)",
                    "sample": "-",
                    "value": "-",
                    "unit": "-",
                    "comparison_zh": "-",
                    "comparison_en": "-",
                    "evidence_ids": [evidence_id],
                }
            ]

    try:
        _validate_model_payload(payload, {}, candidates_by_domain)
    except ValueError as exc:
        assert "GPC-derived" in str(exc)
    else:
        raise AssertionError("NMR payload accepted a GPC-only Mn metric")


def test_result_unit_must_be_present_in_cited_evidence() -> None:
    table = (
        "Table 6 NMR relaxation parameters. Molecular weight between "
        "crosslinking points Mc (kg/mol) 12.43 10.95 14.53 10.72"
    )
    candidates = extract_domain_candidates(
        [
            PageText(
                page_number=9,
                content=table,
                blocks=(table,),
                block_sections=("3.3.3. Crosslink density",),
            )
        ],
        "nmr",
    )
    payload = {
        "nmr": {
            "summary_zh": "NMR relaxation result.",
            "summary_en": "NMR relaxation result.",
            "methods": [],
            "results": [
                {
                    "metric_zh": "Mc",
                    "metric_en": "Mc",
                    "sample": "-",
                    "value": "12.43/10.95",
                    "unit": "g/mol",
                    "comparison_zh": "-",
                    "comparison_en": "-",
                    "evidence_ids": [candidates[0].evidence_id],
                }
            ],
            "interpretations": [],
            "limitations_zh": [],
            "limitations_en": [],
        }
    }

    try:
        _validate_model_payload(
            payload,
            {},
            {
                "mechanical": [],
                "dsc": [],
                "nmr": candidates,
                "tem": [],
            },
        )
    except ValueError as exc:
        assert "unit unsupported" in str(exc)
    else:
        raise AssertionError("NMR payload accepted g/mol for kg/mol evidence")


def test_production_validation_drops_only_unverifiable_items() -> None:
    text = "Tensile strength reached 18.2 MPa in the reported mechanical test."
    candidates = extract_domain_candidates(
        [PageText(page_number=2, content=text, blocks=(text,))],
        "mechanical",
    )
    assert classify_availability(candidates) == "available"
    evidence_id = candidates[0].evidence_id
    payload = {
        "mechanical": {
            "summary_zh": "Only evidence-supported items are retained.",
            "summary_en": "Only evidence-supported items are retained.",
            "methods": [],
            "results": [
                {
                    "metric_zh": "Tensile strength",
                    "metric_en": "Tensile strength",
                    "sample": "-",
                    "value": "18.2",
                    "unit": "MPa",
                    "comparison_zh": "-",
                    "comparison_en": "-",
                    "evidence_ids": [evidence_id],
                },
                {
                    "metric_zh": "Unsupported temperature",
                    "metric_en": "Unsupported temperature",
                    "sample": "-",
                    "value": "-100",
                    "unit": "C",
                    "comparison_zh": "-",
                    "comparison_en": "-",
                    "evidence_ids": [evidence_id],
                },
                {
                    "metric_zh": "Foreign evidence",
                    "metric_en": "Foreign evidence",
                    "sample": "-",
                    "value": "-",
                    "unit": "-",
                    "comparison_zh": "-",
                    "comparison_en": "-",
                    "evidence_ids": ["D01"],
                },
            ],
            "interpretations": [],
            "limitations_zh": [],
            "limitations_en": [],
        }
    }

    validated = _validate_model_payload(
        payload,
        {},
        {
            "mechanical": candidates,
            "dsc": [],
            "nmr": [],
            "tem": [],
        },
        drop_unsupported_items=True,
    )

    assert [row["value"] for row in validated["mechanical"]["results"]] == [
        "18.2"
    ]


def test_celsius_unit_accepts_pdf_text_with_omitted_degree_symbol() -> None:
    assert _unit_is_supported("°C", "The Tg was 28C higher than the control.")
    assert _unit_is_supported("°C", "DSC reported a value of -38 °C.")
    assert not _unit_is_supported("°C", "The cited evidence contains no temperature.")


def test_inverse_metre_unit_accepts_flattened_pdf_notation() -> None:
    assert _unit_is_supported(
        "kN·m⁻¹",
        "Tear strength (KNm-1) 32.8 33.7 33.1 32.9",
    )
    assert _unit_is_supported(
        "kN·m⁻¹",
        "Tear strength (KNm21) 20.3 21.5 23.7 25.5",
    )


def test_pdf_degree_glyph_encoded_as_eight_preserves_zero_celsius() -> None:
    assert "0" in _numeric_keys_from_text(
        "The tan delta value at 08C was reported for wet-skid resistance."
    )


def test_numeric_range_hyphen_does_not_make_second_endpoint_negative() -> None:
    assert _numeric_keys_from_text("7.09-7.17 ppm") == {"7.09", "7.17"}
    assert _numeric_keys_from_text("-38.5 to -36.7 °C") == {
        "-38.5",
        "-36.7",
    }


def test_chemical_locant_hyphen_is_not_a_negative_sign() -> None:
    assert _numeric_keys_from_text(
        "cis-1,4-polybutadiene and 顺式-1,4-丁二烯"
    ) == {"1", "4"}


def test_model_payload_accepts_hyphenated_numeric_range_from_evidence() -> None:
    text = (
        "The 1H NMR spectrum showed aromatic signals between "
        "7.09 and 7.17 ppm."
    )
    candidates = extract_domain_candidates(
        [PageText(page_number=4, content=text, blocks=(text,))],
        "nmr",
    )
    assert classify_availability(candidates) == "available"
    payload = {
        "nmr": {
            "summary_zh": "The reported range is 7.09-7.17 ppm.",
            "summary_en": "The reported range is 7.09-7.17 ppm.",
            "methods": [],
            "results": [
                {
                    "metric_zh": "Aromatic signal",
                    "metric_en": "Aromatic signal",
                    "sample": "-",
                    "value": "7.09-7.17",
                    "unit": "ppm",
                    "comparison_zh": "-",
                    "comparison_en": "-",
                    "evidence_ids": [candidates[0].evidence_id],
                }
            ],
            "interpretations": [],
            "limitations_zh": [],
            "limitations_en": [],
        }
    }

    validated = _validate_model_payload(
        payload,
        {},
        {
            "mechanical": [],
            "dsc": [],
            "nmr": candidates,
            "tem": [],
        },
    )

    assert validated["nmr"]["results"][0]["value"] == "7.09-7.17"


def test_unknown_evidence_error_lists_unknown_and_allowed_ids() -> None:
    text = "Tensile strength was 18.2 MPa at 25 °C."
    candidates = extract_domain_candidates(
        [PageText(page_number=1, content=text, blocks=(text,))],
        "mechanical",
    )
    payload = {
        "mechanical": {
            "summary_zh": "Mechanical result.",
            "summary_en": "Mechanical result.",
            "methods": [
                {
                    "name_zh": "拉伸测试",
                    "name_en": "Tensile test",
                    "condition_zh": "25 °C",
                    "condition_en": "25 °C",
                    "evidence_ids": ["D01"],
                }
            ],
            "results": [],
            "interpretations": [],
            "limitations_zh": [],
            "limitations_en": [],
        }
    }

    try:
        _validate_model_payload(
            payload,
            {},
            {
                "mechanical": candidates,
                "dsc": [],
                "nmr": [],
                "tem": [],
            },
        )
    except ValueError as exc:
        message = str(exc)
        assert "D01" in message
        assert candidates[0].evidence_id in message
    else:
        raise AssertionError("Payload accepted an evidence ID from another domain")


def test_redundant_cross_domain_evidence_id_is_removed_when_local_evidence_suffices():
    text = (
        "TEM showed nano-scale dispersion with few aggregates. At SiO2/CB "
        "20/50, the Payne effect was the lowest."
    )
    candidates = extract_domain_candidates(
        [PageText(page_number=5, content=text, blocks=(text,))],
        "tem",
    )
    payload = {
        "tem": {
            "summary_zh": "TEM result.",
            "summary_en": "TEM result.",
            "methods": [],
            "results": [],
            "interpretations": [
                {
                    "text_zh": "20/50 配比具有纳米分散和最低 Payne 效应。",
                    "text_en": (
                        "The 20/50 ratio has nano-scale dispersion and the "
                        "lowest Payne effect."
                    ),
                    "evidence_ids": [candidates[0].evidence_id, "M08"],
                }
            ],
            "limitations_zh": [],
            "limitations_en": [],
        }
    }

    validated = _validate_model_payload(
        payload,
        {},
        {
            "mechanical": [],
            "dsc": [],
            "nmr": [],
            "tem": candidates,
        },
    )

    assert validated["tem"]["interpretations"][0]["evidence_ids"] == [
        candidates[0].evidence_id
    ]


def test_nmr_relaxation_table_is_deterministically_mapped() -> None:
    table = (
        "Table 6 Relaxation parameters of rubbers. "
        "Physical XLD x 10-5 Chemical XLD x 10-5 (mol/cm3) (mol/cm3) "
        "1# rubber compound 7.64 - 12.43 35.49 2.12 64.50 62.43 "
        "1# vulcanizate 4.57 4.11 10.95 57.78 1.60 41.70 80.49 "
        "2# rubber compound 6.54 - 14.53 46.51 2.00 53.30 45.70 "
        "2# vulcanizate 3.18 5.68 10.72 60.08 1.44 39.55 84.06 "
        "3# rubber compound 7.43 - 12.78 44.39 2.02 55.30 59.12 "
        "3# vulcanizate 4.03 4.84 10.97 58.24 1.52 41.78 80.25 "
        "a Physical crosslink density. b Chemical crosslink density. "
        "Mc (kg/mol) A(Mc) (%) T2 (ms) A(T2) (%) qM2 x 104 (s2)"
    )
    candidates = extract_domain_candidates(
        [
            PageText(
                page_number=9,
                content=table,
                blocks=(table,),
                block_sections=("3.3.3. Crosslink density",),
            )
        ],
        "nmr",
    )
    payload = {
        "nmr": {
            "summary_zh": "NMR 弛豫参数。",
            "summary_en": "NMR relaxation parameters.",
            "methods": [],
            "results": [],
            "interpretations": [],
            "limitations_zh": [],
            "limitations_en": [],
        }
    }

    validated = _validate_model_payload(
        payload,
        {},
        {
            "mechanical": [],
            "dsc": [],
            "nmr": candidates,
            "tem": [],
        },
    )
    metrics = {
        row["metric_en"]: row for row in validated["nmr"]["results"]
    }
    assert metrics[
        "Molecular weight between crosslinking points (Mc)"
    ]["value"] == "12.43/10.95/14.53/10.72/12.78/10.97"
    assert metrics[
        "Molecular weight between crosslinking points (Mc)"
    ]["unit"] == "kg/mol"
    assert metrics["Relaxation time T2"]["value"] == (
        "2.12/1.60/2.00/1.44/2.02/1.52"
    )
    assert metrics["High-mobile fraction A(T2)"]["unit"] == "%"


def test_dsc_uses_source_reported_values_not_recalculated_difference() -> None:
    evidence = (
        "DSC showed Tg at -38.5 \u00b0C for A-SSBR-1 and that with Tg at "
        "-36.7 \u00b0C for SiO2/A-SSBR-1 are observed; an increment of nearly "
        "2 \u00b0C after adding silica to rubber."
    )
    candidates = extract_domain_candidates(
        [
            PageText(
                page_number=7,
                content=evidence,
                blocks=(evidence,),
                block_sections=("3.3.1. DSC effect on Tg",),
            )
        ],
        "dsc",
    )
    payload = {
        "dsc": {
            "summary_zh": "DSC 结果。",
            "summary_en": "DSC results.",
            "methods": [],
            "results": [
                {
                    "metric_zh": "自行计算温差",
                    "metric_en": "Recalculated Tg difference",
                    "sample": "-",
                    "value": "1.8",
                    "unit": "\u00b0C",
                    "comparison_zh": "-",
                    "comparison_en": "-",
                    "evidence_ids": [candidates[0].evidence_id],
                }
            ],
            "interpretations": [],
            "limitations_zh": [],
            "limitations_en": [],
        }
    }

    validated = _validate_model_payload(
        payload,
        {},
        {
            "mechanical": [],
            "dsc": candidates,
            "nmr": [],
            "tem": [],
        },
    )
    values = {
        row["value"] for row in validated["dsc"]["results"]
    }
    assert values == {"-38.5", "-36.7", "~2"}
    assert "1.8" not in values


def test_mechanical_payload_deterministically_restores_explicit_table_metrics() -> None:
    table = (
        "Table 8 Mechanical properties. Shore A hardness 68 60 60 "
        "Sample no. 1# vulcanizate 2# vulcanizate 3# vulcanizate "
        "Tensile strength (MPa) 14.3 17.6 16.0 "
        "Elongation at break (%) 593 440 459 Permanent set (%) 18 10 10 "
        "Tear strength (kN/m) 31.9 38.0 37.4 "
        "Compression heat 14.9 8.5 10.2 build-up (\u00b0C)"
    )
    candidates = extract_domain_candidates(
        [
            PageText(
                page_number=10,
                content=table,
                blocks=(table,),
                block_sections=("3.5. Mechanical properties",),
            )
        ],
        "mechanical",
    )
    payload = {
        "mechanical": {
            "summary_zh": "表格报告了力学数据。",
            "summary_en": "The table reports mechanical data.",
            "methods": [],
            "results": [],
            "interpretations": [],
            "limitations_zh": [],
            "limitations_en": [],
        }
    }

    validated = _validate_model_payload(
        payload,
        {},
        {
            "mechanical": candidates,
            "dsc": [],
            "nmr": [],
            "tem": [],
        },
    )
    metrics = {
        row["metric_en"]: row
        for row in validated["mechanical"]["results"]
    }
    assert metrics["Shore A hardness"]["value"] == "68/60/60"
    assert metrics["Tensile strength"]["value"] == "14.3/17.6/16.0"
    assert metrics["Elongation at break"]["value"] == "593/440/459"
    assert metrics["Permanent set"]["value"] == "18/10/10"
    assert metrics["Tear strength"]["value"] == "31.9/38.0/37.4"
    assert metrics["Compression heat build-up"]["value"] == "14.9/8.5/10.2"


def test_generic_mechanical_table_rows_are_split_for_four_samples() -> None:
    table = (
        "Table 4 Vulcanizing and mechanical properties. "
        "Compound no. A1 A2 A3 A4 "
        "t10 (m:s) 4:47 4:09 4:05 4:29 "
        "Shore A Hardness 75 71 73 74 "
        "Tensile strength (MPa) 15.5 17.3 19.0 18.2 "
        "Modulus at 300% (MPa) 12.9 12.6 13.3 12.3 "
        "Elongation at break (%) 351 384 413 414 "
        "Permanent set (%) 8 5 5 8 "
        "Tear strength (kN/m) 32.8 33.7 33.1 32.9 "
        "Resilience (%) 31 47 40 38 "
        "Compression heat build-up (°C) 15.1 11.0 12.5 13.5 "
        "Compression permanent set (%) 2.71 1.43 1.66 2.02"
    )
    candidates = extract_domain_candidates(
        [
            PageText(
                page_number=8,
                content=table,
                blocks=(table,),
                block_sections=("3. Results > Mechanical properties",),
            )
        ],
        "mechanical",
    )
    payload = {
        "mechanical": {
            "summary_zh": "表格报告了四组力学数据。",
            "summary_en": "The table reports four-sample mechanical data.",
            "methods": [],
            "results": [],
            "interpretations": [],
            "limitations_zh": [],
            "limitations_en": [],
        }
    }

    validated = _validate_model_payload(
        payload,
        {},
        {
            "mechanical": candidates,
            "dsc": [],
            "nmr": [],
            "tem": [],
        },
    )
    metrics = {
        row["metric_en"]: row
        for row in validated["mechanical"]["results"]
    }

    assert metrics["Shore A hardness"]["sample"] == "A1/A2/A3/A4"
    assert metrics["Shore A hardness"]["value"] == "75/71/73/74"
    assert metrics["Tensile strength"]["value"] == "15.5/17.3/19.0/18.2"
    assert metrics["Elongation at break"]["value"] == "351/384/413/414"
    assert metrics["Permanent set"]["value"] == "8/5/5/8"
    assert metrics["Tear strength"]["value"] == "32.8/33.7/33.1/32.9"
    assert metrics["Compression heat build-up"]["value"] == (
        "15.1/11.0/12.5/13.5"
    )


def test_flexible_mechanical_table_rows_preserve_source_units() -> None:
    table = (
        "Table 7 Mechanical properties. "
        "Hardness (Shore A) 74 75 76 "
        "Elongation at the break (%) 440 410 450 "
        "Tensile strength (kgf cm−2) 187 208 239 "
        "Tear strength (kgf cm−1) 62.0 80.7 81.5 "
        "Compression heat build-up/◦C 20.9 16.2"
    )
    candidates = extract_domain_candidates(
        [PageText(page_number=9, content=table, blocks=(table,))],
        "mechanical",
    )

    metrics = {
        row["metric_en"]: row
        for row in _deterministic_mechanical_table_results(candidates)
    }

    assert metrics["Shore A hardness"]["value"] == "74/75/76"
    assert metrics["Elongation at break"]["value"] == "440/410/450"
    assert metrics["Tensile strength"]["unit"] == "kgf cm−2"
    assert metrics["Tear strength"]["unit"] == "kgf cm−1"
    assert metrics["Compression heat build-up"]["value"] == "20.9/16.2"


def test_patent_ocr_mechanical_values_are_repaired_in_table_context() -> None:
    table = (
        "Table 1 Stress-Strain results. "
        "Ultimate tensile strength (MPa) 18.1 16.2 16.9 "
        "Ultimate elongation (%) 6OO 485 525 "
        "Shore A hardness (23 C.) 66 67 66"
    )
    candidates = extract_domain_candidates(
        [PageText(page_number=7, content=table, blocks=(table,))],
        "mechanical",
    )

    metrics = {
        row["metric_en"]: row
        for row in _deterministic_mechanical_table_results(candidates)
    }

    assert metrics["Tensile strength"]["value"] == "18.1/16.2/16.9"
    assert metrics["Elongation at break"]["value"] == "600/485/525"
    assert "600" in _numeric_keys_from_text(table)


def test_temperature_specific_shore_hardness_keeps_condition_pairs() -> None:
    table = (
        "Table 2 Properties. Shore A Hardness "
        "23° C. 64 100° C. 63 DIN Abrasion Rel. Vol. Loss 108"
    )
    candidates = extract_domain_candidates(
        [PageText(page_number=5, content=table, blocks=(table,))],
        "mechanical",
    )

    metrics = {
        row["metric_en"]: row
        for row in _deterministic_mechanical_table_results(candidates)
    }

    assert metrics["Shore A hardness"]["sample"] == "23° C./100° C."
    assert metrics["Shore A hardness"]["value"] == "64/63"


def test_chart_axis_ticks_are_not_promoted_to_table_results() -> None:
    text = (
        "Table 8.3 is discussed below. 600 500 Elongation at break (%) "
        "400 300 200 at 100 % strain (Figure 8.9) and Mooney viscosity."
    )
    candidates = extract_domain_candidates(
        [PageText(page_number=157, content=text, blocks=(text,))],
        "mechanical",
    )

    metrics = {
        row["metric_en"]
        for row in _deterministic_mechanical_table_results(candidates)
    }

    assert "Elongation at break" not in metrics


def test_rejected_package_cannot_be_generated(tmp_path: Path) -> None:
    package = _package(tmp_path, RICH_FULL_TEXT)
    record_path = package / "record.json"
    record = json.loads(record_path.read_text(encoding="utf-8"))
    record["quality_status"] = "rejected"
    record_path.write_text(
        json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    try:
        generate_package_bundle(package, output_dir=tmp_path / "out")
    except ValueError as exc:
        assert "accepted" in str(exc)
    else:
        raise AssertionError("rejected package was generated")
