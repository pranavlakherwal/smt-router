"""The files that ship: the table is whole, the matrix recounts to it, and the commands run."""

import json

from conftest import make_table, row

import router.config as config
from router.__main__ import main
from router.measured import MeasuredTable


def test_every_entry_answered_every_task_of_every_kind():
    t = MeasuredTable()
    assert len(t.kinds) == 4 and t.entries
    for name, e in t.entries.items():
        assert set(e["kinds"]) == set(t.kinds), name
        for kind, r in e["kinds"].items():
            assert r["n"] == 100 and 0 <= r["right"] <= 100, (name, kind)
            assert (r["fresh_n"] is None) == (r["fresh_right"] is None), (name, kind)


def unexplained(before, table):
    """What is wrong with a table that holds fewer settings than the one before it. [] when nothing is.

    A withdrawn model cannot be measured again, so a table may shrink. It may not shrink in silence:
    every setting that is missing is named under "not_measured" with a reason. A run that lost more
    than half of the settings is a broken run, whatever its reasons say."""
    missing = set(before) - set(table.entries)
    bad = sorted(n for n in missing if not str(table.not_measured.get(n) or "").strip())
    if len(missing) * 2 > len(before):
        bad.append(f"{len(missing)} of {len(before)} settings are missing")
    return bad


def test_the_table_accounts_for_every_setting_of_the_table_before_it():
    t = MeasuredTable()
    files = sorted(config.DATA_DIR.glob("outcomes_*.json"))
    settings = [list(json.loads(f.read_text())["first"]["entries"]) for f in files]
    assert set(settings[-1]) == set(t.entries)
    assert unexplained(settings[-2] if len(settings) > 1 else [], t) == []


def test_a_setting_that_goes_missing_needs_a_reason():
    before = ["a", "b", "c", "d"]
    left = {n: {"k": row(95, 0.00001)} for n in ("a", "b", "c")}
    assert unexplained(before, make_table(left)) == ["d"]
    assert unexplained(before, make_table(left, not_measured={"d": " "})) == ["d"]
    assert unexplained(before, make_table(left, not_measured={"d": "not on OpenRouter's list"})) == []


def test_a_run_that_lost_most_settings_is_refused_even_with_reasons():
    t = make_table({"a": {"k": row(95, 0.00001)}}, not_measured=dict.fromkeys("bcd", "the run stopped"))
    assert unexplained(list("abcd"), t) == ["3 of 4 settings are missing"]


def test_the_right_or_wrong_matrix_recounts_to_the_table():
    t = MeasuredTable()
    files = sorted(config.DATA_DIR.glob("outcomes_*.json"))
    assert files, "no outcomes file shipped"
    o = json.loads(files[-1].read_text())
    assert o["as_of"] == t.as_of
    for name, e in t.entries.items():
        for kind, r in e["kinds"].items():
            first = o["first"]["entries"][name][kind]
            assert (len(first), first.count("1")) == (r["n"], r["right"]), (name, kind)
            fresh = o["fresh"]["entries"].get(name, {}).get(kind, "").replace("-", "")
            assert (len(fresh), fresh.count("1")) == (r["fresh_n"] or 0, r["fresh_right"] or 0), (name, kind)


def test_the_commands_run_and_say_not_measured(capsys):
    assert main(["options"]) == 0
    assert "Maths word problems" in capsys.readouterr().out
    assert main(["options", "--kind", "coding"]) == 1
    assert "NOT MEASURED" in capsys.readouterr().out
    assert main(["table", "--kind", "exam", "--top", "3"]) == 0
    assert main(["route", "--kind", "maths", "--bar", "90", "What is 2 + 2?"]) == 0
    assert "cheapest endpoint that cleared 90" in capsys.readouterr().out
    assert main(["route", "--type", "coding", "--bar", "90", "Write a function."]) == 1
    assert main(["route", "   "]) == 2


def test_the_tables_in_the_note_and_the_readme_match_the_data():
    """The README and the newest dated note carry the tables data/ prints today. An older note is that
    month's record and keeps its own numbers, so only the newest one is held to the current data."""
    from router.report import fill

    notes = sorted((config.PROJECT_ROOT / "docs").glob("ROUTE_OPTIONS_*.md"))
    assert notes, "no dated note under docs/"
    for path in (notes[-1], config.PROJECT_ROOT / "README.md"):
        name = path.relative_to(config.PROJECT_ROOT)
        text = path.read_text()
        assert "<!-- " in text, name
        assert fill(text) == text, f"{name} is out of step with data/: run python -m router report --fill {name}"
