"""MkDocs hooks: give the theme each section's header name from tools/apps.json,
and the folders of the non-default languages (the header drops that folder to
find the section), so both live in one place (tools/siteshape.py)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import siteshape  # noqa: E402


def on_config(config, **kwargs):
    config.extra.sections = {k: v["header"] for k, v in siteshape.apps().items()}
    config.extra.language_folders = [lang.code for lang in siteshape.languages() if not lang.default]
    return config
