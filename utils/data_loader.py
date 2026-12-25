import json
from pathlib import Path


# Reusable helper: data/ folder ke andar se koi bhi JSON file load karta hai
def load_json(file_name: str):
    file_path = Path("data") / file_name
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)