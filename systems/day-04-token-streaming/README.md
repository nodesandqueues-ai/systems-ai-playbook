# Day 04 — ChatGPT Word-By-Word Streaming (HTTP SSE vs WebSockets)

> **Pillar:** Systems • Scale (`@nodesandqueues.ai`)  
> **DM Keyword:** `STREAM`  
> **Hub Link:** [nodesandqueues-ai.pages.dev/?q=STREAM](https://nodesandqueues-ai.pages.dev/?q=STREAM)

## Why Plain HTTP SSE Beats WebSockets for AI Chat
1. **1-Way Push Only:** AI chat tokens stream `Server -> Client`. You don't need stateful 2-way TCP WebSocket upgrades (`HTTP 101`).
2. **Instant TTFT:** First token renders in `~0.4s` instead of buffering the full 8-second response.
3. **Free Auto-Reconnect:** Browser-native `EventSource` automatically retries on drops (`retry: 3000`).
4. **Load Balancer Friendly:** Works cleanly behind standard HTTP/1.1 Nginx & Cloudflare LBs — just set `X-Accel-Buffering: no`.

## Run the Simulation (Zero Dependencies)
```bash
python sse_fastapi_stream.py
```
The script also includes a commented copy-paste **FastAPI `StreamingResponse`** production endpoint.
