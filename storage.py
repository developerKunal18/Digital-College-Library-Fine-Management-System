import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

DATA_DIR.mkdir(exist_ok=True)


def load_data(filename):
    path = DATA_DIR / filename

    if not path.exists():
        return []

    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError(f"{filename} must contain a JSON list.")

        return data

    except json.JSONDecodeError as error:
        raise ValueError(f"Invalid JSON in {filename}: {error}")


def save_data(filename, data):
    path = DATA_DIR / filename
    temp_path = path.with_suffix(".tmp")

    with temp_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    temp_path.replace(path)st
