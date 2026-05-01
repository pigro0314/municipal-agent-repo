from __future__ import annotations

from pathlib import Path

from src.core.orchestrator import Orchestrator


ROOT = Path(__file__).resolve().parents[1]
INPUT_DIR = ROOT / "examples" / "input"
OUTPUT_DIR = ROOT / "examples" / "output"


def main() -> None:
    orchestrator = Orchestrator()
    result = orchestrator.run(
        photo_manifest_path=INPUT_DIR / "photo_manifest.csv",
        ledger_path=INPUT_DIR / "progress_ledger.csv",
        output_dir=OUTPUT_DIR,
    )
    print("Pipeline completed.")
    print(f"Photos parsed: {len(result.photos)}")
    print(f"Ledger records: {len(result.ledger_records)}")
    print(f"Issues found: {len(result.issues)}")
    print(f"Report: {OUTPUT_DIR / 'daily_report.md'}")


if __name__ == "__main__":
    main()
