"""Every block of the README that holds a number names its source and its as-of date (NP-834).

The rule is copied from the citation gate that reads this README before it is published
(blocks split on blank lines; a '# ' line is a heading and is skipped; years and ISO dates
standing alone are dates, not claims), so the repo checks itself with no outside import.
"""
import re
from pathlib import Path

README = Path(__file__).resolve().parent.parent / "README.md"

_MONTH = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[a-z]*\.?"
AS_OF = re.compile(
    r"\bas of\s+(?:(?:\d{1,2}\s+)?" + _MONTH + r"\s+\d{4}|\d{4}-\d{2}(?:-\d{2})?|\d{4})\b", re.IGNORECASE)
SOURCE = re.compile(r"\[\d+\]|\[\^[\w-]+\]|\bsources?:\s|https?://", re.IGNORECASE)
YEAR = re.compile(r"(?<![\d.,])(?:19|20)\d{2}(?!\d|%|[.,]\d|\s?(?:percent|per cent))")
ISO = re.compile(r"\b\d{4}-\d{2}(?:-\d{2})?\b")


def blocks(text):
    out, buf, start = [], [], 1
    for i, line in enumerate(text.splitlines() + [""], start=1):
        s = line.strip()
        if not s or re.match(r"^#{1,6}\s+", s):
            if buf:
                out.append((start, " ".join(buf)))
                buf = []
            continue
        if not buf:
            start = i
        buf.append(s)
    return out


def has_number(text):
    for rx in (AS_OF, SOURCE, ISO, YEAR):
        text = rx.sub(" ", text)
    return bool(re.search(r"\d", text))


def findings(text):
    out = []
    for line, block in blocks(text):
        if not has_number(block):
            continue
        if not SOURCE.search(block):
            out.append(f"line {line}: a number with no source marker")
        if not AS_OF.search(block):
            out.append(f"line {line}: a number with no as-of date")
    return out


def test_every_number_in_the_readme_has_a_source_and_a_date():
    found = findings(README.read_text())
    assert not found, "\n".join(found)


def test_the_rule_catches_a_bare_number_and_passes_a_sourced_one():
    assert findings("We measured 66 settings.") == [
        "line 1: a number with no source marker", "line 1: a number with no as-of date"]
    assert findings("We measured 66 settings. Source: data/x.json, as of 6 November 2026.") == []
    assert findings("Written in 2026.") == []
    assert len(findings("Source: data/x.json. We measured 66 settings.")) == 1
