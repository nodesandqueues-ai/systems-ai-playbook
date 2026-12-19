# Day 06 — Stop Writing "ONLY JSON" in Prompts (Contracts + 2x Retry)

> **Pillar:** AI Workflow • JSON (`@nodesandqueues.ai`)  
> **DM Keyword:** `JSONFIX`  
> **Hub Link:** [nodesandqueues-ai.pages.dev/?q=JSONFIX](https://nodesandqueues-ai.pages.dev/?q=JSONFIX)

## Why Prompt-Praying Fails in Production
Even ALL-CAPS instructions (`PLEASE ONLY JSON`) fail probabilistically when models leak polite wrappers like `Sure! Here is your JSON:` or triple-backtick fences — crashing `json.loads()` with `JSONDecodeError`.

## 2-Gate Production Contract Guardrail
1. **API-Level Schema Lock (`response_format=Invoice`)** — Constrained decoding blocks prose and markdown fences before parsing.
2. **Runtime Validator (Pydantic)** — Catches valid JSON with wrong types (e.g., `"₹499"` `str` vs `499.0` `float`).
3. **Exact-Line Bounded Retry (max `2`)** — Feeds **only the exact validation error line** back to the model; caps retries with a DLQ fallback so costs never loop infinitely.

## Run the Simulation (Zero Dependencies)
```bash
python pydantic_retry_demo.py
```
