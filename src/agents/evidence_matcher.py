from __future__ import annotations

from collections import defaultdict
from typing import Dict, List, Tuple

from src.core.models import LedgerRecord, MatchedRecord, PhotoEvidence, ValidationIssue


class EvidenceMatcherAgent:
    """Match construction photo evidence with ledger records."""

    def match(self, photos: List[PhotoEvidence], ledger_records: List[LedgerRecord]) -> List[MatchedRecord]:
        photo_index: Dict[Tuple[str, str, str], List[PhotoEvidence]] = defaultdict(list)
        for photo in photos:
            key = (photo.date, photo.location, photo.work_type)
            photo_index[key].append(photo)

        matches: List[MatchedRecord] = []
        for record in ledger_records:
            key = (record.date, record.location, record.work_type)
            matches.append(MatchedRecord(ledger=record, evidences=photo_index.get(key, [])))
        return matches

    def find_missing_evidence(self, matches: List[MatchedRecord]) -> List[ValidationIssue]:
        issues: List[ValidationIssue] = []
        for match in matches:
            if not match.has_evidence:
                record = match.ledger
                issues.append(
                    ValidationIssue(
                        issue_type="missing_photo_evidence",
                        severity="medium",
                        date=record.date,
                        location=record.location,
                        description=f"台账记录“{record.work_type}”缺少对应照片证据",
                        suggested_action="补充现场照片或核对照片命名/归档目录",
                    )
                )
        return issues
