"""Is a measured model still served? The check that keeps a withdrawn model from being named as a pick.

A measurement says what a model did on one day. It does not say that the model can still be called.
So before a pick is printed, its model is looked up on OpenRouter's public list:

  live     the list, read now. One GET, no key, no model call. `python -m router` does this.
  shipped  data/served.json, the last check we kept, with its date. The Python engine uses it, and so
           does the command line with --offline or when the list cannot be read.

A model is gone when its name is not on the list, or when the name now answers as a version that was
released after we measured it: our numbers are about the older one.
"""

import json
import re
import urllib.request
from datetime import date
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

from router.config import DATA_DIR

LIST_URL = "https://openrouter.ai/api/v1/models"
SERVED_PATH = DATA_DIR / "served.json"
# A shorter list than this is a broken answer, not a day on which most models were withdrawn.
SHORTEST_LIST = 50


def fetch_list(timeout: float = 4.0) -> List[Dict[str, Any]]:
    """OpenRouter's public model list. Raises OSError or ValueError when it cannot be read."""
    req = urllib.request.Request(LIST_URL, headers={"User-Agent": "smt-router"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        found = json.loads(r.read().decode())
    models = found.get("data") if isinstance(found, dict) else None
    if not isinstance(models, list) or len(models) < SHORTEST_LIST:
        raise ValueError("OpenRouter's answer is not a model list")
    return models


def _released(slug: str) -> Optional[str]:
    """The date a dated slug ends in, as YYYY-MM-DD. None when it carries none."""
    m = re.search(r"-(20\d{2})(\d{2})(\d{2})$", slug or "")
    return "-".join(m.groups()) if m else None


class ServedCheck:
    """One dated check: which of the measured models can still be called, and why the others cannot."""

    def __init__(self, checked: str, served: Iterable[str], gone: Dict[str, str], live: bool = False):
        self.checked = checked
        self.served = set(served)
        self.gone_why = dict(gone)
        self.live = live

    @classmethod
    def shipped(cls, path: Optional[Path] = None) -> "ServedCheck":
        path = Path(path) if path else SERVED_PATH
        if not path.exists():
            raise FileNotFoundError(f"The served check was not found at {path}. The file ships with the repository.")
        d = json.loads(path.read_text())
        return cls(d["checked"], d["served"], d["gone"])

    @classmethod
    def from_list(cls, listing: List[Dict[str, Any]], models: Dict[str, str]) -> "ServedCheck":
        """`models` maps each model to the day it was measured, as YYYY-MM-DD."""
        by_id = {m.get("id"): m for m in listing}
        served, gone = [], {}
        for model, measured_on in sorted(models.items()):
            if model not in by_id:
                gone[model] = "not on OpenRouter's list"
                continue
            slug = by_id[model].get("canonical_slug") or ""
            released = _released(slug)
            if released and released > measured_on:
                gone[model] = f"the name now answers as {slug}, released after we measured"
            else:
                served.append(model)
        return cls(date.today().isoformat(), served, gone, live=True)

    def gone(self, model: str) -> Optional[str]:
        """Why the model cannot be called as measured, or None."""
        return self.gone_why.get(model)

    def knows(self, model: str) -> bool:
        return model in self.served or model in self.gone_why

    def to_json(self) -> str:
        d = {
            "checked": self.checked,
            "source": LIST_URL,
            "served": sorted(self.served),
            "gone": dict(sorted(self.gone_why.items())),
        }
        return json.dumps(d, indent=1) + "\n"
