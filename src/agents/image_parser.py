from __future__ import annotations

import csv
from pathlib import Path
from typing import List

from src.core.models import PhotoEvidence


class ImageParserAgent:
    """Parse construction photo manifest into structured evidence.

    Current demo version does not read actual image pixels. It infers work type
    from filename and caption. This class can be replaced by a multimodal model
    adapter later.
    """

    WORK_TYPE_KEYWORDS = {
        "沟槽开挖": ["沟槽", "开挖", "trench", "excavation"],
        "管道安装": ["管道", "安装", "pipe", "installation"],
        "检查井施工": ["检查井", "井", "manhole"],
        "路面恢复": ["路面", "恢复", "road", "pavement"],
        "闭水试验": ["闭水", "试验", "water_test"],
    }

    def parse(self, manifest_path: str | Path) -> List[PhotoEvidence]:
        manifest_path = Path(manifest_path)
        rows: List[PhotoEvidence] = []

        with manifest_path.open("r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                text = f"{row.get('file_name', '')} {row.get('caption', '')}".lower()
                work_type, confidence = self._infer_work_type(text)
                rows.append(
                    PhotoEvidence(
                        date=row.get("date", "").strip(),
                        location=row.get("location", "").strip(),
                        file_name=row.get("file_name", "").strip(),
                        caption=row.get("caption", "").strip(),
                        work_type=work_type,
                        confidence=confidence,
                    )
                )
        return rows

    def _infer_work_type(self, text: str) -> tuple[str, float]:
        for work_type, keywords in self.WORK_TYPE_KEYWORDS.items():
            if any(keyword.lower() in text for keyword in keywords):
                return work_type, 0.82
        return "未识别", 0.3
