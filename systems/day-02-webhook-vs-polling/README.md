# Day 02 — Webhook vs Polling (Senior Backend Interview Trap)

> **Pillar:** Interview • REC (`@nodesandqueues.ai`)  
> **DM Keyword:** `WEBHOOK`  
> **Hub Link:** [nodesandqueues-ai.pages.dev/?q=WEBHOOK](https://nodesandqueues-ai.pages.dev/?q=WEBHOOK)

## Why Polling Fails in Senior Interviews
Polling a payment endpoint every 2 seconds means **~98% of calls return `PENDING`**, hammering your API servers, network sockets, and database connection pool for zero useful work.

## The Senior Production Answer
1. **Event-Driven Push (Webhooks):** Let the payment gateway `POST` to your `/webhooks/payment` endpoint only when the state changes.
2. **Verify `HMAC-SHA256` + Replay Window:** Validate the `t=<ts>,v1=<sig>` header using `hmac.compare_digest` before trusting the payload.
3. **Enqueue & Return `200 OK` Immediately:** Push the verified event to an async queue (Redis/SQS/Kafka) and acknowledge within milliseconds so the gateway never times out or retries unnecessarily.

## Run the Demo (Zero Dependencies)
```bash
python webhook_hmac_demo.py
```
