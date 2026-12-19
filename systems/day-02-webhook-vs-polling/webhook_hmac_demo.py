"""Day 02 Runnable Companion Demo — Webhook Push + HMAC-SHA256 + Async Queue (@nodesandqueues.ai).

Compares:
  1. Naive 2s Polling loop (98% empty responses wasting DB & API capacity).
  2. Production Webhook Receiver:
     - Constant-time HMAC-SHA256 signature verification (blocks spoofed payloads).
     - Timestamp replay window guard.
     - Instant enqueue + HTTP 200 OK acknowledgment (<5ms).

Run (zero external dependencies):
  python webhook_hmac_demo.py
"""

from __future__ import annotations

import hashlib
import hmac
import json
import queue
import time

WEBHOOK_SECRET = b"whsec_live_nodesandqueues_secret"
EVENT_QUEUE: queue.Queue[dict] = queue.Queue()


def simulate_polling(total_polls: int = 10, settled_on_poll: int = 10) -> None:
    empty_calls = 0
    for i in range(1, total_polls + 1):
        status = "PAID" if i == settled_on_poll else "PENDING"
        if status == "PENDING":
            empty_calls += 1
        print(f"  Poll #{i:02d} -> GET /payment/status => {status}")
    waste_pct = (empty_calls / total_polls) * 100
    print(f"  Polling Waste: {empty_calls}/{total_polls} ({waste_pct:.0f}% empty DB reads)\n")


def sign_webhook(payload_bytes: bytes, timestamp: int, secret: bytes = WEBHOOK_SECRET) -> str:
    signed_msg = f"{timestamp}.".encode("utf-8") + payload_bytes
    digest = hmac.new(secret, signed_msg, hashlib.sha256).hexdigest()
    return f"t={timestamp},v1={digest}"


def verify_and_enqueue_webhook(
    payload_bytes: bytes,
    sig_header: str,
    secret: bytes = WEBHOOK_SECRET,
    tolerance_seconds: int = 300,
) -> tuple[int, dict]:
    try:
        parts = dict(item.split("=", 1) for item in sig_header.split(","))
        ts = int(parts["t"])
        sig = parts["v1"]
    except (KeyError, ValueError):
        return 400, {"error": "Malformed signature header"}

    if abs(int(time.time()) - ts) > tolerance_seconds:
        return 401, {"error": "Timestamp outside replay window"}

    expected = hmac.new(secret, f"{ts}.".encode("utf-8") + payload_bytes, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, sig):
        return 401, {"error": "Invalid HMAC signature (spoofed webhook blocked)"}

    event = json.loads(payload_bytes.decode("utf-8"))
    EVENT_QUEUE.put(event)
    return 200, {"ack": "queued", "event_id": event["id"]}


if __name__ == "__main__":
    print("=== 1) NAIVE POLLING (Every 2s) ===")
    simulate_polling(total_polls=10, settled_on_poll=10)

    print("=== 2) PRODUCTION WEBHOOK + HMAC-SHA256 + QUEUE ===")
    payload = json.dumps({"id": "evt_pay_901", "type": "payment.succeeded", "amount_inr": 499}).encode("utf-8")
    now_ts = int(time.time())

    # Spoofed attacker call (wrong secret)
    bad_sig = sign_webhook(payload, now_ts, secret=b"attacker_wrong_secret")
    print("  Spoofed Request :", verify_and_enqueue_webhook(payload, bad_sig))

    # Genuine gateway push
    good_sig = sign_webhook(payload, now_ts)
    print("  Genuine Webhook :", verify_and_enqueue_webhook(payload, good_sig))
    print("  Worker Consumed :", EVENT_QUEUE.get_nowait())
