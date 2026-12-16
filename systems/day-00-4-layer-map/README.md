# Day 00 — How Real Software & AI Systems Actually Work (4-Layer Map)

> **Pillar:** Systems • Scale (`@nodesandqueues.ai`)  
> **DM Keyword:** `START`  
> **Hub Link:** [nodesandqueues-ai.pages.dev/?q=START](https://nodesandqueues-ai.pages.dev/?q=START)

## Why Tools Break in Production
Jumping straight into LangChain, Agents, or Docker without knowing what sits around them leads to timeouts, duplicate billing, schema crashes, and runaway AI costs.

Every production system stands on **4 layers**:
1. **Edge & Gateway:** Rate limiters, JWT auth, and edge caching stop bad traffic before your database ever sees it.
2. **Async Backend:** Queues, HMAC webhooks, and idempotency keys handle retries and slow jobs safely.
3. **AI & RAG Engine:** Strict Pydantic/JSON schemas, model routers, and tenant-filtered tools make LLMs deterministic.
4. **Guardrails & Evals:** Human-in-the-loop (HITL) approvals, circuit breakers, and cost caps prevent silent disasters.

## Run the 4-Layer Simulation (Zero Dependencies)
```bash
python stack.py
```
