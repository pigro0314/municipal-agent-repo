# Architecture

## 1. Overview

The project follows a lightweight multi-agent pipeline. Each agent is designed as a replaceable module. The current demo uses CSV files and deterministic rules, while the interfaces are prepared for multimodal model APIs and LLM providers.

## 2. Pipeline

```text
Photo Manifest + Progress Ledger
        ↓
Orchestrator
        ↓
ImageParserAgent
        ↓
LedgerValidatorAgent
        ↓
EvidenceMatcherAgent
        ↓
ReportWriterAgent
        ↓
Markdown Report + JSON Issues
```

## 3. Agent Responsibilities

### ImageParserAgent

- Reads photo manifest records.
- Extracts construction work type from filename and caption.
- Normalizes photo evidence into structured records.

Future replacement:

- Multimodal model for real image understanding.
- OCR for watermark camera text.
- EXIF extraction for time and GPS.

### LedgerValidatorAgent

- Reads progress ledger records.
- Checks missing fields.
- Checks non-positive quantities.
- Aggregates daily work quantities.

### EvidenceMatcherAgent

- Matches photo evidence with ledger rows by date, location and work type.
- Marks whether each ledger item has supporting evidence.

### ReportWriterAgent

- Generates markdown report.
- Produces construction log style output.
- Summarizes validation issues and daily quantities.

## 4. Data Model

Core dataclasses are defined in `src/core/models.py`:

- `PhotoEvidence`
- `LedgerRecord`
- `ValidationIssue`
- `MatchedRecord`
- `PipelineResult`

## 5. Extension Points

| Extension | Current Implementation | Future Implementation |
|---|---|---|
| Image understanding | Filename/caption rules | Multimodal LLM API |
| Ledger input | CSV | Excel, database, cloud sheets |
| Report generation | Markdown template | LLM prompt chain |
| Validation | Rule-based checks | Rule + LLM review |
| Archive | Local output files | Object storage / Git / Drive |
