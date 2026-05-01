# Municipal Construction Document Agent

一个面向市政工程项目的施工资料自动化 Agent 原型，用于把现场照片、Excel/CSV 台账、施工记录等多源数据，自动整理为施工日志、周报、形象进度描述和异常检查结果。

> 本仓库是用于申请小米 MiMo Token / 展示 Agent 实践思路的工程化版本。示例数据均为脱敏模拟数据，不包含真实项目敏感资料。

## 1. 项目解决的核心痛点

市政雨污水工程现场资料通常分散在：

- 现场照片、视频、微信群记录；
- Excel 进度台账、材料进场表、工程量统计表；
- 每日施工日志、周报、形象进度说明；
- 后续结算、验收、审计需要的证据链资料。

人工处理时常见问题：

1. 照片与施工部位、工程量难以快速对应；
2. 日报/周报重复编写，耗时高；
3. 文字表述风格不一致，容易漏项；
4. 进度台账和影像资料之间缺少自动校验；
5. 结算和资料追溯时，需要反复翻找原始记录。

本项目通过 Agent 流程把“资料收集 → 数据校验 → 报告生成 → 异常提示”串成可复用链路。

## 2. 系统目标

- 自动读取施工照片清单与进度台账；
- 根据照片文件名、说明文字或视觉模型结果识别施工类型；
- 将照片、施工部位、工程量进行关联；
- 自动生成标准化施工日志和形象进度描述；
- 输出异常检查结果，例如照片缺失、工程量异常、台账记录不完整；
- 为后续接入多模态模型、OCR、LLM API 和自动化归档保留接口。

## 3. 核心逻辑流

```text
输入数据
  ├── 施工照片/照片清单
  ├── 进度台账/工程量表
  └── 现场文字记录
        ↓
主控 Orchestrator
        ↓
  ├── ImageParserAgent：识别照片对应的施工类型、部位、日期
  ├── LedgerValidatorAgent：校验台账工程量、单位、日期、部位
  ├── EvidenceMatcherAgent：把照片证据与台账记录进行匹配
  └── ReportWriterAgent：生成施工日志、周报、形象进度说明
        ↓
输出结果
  ├── daily_report.md
  ├── progress_summary.md
  └── validation_issues.json
```

## 4. 多 Agent 设计

| Agent | 职责 | 输入 | 输出 |
|---|---|---|---|
| ImageParserAgent | 解析照片信息，识别施工场景 | 图片/照片清单/视觉模型结果 | 日期、部位、工序、证据摘要 |
| LedgerValidatorAgent | 校验台账数据完整性和合理性 | 工程量台账 | 异常记录、统计结果 |
| EvidenceMatcherAgent | 关联照片与台账 | 影像证据 + 台账 | 匹配关系、缺失项 |
| ReportWriterAgent | 生成标准化报告 | 匹配结果 + 项目上下文 | 日志、周报、进度描述 |
| Orchestrator | 调度各 Agent 串联执行 | 配置文件 + 输入数据 | 完整输出目录 |

## 5. 目录结构

```text
municipal-agent-repo/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
├── docs/
│   ├── mimo_application_technical.md
│   ├── architecture.md
│   └── token_plan.md
├── prompts/
│   ├── report_writer_prompt.md
│   └── validation_prompt.md
├── src/
│   ├── run_demo.py
│   ├── agents/
│   │   ├── image_parser.py
│   │   ├── ledger_validator.py
│   │   ├── evidence_matcher.py
│   │   └── report_writer.py
│   └── core/
│       ├── models.py
│       └── orchestrator.py
├── examples/
│   ├── input/
│   │   ├── photo_manifest.csv
│   │   └── progress_ledger.csv
│   └── output/
│       └── sample_daily_report.md
└── tests/
    └── test_pipeline.py
```

## 6. 快速运行

```bash
# 1. 克隆仓库后进入目录
cd municipal-agent-repo

# 2. 建议创建虚拟环境
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

# 3. 安装依赖
pip install -r requirements.txt

# 4. 运行演示流程
python -m src.run_demo
```

运行后会在 `examples/output/` 下生成：

- `daily_report.md`
- `validation_issues.json`

## 7. 当前版本能力边界

当前仓库是可运行的工程原型，示例代码主要演示 Agent 链路和数据结构：

- 照片识别部分暂用照片清单字段和文件名规则模拟；
- 后续可替换为多模态模型 API；
- 报告生成当前为模板化输出，后续可接入 LLM；
- 台账格式目前以 CSV 演示，实际项目可扩展为 Excel 读取。

## 8. 后续扩展方向

- 接入多模态模型，对现场照片进行真实图像理解；
- 接入 OCR，提取水印相机时间、地点、桩号等信息；
- 支持 Excel 模板自动读取与写回；
- 增加 Token 预算控制、缓存和批处理队列；
- 增加工程量异常识别规则，例如同一部位重复计量、日期倒挂、照片缺失；
- 自动生成月度材料进场表、施工周报、竣工资料索引表。

## 9. Token 使用规划

详见 [`docs/token_plan.md`](docs/token_plan.md)。

## 10. License

MIT License
