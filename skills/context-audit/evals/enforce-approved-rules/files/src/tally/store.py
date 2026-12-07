"""Load and save expenses in a JSON file."""

from __future__ import annotations

import json
import logging
import os
import tempfile
from pathlib import Path
from typing import TypedDict

log = logging.getLogger(__name__)


class Expense(TypedDict):
    amount: float
    category: str
    date: str  # YYYY-MM-DD


def data_path() -> Path:
    return Path(os.environ.get("TALLY_FILE", Path.home() / ".tally" / "data.json"))


def load(path: Path | None = None) -> list[Expense]:
    path = path or data_path()
    if not path.exists():
        log.debug("no data file at %s", path)
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(expenses: list[Expense], path: Path | None = None) -> None:
    path = path or data_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=2)
    os.replace(tmp, path)
    log.debug("saved %d expenses to %s", len(expenses), path)
