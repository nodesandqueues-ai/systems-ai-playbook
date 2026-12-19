# Production Systems & AI Workflows Playbook (`@nodesandqueues.ai`)

Companion code simulations, backend resilience scripts, and importable **n8n AI workflow `.json` templates** from the **Day 00 – Day 30** Reels series on Instagram ([@nodesandqueues.ai](https://instagram.com/nodesandqueues.ai)).

- **Interactive Hub & Cheat Sheets:** [nodesandqueues-ai.pages.dev](https://nodesandqueues-ai.pages.dev)
- **GitHub Org:** `github.com/nodesandqueues-ai/systems-ai-playbook`

---

## Repository Structure

- `systems/` — Runnable Python simulations & benchmarks (Idempotency Keys, Rate Limiters, Redis Geo, Consistent Hashing, Circuit Breakers, Kafka Append Logs).
- `workflows/` — Importable n8n workflow `.json` exports, Pydantic validation schemas, HITL approval patterns, and MCP server starters.

## Episode Index (Days 00–30)

| Day | Pillar | Topic | Folder / Asset | DM Keyword | Reel Link |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Day 00** | Systems | How Real Software & AI Systems Work (4-Layer Map) | [`systems/day-00-4-layer-map/`](./systems/day-00-4-layer-map/) | `START` | [Watch Reel ▶](https://www.instagram.com/p/DhAyqj9hc8j/) |
| **Day 01** | Systems | Slow 4G, 3 Clicks, 1 Payment (Idempotency Keys + Redis Lock) | [`systems/day-01-idempotency/`](./systems/day-01-idempotency/) | `IDEM` | [Watch Reel ▶](https://www.instagram.com/p/DhDWGAFPSuk/) |
| **Day 02** | Interview | Webhook vs Polling (Senior Backend Interview Trap + HMAC) | [`systems/day-02-webhook-vs-polling/`](./systems/day-02-webhook-vs-polling/) | `WEBHOOK` | [Watch Reel ▶](https://www.instagram.com/p/DhF6vOVBGVu/) |
| **Day 03** | AI Workflow | AI Invoice → CRM Pipeline (4 Production Nodes, n8n JSON) | [`workflows/day-03-ai-invoice-pipeline/`](./workflows/day-03-ai-invoice-pipeline/) | `INVOICE` | *Pending upload* |
| **Day 04** | Systems | ChatGPT Word-By-Word Streaming (HTTP SSE vs WebSockets) | [`systems/day-04-token-streaming/`](./systems/day-04-token-streaming/) | `STREAM` | *Pending upload* |
| **Day 05** | Interview | 10 HTTP Status Codes Every Backend & AI Dev Must Know | [`systems/day-05-http-codes/`](./systems/day-05-http-codes/) | `STATUS` | *Pending upload* |
| **Day 06** | AI Workflow | JSON Guardrails (Schema Lock + Pydantic + 2x Bounded Retry) | [`workflows/day-06-json-guardrails/`](./workflows/day-06-json-guardrails/) | `JSONFIX` | *Pending upload* |

---

*Built for engineers & AI workflow builders who prefer real architectures over hype.*
