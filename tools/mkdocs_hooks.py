"""MkDocs hooks: give the theme each section's header name from tools/apps.json,
so the names live in one place (the label check reads the same file)."""
import json
from pathlib import Path

APPS = Path(__file__).resolve().parent / "apps.json"


def on_config(config, **kwargs):
    apps = json.loads(APPS.read_text(encoding="utf-8"))
    config.extra["sections"] = {k: v["header"] for k, v in apps.items() if not k.startswith("_")}
    return config
