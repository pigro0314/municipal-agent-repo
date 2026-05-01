# Token Plan

## 1. Usage Scenario

The token budget is mainly used for municipal engineering document automation:

1. photo understanding;
2. construction log generation;
3. weekly/monthly progress report generation;
4. ledger validation;
5. evidence-chain summary for later measurement and settlement.

## 2. Estimated Daily Workload

| Item | Estimated Volume | Model Usage |
|---|---:|---|
| Site photos | 50-100 photos/day | multimodal understanding |
| Ledger rows | 50-200 rows/day | validation and summarization |
| Daily report | 1-3 reports/day | text generation |
| Weekly summary | 1 report/week | long context summarization |
| Error checking | daily batch | rule + LLM review |

## 3. Estimated Token Consumption

| Module | Estimated Tokens/Day |
|---|---:|
| Image understanding | 150k-400k |
| Ledger validation | 50k-120k |
| Report writing | 50k-150k |
| Review and rewrite | 30k-100k |
| Buffer | 50k-100k |
| Total | 300k-800k |

## 4. Optimization Strategy

- Use deterministic Python rules for simple validation.
- Use LLM only for semantic extraction, report generation and uncertain cases.
- Cache photo analysis results by file hash.
- Batch similar records into one model request.
- Separate draft generation and final polishing to reduce repeated long-context calls.
