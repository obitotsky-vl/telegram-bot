import json
from pathlib import Path

_locales: dict[str, dict] = {}

def load_locales():
    locales_dir = Path(__file__).parent
    for file in locales_dir.glob("*.json"):
        lang = file.stem
        with open(file, "r", encoding="utf-8") as f:
            _locales[lang] = json.load(f)

def get_locale(lang: str) -> dict:
    return _locales.get(lang, _locales.get("ru", {}))