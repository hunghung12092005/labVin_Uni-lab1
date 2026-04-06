"""
Day 1 — LLM API Foundation
AICB-P1: AI Practical Competency Program, Phase 1

Instructions:
    1. Fill in every section marked with TODO.
    2. Do NOT change function signatures.
    3. Copy this file to solution/solution.py when done.
    4. Run: pytest tests/ -v
"""

import os
import time
from typing import Any, Callable

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# ---------------------------------------------------------------------------
# Estimated costs per 1K OUTPUT tokens (USD) — update if pricing changes
# ---------------------------------------------------------------------------
COST_PER_1K_OUTPUT_TOKENS = {
    "gpt-4o": 0.010,
    "gpt-4o-mini": 0.0006,
}

OPENAI_MODEL = "gpt-4o"
OPENAI_MINI_MODEL = "gpt-4o-mini"
OPENAI_APIKEY = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=OPENAI_APIKEY)


# ---------------------------------------------------------------------------
# Task 1 — Call GPT-4o
# ---------------------------------------------------------------------------
def call_openai(
    prompt: str,
    model: str = OPENAI_MODEL,
    temperature: float = 0.7,
    top_p: float = 0.9,
    max_tokens: int = 256,
) -> tuple[str, float]:
    """
    Call an OpenAI chat model and return:
        (response_text, latency_seconds)
    """
    start_time = time.perf_counter()

    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_tokens,
    )

    latency = time.perf_counter() - start_time
    response_text = response.choices[0].message.content or ""

    return response_text, latency


# ---------------------------------------------------------------------------
# Task 2 — Call GPT-4o-mini
# ---------------------------------------------------------------------------
def call_openai_mini(
    prompt: str,
    temperature: float = 0.7,
    top_p: float = 0.9,
    max_tokens: int = 256,
) -> tuple[str, float]:
    """
    Call GPT-4o-mini with the same interface as call_openai.
    """
    return call_openai(
        prompt=prompt,
        model=OPENAI_MINI_MODEL,
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_tokens,
    )


# ---------------------------------------------------------------------------
# Task 3 — Compare GPT-4o vs GPT-4o-mini
# ---------------------------------------------------------------------------
def compare_models(prompt: str) -> dict:
    """
    Call both gpt-4o and gpt-4o-mini with the same prompt and return a
    comparison dictionary.

    Args:
        prompt: The user message to send to both models.

    Returns:
        A dict with keys:
            - "gpt4o_response":      str
            - "mini_response":       str
            - "gpt4o_latency":       float
            - "mini_latency":        float
            - "gpt4o_cost_estimate": float

    Hint:
        Cost estimate = (len(response.split()) / 0.75) / 1000
                        * COST_PER_1K_OUTPUT_TOKENS["gpt-4o"]
    """
    gpt4o_text, gpt4o_latency = call_openai(prompt)
    mini_text, mini_latency = call_openai_mini(prompt)

    estimated_tokens = len(gpt4o_text.split()) / 0.75
    gpt4o_cost_estimate = (
        estimated_tokens / 1000
    ) * COST_PER_1K_OUTPUT_TOKENS["gpt-4o"]

    return {
        "gpt4o_response": gpt4o_text,
        "mini_response": mini_text,
        "gpt4o_latency": gpt4o_latency,
        "mini_latency": mini_latency,
        "gpt4o_cost_estimate": gpt4o_cost_estimate,
    }


# ---------------------------------------------------------------------------
# Task 4 — Streaming chatbot
# ---------------------------------------------------------------------------
def streaming_chatbot() -> None:
    """
    Run a simple terminal chatbot with streaming responses and conversation history.
    Type 'quit' or 'exit' to stop.
    """
    print("=== Streaming Chatbot ===")
    print("Type 'quit' or 'exit' to leave.\n")

    history: list[dict[str, str]] = []

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in {"quit", "exit"}:
            print("Goodbye!")
            break

        if not user_input:
            continue

        history.append({"role": "user", "content": user_input})

        print("Assistant: ", end="", flush=True)
        full_response = ""

        try:
            stream = client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=history,
                temperature=0.7,
                top_p=0.9,
                max_tokens=256,
                stream=True,
            )

            for chunk in stream:
                delta = chunk.choices[0].delta.content
                if delta:
                    print(delta, end="", flush=True)
                    full_response += delta

            print()
            history.append({"role": "assistant", "content": full_response})

            # Keep only the last 6 messages = 3 recent turns
            if len(history) > 6:
                history = history[-6:]

        except Exception as e:
            print(f"\nStreaming error: {e}")


# ---------------------------------------------------------------------------
# Bonus Task A — Retry with exponential backoff
# ---------------------------------------------------------------------------
def retry_with_backoff(
    fn: Callable,
    max_retries: int = 3,
    base_delay: float = 0.1,
) -> Any:
    """
    Execute fn(). If it fails, retry with exponential backoff.
    """
    last_exception = None

    for attempt in range(max_retries + 1):
        try:
            return fn()
        except Exception as e:
            last_exception = e
            if attempt == max_retries:
                break

            delay = base_delay * (2 ** attempt)
            time.sleep(delay)

    raise last_exception


# ---------------------------------------------------------------------------
# Bonus Task B — Batch compare
# ---------------------------------------------------------------------------
def batch_compare(prompts: list[str]) -> list[dict]:
    """
    Run compare_models on each prompt in the list and return all results.
    """
    results = []

    for prompt in prompts:
        comparison = compare_models(prompt)
        comparison["prompt"] = prompt
        results.append(comparison)

    return results


# ---------------------------------------------------------------------------
# Bonus Task C — Format comparison table
# ---------------------------------------------------------------------------
def format_comparison_table(results: list[dict]) -> str:
    """
    Format comparison results as a simple readable text table.
    """
    if not results:
        return "No results to display."

    def truncate(text: str, width: int) -> str:
        text = str(text).replace("\n", " ").strip()
        if len(text) <= width:
            return text
        return text[: width - 3] + "..."

    prompt_width = 32
    resp_width = 32
    lat_width = 10
    cost_width = 12

    header = (
        f"{'Prompt':<{prompt_width}} | "
        f"{'GPT-4o Response':<{resp_width}} | "
        f"{'Mini Response':<{resp_width}} | "
        f"{'4o Latency':<{lat_width}} | "
        f"{'Mini Latency':<{lat_width}} | "
        f"{'4o Cost':<{cost_width}}"
    )

    separator = "-" * len(header)
    rows = [header, separator]

    for item in results:
        row = (
            f"{truncate(item.get('prompt', ''), prompt_width):<{prompt_width}} | "
            f"{truncate(item.get('gpt4o_response', ''), resp_width):<{resp_width}} | "
            f"{truncate(item.get('mini_response', ''), resp_width):<{resp_width}} | "
            f"{item.get('gpt4o_latency', 0.0):<{lat_width}.4f} | "
            f"{item.get('mini_latency', 0.0):<{lat_width}.4f} | "
            f"{item.get('gpt4o_cost_estimate', 0.0):<{cost_width}.6f}"
        )
        rows.append(row)

    return "\n".join(rows)


# ---------------------------------------------------------------------------
# Entry point for manual testing
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    test_prompt = "Explain the difference between temperature and top_p in one sentence."

    print("=== Comparing models ===")
    comparison = compare_models(test_prompt)
    for key, value in comparison.items():
        print(f"{key}: {value}")

    print("\n=== Batch comparison table ===")
    prompts = [
        "Explain what an API is in one sentence.",
        "What is the difference between AI and ML?",
    ]
    table = format_comparison_table(batch_compare(prompts))
    print(table)

    print("\n=== Starting chatbot (type 'quit' to exit) ===")
    streaming_chatbot()