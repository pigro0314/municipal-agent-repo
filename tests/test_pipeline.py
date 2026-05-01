from pathlib import Path

from src.core.orchestrator import Orchestrator


def test_pipeline_runs(tmp_path: Path) -> None:
    root = Path(__file__).resolve().parents[1]
    orchestrator = Orchestrator()
    result = orchestrator.run(
        photo_manifest_path=root / "examples" / "input" / "photo_manifest.csv",
        ledger_path=root / "examples" / "input" / "progress_ledger.csv",
        output_dir=tmp_path,
    )

    assert len(result.photos) == 4
    assert len(result.ledger_records) == 5
    assert (tmp_path / "daily_report.md").exists()
    assert (tmp_path / "validation_issues.json").exists()
    assert any(issue.issue_type == "invalid_quantity" for issue in result.issues)
    assert any(issue.issue_type == "missing_photo_evidence" for issue in result.issues)
