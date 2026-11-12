"""The 12 November 2026 table (four public sets with real keys) recounts from its per-task matrix.

Two worlds: the shipped matrix recounts to the shipped table; a matrix with one answer flipped does not.
Nothing here calls a model.
"""
import copy
import json

from router import config

TABLE = config.DATA_DIR / "public_sets_2026-11-12_table.json"
OUTCOMES = config.DATA_DIR / "public_sets_2026-11-12_outcomes.json"
HALVES = (("first", "right", "n"), ("fresh", "fresh_right", "fresh_n"))


def _load():
    return json.loads(TABLE.read_text()), json.loads(OUTCOMES.read_text())


def _mismatches(table: dict, outcomes: dict) -> list:
    bad = []
    for name, entry in table["entries"].items():
        for kind, r in entry["kinds"].items():
            for half, key_right, key_n in HALVES:
                if r[key_n] is None:
                    continue
                cells = outcomes["kinds"][kind][half].get(name, {})
                if len(cells) != r[key_n] or sum(cells.values()) != r[key_right]:
                    bad.append((name, kind, half, len(cells), sum(cells.values()), r[key_n], r[key_right]))
    return bad


def test_the_shipped_matrix_recounts_to_the_shipped_table():
    table, outcomes = _load()
    assert table["bars_paper"] == [80, 90, 95] and table["bars_ladder"][0] == 20
    assert len(table["entries"]) >= 60
    assert _mismatches(table, outcomes) == []


def test_one_flipped_answer_breaks_the_recount():
    table, outcomes = _load()
    flipped = copy.deepcopy(outcomes)
    kind = "ifeval_following"
    name = table["options"][kind]["80"]
    cells = flipped["kinds"][kind]["first"][name]
    tid = next(iter(cells))
    cells[tid] = 1 - cells[tid]
    bad = _mismatches(table, flipped)
    assert len(bad) == 1 and bad[0][:3] == (name, kind, "first")


def test_every_option_hit_its_bar_twice_in_the_matrix():
    table, outcomes = _load()
    named = 0
    for kind, bars in table["options"].items():
        for bar, name in bars.items():
            if name is None:
                continue
            named += 1
            for half in ("first", "fresh"):
                cells = outcomes["kinds"][kind][half][name]
                assert 100 * sum(cells.values()) / len(cells) >= int(bar) - 1, (kind, bar, name, half)
    assert named == 5
