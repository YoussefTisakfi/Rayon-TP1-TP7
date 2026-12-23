import os

import httpx
from dotenv import load_dotenv

load_dotenv()
base = "http://127.0.0.1:" + os.getenv("API_PORT", "8000")
ui = "http://127.0.0.1:" + os.getenv("UI_PORT", "8501")


def run():
    checks = [
        httpx.get(base + "/health").json()["status"] == "ok",
        httpx.get(base + "/docs").is_success,
        httpx.get(ui + "/_stcore/health").is_success,
    ]
    for text, label in [
        ("la pompe fuit", "NEGATIVE"),
        ("le panier est solide", "POSITIVE"),
        ("zzqx", "INDETERMINE"),
    ]:
        checks.append(httpx.post(base + "/predict", json={"text": text}).json()["label"] == label)
    for body in [{}, {"text": "   "}, {"text": "a" * 2001}]:
        checks.append(httpx.post(base + "/predict", json=body).status_code == 422)
    print(checks, f"{sum(checks)}/9")
    return int(not all(checks))


if __name__ == "__main__":
    raise SystemExit(run())
