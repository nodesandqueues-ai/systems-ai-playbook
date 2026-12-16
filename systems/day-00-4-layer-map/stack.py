"""Day 00 Runnable Companion Demo — The 4-Layer Production Architecture (@nodesandqueues.ai).

Demonstrates in ~50 lines of zero-dependency Python how real systems filter, queue,
structure, and guard requests bottom-up instead of letting raw AI prompts crash prod.
Run: python stack.py
"""

from __future__ import annotations

import json
import time
from dataclasses import dataclass, field


@dataclass
class EdgeGateway:
    rate_limit: int = 5
    _counts: dict[str, int] = field(default_factory=dict)

    def allow(self, tenant_id: str, token_valid: bool) -> tuple[int, str]:
        if not token_valid:
            return 401, "Unauthorized: invalid JWT"
        used = self._counts.get(tenant_id, 0) + 1
        self._counts[tenant_id] = used
        if used > self.rate_limit:
            return 429, "Too Many Requests: Token Bucket exhausted"
        return 200, "Edge check passed"


@dataclass
class AsyncBackend:
    processed_keys: dict[str, dict] = field(default_factory=dict)

    def submit_idempotent(self, idempotency_key: str, payload: dict) -> dict:
        if idempotency_key in self.processed_keys:
            return {**self.processed_keys[idempotency_key], "cached_receipt": True}
        receipt = {"cached_receipt": False, "job_id": f"job_{int(time.time())}", "payload": payload}
        self.processed_keys[idempotency_key] = receipt
        return receipt


def ai_structured_parse(raw_llm_output: str) -> dict:
    """Layer 3: Never trust raw LLM prose — enforce JSON contract."""
    cleaned = raw_llm_output.strip().removeprefix("```json").removesuffix("```").strip()
    data = json.loads(cleaned)
    assert "action" in data and isinstance(data["amount"], (int, float)), "Schema mismatch"
    return data


def guardrail_hitl_check(parsed: dict, max_auto_amount: float = 50.0) -> str:
    """Layer 4: Pause high-risk mutations & enforce budget caps."""
    if parsed["amount"] > max_auto_amount:
        return f"PAUSED FOR HUMAN APPROVAL (Slack HITL required for ${parsed['amount']})"
    return f"AUTO-EXECUTED safely (${parsed['amount']})"


if __name__ == "__main__":
    edge = EdgeGateway(rate_limit=3)
    backend = AsyncBackend()

    print("L1 Edge:", edge.allow("cust_a", token_valid=True))
    print("L2 Queue #1:", backend.submit_idempotent("idem-uuid-101", {"invoice": 42}))
    print("L2 Retry  #2:", backend.submit_idempotent("idem-uuid-101", {"invoice": 42}))

    parsed = ai_structured_parse('```json\n{"action": "refund", "amount": 250}\n```')
    print("L3 AI Schema:", parsed)
    print("L4 Guardrail:", guardrail_hitl_check(parsed))
