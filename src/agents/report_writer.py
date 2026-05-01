from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import List

from src.core.models import MatchedRecord, PipelineResult, ValidationIssue


class ReportWriterAgent:
    """Generate markdown construction report."""

    def write_daily_report(self, result: PipelineResult, output_path: str | Path) -> Path:
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        lines: List[str] = []
        lines.append("# 市政工程施工日报（Agent 自动生成草稿）")
        lines.append("")
        lines.append(f"生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append("")
        lines.append("## 一、当日施工内容")
        lines.append("")

        for match in result.matches:
            record = match.ledger
            evidence_text = "有照片证据" if match.has_evidence else "照片待补充"
            lines.append(
                f"- {record.date}，{record.location}完成{record.work_type}，"
                f"工程量 {record.quantity:g}{record.unit}，{evidence_text}。"
            )

        lines.append("")
        lines.append("## 二、工程量汇总")
        lines.append("")
        for key, value in result.summary.items():
            lines.append(f"- {key}：{value:g}")

        lines.append("")
        lines.append("## 三、影像资料匹配情况")
        lines.append("")
        total = len(result.matches)
        matched = sum(1 for item in result.matches if item.has_evidence)
        lines.append(f"- 台账记录数：{total}")
        lines.append(f"- 已匹配照片证据记录数：{matched}")
        lines.append(f"- 待补充照片证据记录数：{total - matched}")

        lines.append("")
        lines.append("## 四、异常检查结果")
        lines.append("")
        if result.issues:
            for issue in result.issues:
                lines.append(
                    f"- [{issue.severity}] {issue.date} {issue.location}："
                    f"{issue.description}；建议：{issue.suggested_action}。"
                )
        else:
            lines.append("- 未发现明显异常。")

        lines.append("")
        lines.append("## 五、后续计划")
        lines.append("")
        lines.append("- 继续完善照片命名规则，确保照片、部位、工序、工程量形成可追溯证据链。")
        lines.append("- 对缺失照片证据的台账记录进行复核，必要时补充现场影像资料。")

        output_path.write_text("\n".join(lines), encoding="utf-8")
        return output_path
