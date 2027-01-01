import datetime
import json
from pathlib import Path

import requests


def fetch_models(limit):
    params = {"sort": "downloads", "limit": limit}

    res = requests.get("https://huggingface.co/api/modelsss", params=params, timeout=10)
    res.raise_for_status()
    return res.json()


def save_raw(models):
    folder = Path("data") / "raw"
    folder.mkdir(parents=True, exist_ok=True)

    today = datetime.date.today().isoformat()

    path = folder / f"{today}.json"

    with open(path, "w", encoding="utf-8") as f:
        json.dump(models, f, ensure_ascii=False, indent=4)

    return path


if __name__ == "__main__":
    response = fetch_models(100)

    print("Total:", len(response), response[0]["id"])

    print(save_raw(response))
