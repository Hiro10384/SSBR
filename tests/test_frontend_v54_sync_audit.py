from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
ENGLISH_ROOT = PROJECT_ROOT.parent / "SSBR（英文版）"


def test_frontend_v54_sync_audit_covers_both_project_local_runtimes(tmp_path: Path) -> None:
    from scripts.verify_frontend_v54_sync import audit_frontends, write_report

    report = audit_frontends(PROJECT_ROOT, ENGLISH_ROOT)

    assert report["passed"] is True
    assert report["public_url"] == "http://localhost:7870"
    assert report["languages"] == ["zh", "en"]
    assert all(check["passed"] for check in report["checks"])
    checks = {check["name"]: check for check in report["checks"]}
    assert checks["zh active three-library browser inventory"]["passed"] is True
    assert checks["en active three-library browser inventory"]["passed"] is True
    assert "179/179" in checks["zh active three-library browser inventory"]["detail"]
    assert "179/179" in checks["en active three-library browser inventory"]["detail"]

    artifacts = write_report(report, tmp_path)
    assert artifacts["json"].is_file()
    assert artifacts["markdown"].is_file()
    assert "qwen3.8-max" in artifacts["markdown"].read_text(encoding="utf-8")
