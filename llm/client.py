import os
from time import perf_counter

from dotenv import load_dotenv

load_dotenv()


def chat(system, user, structured=False):
    import httpx

    payload = {
        "model": os.getenv("LLM_MODEL", "qwen2.5:3b"),
        "temperature": float(os.getenv("LLM_TEMPERATURE", "0")),
        "max_tokens": int(os.getenv("LLM_MAX_TOKENS", "512")),
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
    }
    if structured:
        payload["response_format"] = {"type": "json_object"}
    start = perf_counter()
    r = httpx.post(
        os.getenv("LLM_BASE_URL", "http://localhost:11434/v1").rstrip("/") + "/chat/completions",
        json=payload,
        headers={"Authorization": "Bearer " + os.getenv("LLM_API_KEY", "ollama")},
        timeout=float(os.getenv("LLM_TIMEOUT", "120")),
    )
    r.raise_for_status()
    data = r.json()
    return (
        data["choices"][0]["message"]["content"],
        data.get("usage", {}),
        round(perf_counter() - start, 3),
    )
