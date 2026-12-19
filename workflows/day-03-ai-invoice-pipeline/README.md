# Day 03 — AI Invoice → CRM Pipeline (4 Production Nodes)

> **Pillar:** AI Workflow • JSON (`@nodesandqueues.ai`)  
> **DM Keyword:** `INVOICE`  
> **Hub Link:** [nodesandqueues-ai.pages.dev/?q=INVOICE](https://nodesandqueues-ai.pages.dev/?q=INVOICE)

## 4 Production Nodes Clients Actually Pay For
1. **Webhook (`POST /webhook/invoice-pdf`)** — Catches emailed/uploaded PDFs instantly.
2. **Strict Schema Extractor (`schema.json`)** — Forces structured JSON (`invoice_no`, `vendor`, `subtotal`, `tax`, `total`, `confidence`) instead of fragile free-form text.
3. **Duplicate Guard** — Drops re-sent `invoice_no` payloads so accounting never gets double entries. *(In high-scale prod, replace workflow static data with Redis/Postgres unique constraint.)*
4. **Slack HITL Gate (`confidence < 0.85`)** — Low-confidence parses route to `#invoice-approvals` for human review; high-confidence parses upsert cleanly into your CRM.

## How to Import Into n8n
1. Open n8n → **Workflows** → **Import from File**.
2. Select [`invoice_workflow.json`](./invoice_workflow.json).
3. Attach your OpenAI, Slack, and CRM credentials (plus a PDF-text extraction node ahead of Node 2 for scanned files).
