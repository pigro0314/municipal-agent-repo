from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path
from typing import Dict, List

from src.core.models import LedgerRecord, ValidationIssue


class LedgerValidatorAgent:
    """Read and validate progress ledger records."""

    REQUIRED_FIELDS = ["date", "location", "work_type", "quantity", "unit"]

    def load(self, ledger_path: str | Path) -> List[LedgerRecord]:
        ledger_path = Path(ledger_path)
        records: List[LedgerRecord] = []

        with ledger_path.open("r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                quantity_text = str(row.get("quantity", "0")).strip()
                try:
                    quantity = float(quantity_text)
                except ValueError:
                    quantity = 0.0

                records.append(
                    LedgerRecord(
                        date=row.get("date", "").strip(),
                        location=row.get("location", "").strip(),
                        work_type=row.get("work_type", "").strip(),
                        quantity=quantity,
                        unit=row.get("unit", "").strip(),
                        remark=row.get("remark", "").strip() or None,
                    )
                )
        return records

    def validate(self, records: List[LedgerRecord]) -> List[ValidationIssue]:
        issues: List[ValidationIssue] = []
        seen = set()

        for record in records:
            if not record.date:
                issues.append(self._issue("missing_date", "high", record, "日期为空", "补充施工日期"))
            if not record.location:
                issues.append(self._issue("missing_location", "high", record, "施工部位为空", "补充施工部位"))
            if not record.work_type:
                issues.append(self._issue("missing_work_type", "medium", record, "工序类型为空", "补充工序名称"))
            if record.quantity <= 0:
                issues.append(self._issue("invalid_quantity", "high", record, "工程量小于或等于 0", "核对工程量来源"))
            if not record.unit:
                issues.append(self._issue("missing_unit", "medium", record, "计量单位为空", "补充单位"))

            key = (record.date, record.location, record.work_type)
            if key in seen:
                issues.append(self._issue("duplicate_record", "medium", record, "同一日期、部位、工序存在重复记录", "确认是否重复计量"))
            seen.add(key)

        return issues

    def summarize(self, records: List[LedgerRecord]) -> Dict[str, float]:
        summary = defaultdict(float)
        for record in records:
            summary[f"{record.work_type}({record.unit})"] += record.quantity
        return dict(summary)

    def _issue(
        self,
        issue_type: str,
        severity: str,
        record: LedgerRecord,
        description: str,
        suggested_action: str,
    ) -> ValidationIssue:
        return ValidationIssue(
            issue_type=issue_type,
            severity=severity,
            date=record.date,
            location=record.location,
            description=description,
            suggested_action=suggested_action,
        )
