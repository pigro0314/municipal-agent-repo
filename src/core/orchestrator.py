from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from src.agents.evidence_matcher import EvidenceMatcherAgent
from src.agents.image_parser import ImageParserAgent
from src.agents.ledger_validator import LedgerValidatorAgent
from src.agents.report_writer import ReportWriterAgent
from src.core.models import PipelineResult


class Orchestrator:
    """Coordinate all agents in the construction document pipeline."""

    def __init__(self) -> None:
        self.image_parser = ImageParserAgent()
        self.ledger_validator = LedgerValidatorAgent()
        self.evidence_matcher = EvidenceMatcherAgent()
        self.report_writer = ReportWriterAgent()

    def run(self, photo_manifest_path: str | Path, ledger_path: str | Path, output_dir: str | Path) -> PipelineResult:
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)

        photos = self.image_parser.parse(photo_manifest_path)
        ledger_records = self.ledger_validator.load(ledger_path)
        validation_issues = self.ledger_validator.validate(ledger_records)
        matches = self.evidence_matcher.match(photos, ledger_records)
        missing_evidence_issues = self.evidence_matcher.find_missing_evidence(matches)
        summary = self.ledger_validator.summarize(ledger_records)

        result = PipelineResult(
            photos=photos,
            ledger_records=ledger_records,
            matches=matches,
            issues=validation_issues + missing_evidence_issues,
            summary=summary,
        )

        self.report_writer.write_daily_report(result, output_dir / "daily_report.md")
        self._write_issues(result, output_dir / "validation_issues.json")
        return result

    def _write_issues(self, result: PipelineResult, output_path: Path) -> None:
        payload = [asdict(issue) for issue in result.issues]
        output_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
