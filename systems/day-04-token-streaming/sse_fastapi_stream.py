"""Day 04 — HTTP SSE Token Streaming Demo (Zero Dependencies + FastAPI Blueprint).

Run locally:
    python sse_fastapi_stream.py

Shows why ChatGPT renders the first word in ~0.4s via plain HTTP SSE
(Content-Type: text/event-stream) instead of buffering an 8s REST response.
"""

from __future__ import annotations

import json
import time


def mock_rest_buffered(tokens: list[str]) -> tuple[str, float]:
    t0 = time.perf_counter()
    # Wait until the entire answer finishes before emitting byte 1
    time.sleep(0.05 * len(tokens))
    return " ".join(tokens), time.perf_counter() - t0


def mock_sse_stream(tokens: list[str]):
    t0 = time.perf_counter()
    for idx, tok in enumerate(tokens):
        time.sleep(0.05)
        elapsed_ms = (time.perf_counter() - t0) * 1000
        payload = json.dumps({"tok": tok, "index": idx})
        yield f"data: {payload}\n\n", elapsed_ms


def main() -> None:
    tokens = ["Hello", "kaise", "ho?", "Plain", "HTTP", "SSE", "wins!"]

    print("=== 1) Buffered REST (User waits for full answer) ===")
    full_text, total_s = mock_rest_buffered(tokens)
    print(f"TTFT (first byte): {total_s * 1000:.0f} ms | Body: {full_text}\n")

    print("=== 2) HTTP SSE (Content-Type: text/event-stream) ===")
    for i, (frame, elapsed_ms) in enumerate(mock_sse_stream(tokens)):
        marker = " <-- FIRST WORD RENDERED!" if i == 0 else ""
        print(f"[{elapsed_ms:6.0f} ms] {frame.strip()}{marker}")

    print("\nProduction Headers Checklist:")
    print("  Content-Type: text/event-stream")
    print("  Cache-Control: no-cache")
    print("  X-Accel-Buffering: no   # disables Nginx response buffering")
    print("  retry: 3000             # built-in EventSource auto-reconnect")


# --- Production FastAPI Blueprint (requires: pip install fastapi uvicorn) ---
# from fastapi import FastAPI
# from fastapi.responses import StreamingResponse
#
# app = FastAPI()
#
# async def token_generator(prompt: str):
#     yield "retry: 3000\n\n"
#     async for chunk in call_your_llm_stream(prompt):
#         yield f"data: {json.dumps({'tok': chunk})}\n\n"
#     yield "data: [DONE]\n\n"
#
# @app.get("/chat/stream")
# async def chat_stream(prompt: str):
#     return StreamingResponse(
#         token_generator(prompt),
#         media_type="text/event-stream",
#         headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
#     )

if __name__ == "__main__":
    main()
