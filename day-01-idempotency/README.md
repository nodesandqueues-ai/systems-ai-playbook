# Day 01 — Slow 4G, 3 Clicks, 1 Payment (Idempotency Keys + Redis Lock)

> **Pillar:** Systems • Scale (`@nodesandqueues.ai`)  
> **DM Keyword:** `IDEM`  
> **Hub Link:** [nodesandqueues-ai.pages.dev/?q=IDEM](https://nodesandqueues-ai.pages.dev/?q=IDEM)

## Why Slow 4G Causes Double Charges
When a user taps **Pay** on an unstable mobile network, the client may time out waiting for the response and automatically (or manually) retry `POST /pay` three times. Without idempotency, the backend treats every retry as a brand-new order and debits the customer 3x (`₹300` instead of `₹100`).

## How Production Payment APIs Prevent It
1. **Unique `Idempotency-Key` Header:** The client generates one UUID per checkout intent and reuses it across retries.
2. **Atomic Lock (`Redis SETNX` + TTL):** The first request acquires `lock:<key>`, executes the charge once, and stores the serialized `200 OK` receipt.
3. **Cached Replay on Retries:** Retries 2 and 3 match the stored key in Redis and return the exact cached `200 OK` receipt without touching the payment ledger again.

## Run the Simulation (Zero Dependencies)
```bash
python idempotency_sim.py
```
