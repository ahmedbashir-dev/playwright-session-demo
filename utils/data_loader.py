import json
from pathlib import Path


def load_json_data(file_name: str) -> dict:
    data_path = Path(__file__).resolve().parent.parent / "data" / file_name
    with open(data_path, "r", encoding="utf-8") as file:
        return json.load(file)