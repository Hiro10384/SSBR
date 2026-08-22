from scripts.evaluate_derived_pilot import _structured_results_section


def test_nmr_unit_gate_ignores_other_units_in_source_traceability():
    text = """\
## Structured Results and Comparisons

| Parameter | Value | Unit |
|---|---|---|
| Mc | 12.43/10.95/14.53/10.72/12.78/10.97 | kg/mol |

## Source Traceability

The cited source excerpt also contains a separate GPC table using g/mol.
"""

    section = _structured_results_section(text)

    assert "12.43/10.95/14.53/10.72/12.78/10.97" in section
    assert "kg/mol" in section
    assert "GPC" not in section
    assert "using g/mol" not in section
