"""Day 05 — 10 HTTP Status Codes Cheat Sheet & Scenario Verifier (Zero Dependencies).

Run locally:
    python fastapi_status_cheatsheet.py

Stop returning HTTP 200 OK for errors. Maps the 10 production status codes
every backend & AI engineer needs to know (with FastAPI HTTPException examples).
"""

from __future__ import annotations

STATUS_CODES = [
    (200, "Server -> Client", "OK",                    "Standard success response"),
    (201, "Server -> Client", "Created",               "New DB record / invoice / user created"),
    (400, "Server -> Client", "Bad Request",           "Malformed JSON or invalid request syntax"),
    (401, "Server -> Client", "Unauthorized",          "Missing/expired token (ID card dikhao)"),
    (403, "Server -> Client", "Forbidden",             "Authenticated, but role lacks permission"),
    (404, "Server -> Client", "Not Found",             "Requested resource ID does not exist"),
    (422, "Server -> Client", "Unprocessable Entity",  "Valid JSON, failed Pydantic schema rules"),
    (429, "Server -> Client", "Too Many Requests",     "Rate limit / AI quota hit -> backoff + retry"),
    (502, "Server -> Client", "Bad Gateway",           "Upstream service / LLM returned invalid reply"),
    (504, "Server -> Client", "Gateway Timeout",       "Upstream service took too long to respond"),
]

SCENARIOS = [
    ("Valid GET /users/42", 200, False),
    ("POST /invoices created INV-409", 201, False),
    ("Broken JSON body '{vendor:'", 400, False),
    ("Expired JWT Bearer token", 401, False),
    ("Free user calling /admin/delete", 403, False),
    ("GET /invoices/99999 missing", 404, False),
    ("Pydantic expected float, got '₹499'", 422, False),
    ("OpenAI 429 quota exceeded", 429, True),
    ("Nginx got crash reply from worker", 502, True),
    ("Upstream LLM hung past 30s timeout", 504, True),
]


def main() -> None:
    print("=== 10 HTTP Status Codes Cheat Sheet (@nodesandqueues.ai) ===")
    for code, direction, name, meaning in STATUS_CODES:
        print(f"  {code}  {name:<22} | {direction} | {meaning}")

    print("\n=== Production Decision Check (Retry vs Fix Client) ===")
    for desc, code, retryable in SCENARIOS:
        action = "AUTO-RETRY + BACKOFF" if retryable else ("SUCCESS" if code < 300 else "DO NOT RETRY (FIX INPUT/AUTH)")
        print(f"  [{code}] {desc:<38} -> {action}")

    print("\nReminder: Never return HTTP 200 OK with {'error': '...'} — monitoring & alerts go blind!")


if __name__ == "__main__":
    main()
