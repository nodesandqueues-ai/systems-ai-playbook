"""Day 06 — LLM JSON Guardrails: Schema Lock + Pydantic + 2x Bounded Retry.

Run locally (zero dependencies):
    python pydantic_retry_demo.py

Simulates:
  1) Prompt-praying crash: "Sure! Here is your JSON: ```json ..." -> JSONDecodeError
  2) Gate 1: API-level schema lock blocking prose & markdown fences
  3) Gate 2: Type validator catching "₹499" (str) != float
  4) Surgical retry loop sending ONLY the exact error line back (max 2 retries)
  5) Clean 200 OK validated output (or DLQ fallback on cap breach)
"""

from __future__ import annotations

import json
from dataclasses import dataclass


@dataclass
class Invoice:
    vendor: str
    amount: float


def validate_invoice(raw_json: str) -> tuple[Invoice | None, str | None]:
    try:
        data = json.loads(raw_json)
    except json.JSONDecodeError as exc:
        return None, f"JSONDecodeError: {exc.msg} at line {exc.lineno} col {exc.colno}"

    if not isinstance(data.get("vendor"), str) or not data["vendor"].strip():
        return None, "vendor: Input should be a non-empty string"

    amt = data.get("amount")
    if isinstance(amt, bool) or not isinstance(amt, (int, float)):
        return None, f"amount: Input should be a valid number, got {amt!r} ({type(amt).__name__})"

    return Invoice(vendor=data["vendor"], amount=float(amt)), None


def call_validated(simulated_outputs: list[str], max_retries: int = 2) -> Invoice | None:
    feedback: str | None = None
    for attempt in range(max_retries + 1):
        raw = simulated_outputs[min(attempt, len(simulated_outputs) - 1)]
        tag = "INITIAL" if attempt == 0 else f"RETRY {attempt}/{max_retries}"
        print(f"  [{tag}] Feedback sent: {feedback or '(none — schema locked)'}")
        print(f"  [{tag}] Raw LLM output: {raw}")

        invoice, err = validate_invoice(raw)
        if invoice is not None:
            print(f"  -> 200 OK VALIDATED: {invoice}")
            return invoice

        print(f"  -> CAUGHT: {err}")
        feedback = err  # Send ONLY the exact error line back, never the entire transcript!

    print("  -> HARD CAP REACHED: routing payload to DLQ for human review.")
    return None


def main() -> None:
    print("=== 1) Prompt Praying ('PLEASE ONLY JSON') ===")
    raw_bad = 'Sure! Here is your JSON:\n```json\n{"vendor": "AWS", "amount": 499}\n```'
    _, crash = validate_invoice(raw_bad)
    print(f"  Output: {raw_bad!r}")
    print(f"  CRASH -> {crash}\n")

    print("=== 2) Gate 1 (Schema Lock) + Gate 2 (Type Validator) + 2x Bounded Retry ===")
    # Attempt 0: valid JSON syntax (schema locked!), wrong type ("₹499" str)
    # Attempt 1: fixed numeric float after receiving ONLY the exact error line
    call_validated([
        '{"vendor": "AWS", "amount": "₹499"}',
        '{"vendor": "AWS", "amount": 499.0}',
    ], max_retries=2)


# --- Production Pydantic v2 + Structured Outputs Snippet ---
# from pydantic import BaseModel
# from openai import OpenAI
#
# class InvoiceModel(BaseModel):
#     vendor: str
#     amount: float
#
# client = OpenAI()
# resp = client.beta.chat.completions.parse(
#     model="gpt-4o-mini",
#     messages=[{"role": "user", "content": invoice_text}],
#     response_format=InvoiceModel,
# )
# invoice: InvoiceModel = resp.choices[0].message.parsed

if __name__ == "__main__":
    main()
