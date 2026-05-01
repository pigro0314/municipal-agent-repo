from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class PhotoEvidence:
    date: str
    location: str
    file_name: str
    caption: str
    work_type: str
    confidence: float = 0.0


@dataclass
class LedgerRecord:
    date: str
    location: str
    work_type: str
    quantity: float
    unit: str
    remark: Optional[str] = None


@dataclass
class ValidationIssue:
    issue_type: str
    severity: str
    date: str
    location: str
    description: str
    suggested_action: str


@dataclass
class MatchedRecord:
    ledger: LedgerRecord
    evidences: List[PhotoEvidence] = field(default_factory=list)

    @property
    def has_evidence(self) -> bool:
        return len(self.evidences) > 0


@dataclass
class PipelineResult:
    photos: List[PhotoEvidence]
    ledger_records: List[LedgerRecord]
    matches: List[MatchedRecord]
    issues: List[ValidationIssue]
    summary: Dict[str, float]
