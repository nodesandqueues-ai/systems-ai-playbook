"""Day 01 Runnable Companion Demo — Payment Idempotency Key + Redis Lock (@nodesandqueues.ai).

Simulates a slow 4G mobile checkout retrying POST /pay 3 times:
  1. Naive handler: charges Rs. 100 three times (Rs. 300 double-debit bug).
  2. Idempotent handler: acquires an atomic SETNX lock, charges Rs. 100 once,
     persists the 200 OK receipt, and serves identical cached receipts on retries.

Run (zero external dependencies):
  python idempotency_sim.py
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field


@dataclass
class BankLedger:
    balance_inr: int = 1000
    debits: list[dict] = field(default_factory=list)

    def charge(self, order_id: str, amount_inr: int) -> dict:
        self.balance_inr -= amount_inr
        tx = {
            "tx_id": f"tx_{uuid.uuid4().hex[:8]}",
            "order_id": order_id,
            "debited_inr": amount_inr,
            "remaining_balance_inr": self.balance_inr,
        }
        self.debits.append(tx)
        return tx


@dataclass
class InMemoryRedisLockStore:
    """Mimics Redis SETNX + TTL + receipt cache."""

    _locks: dict[str, float] = field(default_factory=dict)
    _receipts: dict[str, tuple[int, dict, float]] = field(default_factory=dict)

    def setnx(self, key: str, ttl_seconds: float = 300.0) -> bool:
        now = time.monotonic()
        exp = self._locks.get(key)
        if exp is not None and exp > now:
            return False
        self._locks[key] = now + ttl_seconds
        return True

    def get_receipt(self, key: str) -> tuple[int, dict] | None:
        item = self._receipts.get(key)
        if not item:
            return None
        status, body, exp = item
        if time.monotonic() > exp:
            del self._receipts[key]
            return None
        return status, body

    def save_receipt(self, key: str, status: int, body: dict, ttl_seconds: float = 86400.0) -> None:
        self._receipts[key] = (status, body, time.monotonic() + ttl_seconds)


def naive_checkout(ledger: BankLedger, order_id: str, amount_inr: int) -> tuple[int, dict]:
    tx = ledger.charge(order_id, amount_inr)
    return 200, {"status": "CHARGED", **tx}


def idempotent_checkout(
    ledger: BankLedger,
    redis: InMemoryRedisLockStore,
    idempotency_key: str,
    order_id: str,
    amount_inr: int,
) -> tuple[int, dict]:
    cached = redis.get_receipt(idempotency_key)
    if cached is not None:
        status, body = cached
        return status, {**body, "idempotent_replay": True}

    lock_key = f"lock:{idempotency_key}"
    if not redis.setnx(lock_key, ttl_seconds=30.0):
        # Concurrent duplicate still in-flight
        return 409, {"error": "Request already in progress, retry shortly"}

    tx = ledger.charge(order_id, amount_inr)
    receipt = {"status": "CHARGED", "idempotent_replay": False, **tx}
    redis.save_receipt(idempotency_key, 200, receipt)
    return 200, receipt


if __name__ == "__main__":
    print("=== 1) WITHOUT IDEMPOTENCY (Slow 4G 3x Retries) ===")
    naive_ledger = BankLedger(balance_inr=1000)
    for attempt in range(1, 4):
        status, resp = naive_checkout(naive_ledger, order_id="ord_401", amount_inr=100)
        print(f"  Attempt #{attempt} -> HTTP {status} | {resp}")
    print(f"  Total debited: Rs. {1000 - naive_ledger.balance_inr} (BUG: charged 3x!)\n")

    print("=== 2) WITH IDEMPOTENCY-KEY + REDIS SETNX LOCK ===")
    safe_ledger = BankLedger(balance_inr=1000)
    redis = InMemoryRedisLockStore()
    client_idem_key = f"idem_{uuid.uuid4().hex[:10]}"

    for attempt in range(1, 4):
        status, resp = idempotent_checkout(
            safe_ledger,
            redis,
            idempotency_key=client_idem_key,
            order_id="ord_401",
            amount_inr=100,
        )
        tag = "CACHED 200 OK" if resp.get("idempotent_replay") else "FRESH CHARGE"
        print(f"  Attempt #{attempt} [{client_idem_key}] -> HTTP {status} ({tag}) | tx={resp['tx_id']}")
    print(f"  Total debited: Rs. {1000 - safe_ledger.balance_inr} (SAFE: charged 1x only!)")
