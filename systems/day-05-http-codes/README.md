# Day 05 — 10 HTTP Status Codes Every Backend & AI Dev Must Know

> **Pillar:** Interview • REC (`@nodesandqueues.ai`)  
> **DM Keyword:** `STATUS`  
> **Hub Link:** [nodesandqueues-ai.pages.dev/?q=STATUS](https://nodesandqueues-ai.pages.dev/?q=STATUS)

## Stop Returning `200 OK` on Errors
Returning `res.status(200).json({ error: "..." })` blinds Grafana/Datadog alerts, breaks SDK retry logic, and hides upstream outages. All status codes are `Server -> Client` HTTP responses.

| Code | Name | Meaning / Action |
| :--- | :--- | :--- |
| `200` | OK | Normal success |
| `201` | Created | New resource created |
| `400` | Bad Request | Broken syntax / malformed body |
| `401` | Unauthorized | Missing or expired auth token |
| `403` | Forbidden | Authenticated, wrong permission |
| `404` | Not Found | Missing resource |
| `422` | Unprocessable Entity | Valid JSON, Pydantic schema failed |
| `429` | Too Many Requests | Rate limit / AI quota hit (backoff!) |
| `502` | Bad Gateway | Upstream worker/LLM returned bad reply |
| `504` | Gateway Timeout | Upstream timed out |

## Run the Verifier (Zero Dependencies)
```bash
python fastapi_status_cheatsheet.py
```
