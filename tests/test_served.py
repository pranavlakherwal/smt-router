"""A withdrawn model is never named as a pick: not by the table, not by the engine, not on the front page."""

import json
import re

import pytest
from conftest import make_table, row

import router.__main__ as cli
import router.config as config
import router.served as served
from router.engine import RoutingEngine
from router.measured import PUBLIC_BARS, MeasuredTable
from router.models import Task, TaskType
from router.registry import EndpointRegistry
from router.report import fill
from router.served import ServedCheck

WHY = "not on OpenRouter's list"
README = (config.PROJECT_ROOT / "README.md").read_text()


def world(gone=()):
    rows = {
        "cheap": {"gsm8k_math": row(91, 0.00001, fresh_right=90)},
        "mid": {"gsm8k_math": row(96, 0.00002, fresh_right=95)},
        "dear": {"gsm8k_math": row(99, 0.00009, fresh_right=96)},
    }
    check = ServedCheck("2000-01-02", [n for n in rows if n not in gone], dict.fromkeys(gone, WHY))
    return make_table(rows, served=check)


def option(table, bar):
    return next(o for o in table.options("maths")["options"] if o["bar"] == bar)


def listing(*models, pad=served.SHORTEST_LIST):
    """A made-up answer in the shape of OpenRouter's list: (id, canonical slug) pairs among other models."""
    rows = [{"id": i, "canonical_slug": slug} for i, slug in models]
    return rows + [{"id": f"other/model-{n}", "canonical_slug": f"other/model-{n}"} for n in range(pad)]


# ----- the options and the engine -----


def test_a_gone_model_is_passed_over_and_named():
    assert option(world(), 90)["entry"] == "cheap" and option(world(), 90)["passed_over"] == {}
    o = option(world(gone=["cheap"]), 90)
    assert o["entry"] == "mid" and o["passed_over"] == {"cheap": WHY}


def test_a_gone_model_dearer_than_the_pick_changes_nothing():
    o = option(world(gone=["dear"]), 90)
    assert o["entry"] == "cheap" and o["passed_over"] == {}


def test_when_every_model_that_held_is_gone_there_is_no_option_and_it_says_so(no_state):
    t = world(gone=["mid", "dear"])
    o = option(t, 95)
    assert o["entry"] is None and "gone" in o["why"] and set(o["passed_over"]) == {"mid", "dear"}
    d = RoutingEngine(registry=EndpointRegistry(measured=t), measured=t).route(Task(query="2+2?", kind="maths", bar=95))
    assert d.selected is None and "gone" in d.reason


def test_the_engine_never_selects_a_gone_model_with_or_without_a_bar(no_state):
    t = world(gone=["cheap", "dear"])
    e = RoutingEngine(registry=EndpointRegistry(measured=t), measured=t)
    for task in (Task(query="2+2?", kind="maths", bar=90), Task(query="2+2?", task_type=TaskType.MATH)):
        d = e.route(task)
        assert d.selected.endpoint.id == "mid"
        assert f"cheap: {WHY}" in e.explain(d)


def test_the_record_of_the_day_passes_nothing_over():
    assert option(world(gone=["cheap"]).as_measured(), 90)["entry"] == "cheap"


# ----- reading the list -----


def test_a_model_is_gone_when_its_name_is_not_on_the_list():
    c = ServedCheck.from_list(listing(("a/one", "a/one")), {"a/one": "2026-11-06", "a/two": "2026-11-06"})
    assert c.gone("a/one") is None and c.gone("a/two") == WHY and c.live


def test_a_model_is_gone_when_its_name_answers_as_a_newer_version():
    def check(slug):
        return ServedCheck.from_list(listing(("a/one", slug)), {"a/one": "2026-11-06"}).gone("a/one")

    assert check("a/one-20260922") is None  # released before we measured it
    assert check("a/one-20261106") is None  # the same day
    assert "a/one-20261125" in check("a/one-20261125")
    assert check("a/one-2512") is None  # a name that ends in digits, not a date


def test_a_broken_or_short_answer_is_an_error_and_not_an_empty_shop(monkeypatch):
    class Answer:
        def __init__(self, body):
            self.body = body

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def read(self):
            return json.dumps(self.body).encode()

    for body in ({"data": []}, {"data": listing(pad=3)}, {"error": "x"}, []):
        monkeypatch.setattr("urllib.request.urlopen", lambda *a, _b=body, **k: Answer(_b))
        with pytest.raises(ValueError):
            served.fetch_list()
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **k: Answer({"data": listing()}))
    assert len(served.fetch_list()) == served.SHORTEST_LIST


# ----- the command line -----


def everything_but(*gone):
    models = {*MeasuredTable.public_sets().models, *MeasuredTable().models}
    return listing(*[(m, m) for m in models if m not in gone])


def test_a_pick_withdrawn_today_is_replaced_in_the_answer(monkeypatch, capsys):
    shipped = option(MeasuredTable(), 90)
    monkeypatch.setattr(cli, "fetch_list", lambda: everything_but(shipped["model"], *MeasuredTable().served.gone_why))
    assert cli.main(["options", "--kind", "maths"]) == 0
    out = capsys.readouterr().out
    assert f"90: {shipped['entry']}" not in out and f"{shipped['model']}: {WHY}" in out
    assert "against OpenRouter's public list." in out


def test_offline_and_an_unreadable_list_both_fall_back_to_the_dated_check(capsys):
    assert cli.main(["options", "--kind", "maths", "--offline"]) == 0
    offline = capsys.readouterr().out
    assert cli.main(["options", "--kind", "maths"]) == 0
    unreadable = capsys.readouterr().out
    assert "Last checked against" in offline and "could not be read now" in unreadable
    assert offline.splitlines()[:-1] == unreadable.splitlines()[:-1]


def test_served_exits_1_when_a_shipped_pick_is_gone_and_2_when_it_cannot_tell(monkeypatch, capsys):
    assert cli.main(["served"]) == 2
    monkeypatch.setattr(cli, "fetch_list", lambda: everything_but())
    assert cli.main(["served"]) == 0
    monkeypatch.setattr(cli, "fetch_list", lambda: everything_but("openai/gpt-6-luna"))
    assert cli.main(["served"]) == 1
    assert "PICK GONE  openai/gpt-6-luna" in capsys.readouterr().out


def test_served_write_keeps_a_check_the_table_can_read_back(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(cli, "fetch_list", lambda: everything_but("openai/gpt-6-luna"))
    monkeypatch.setattr(cli, "SERVED_PATH", tmp_path / "served.json")
    assert cli.main(["served", "--write"]) == 0
    back = ServedCheck.shipped(tmp_path / "served.json")
    assert back.gone("openai/gpt-6-luna") == WHY and back.knows("meta-llama/llama-4-scout")


# ----- what ships -----


def test_every_option_we_ship_was_looked_up_and_is_served():
    t, public = MeasuredTable(), MeasuredTable.public_sets()
    picks = t.picks() + public.picks(PUBLIC_BARS)
    assert t.picks() and set(picks) <= t.served.served
    assert t.served.checked >= t.as_of, "the check is older than the table: run python -m router served --write"


def named_as_picks(text):
    """Every model the README's option tables and its one-minute demo name."""
    tables = [x for x in text.splitlines() if x.startswith("| ") and re.search(r"`[\w.-]+/[\w.@-]+`, \$", x)]
    names = re.findall(r"`([\w.-]+/[\w.@-]+)`, \$", "\n".join(tables))
    names += re.findall(r"^  \d\d: ([\w.-]+/[\w.@-]+)  \d", text, flags=re.M)
    return {n.split("@")[0] for n in names}


def test_the_front_page_names_no_model_that_is_gone():
    check = ServedCheck.shipped()
    names = named_as_picks(README)
    assert len(names) >= 4 and names <= check.served, sorted(names - check.served)


def test_that_rule_catches_a_gone_model_in_a_table_and_in_the_demo():
    assert named_as_picks("| Maths | `a/gone@think-off`, $0.008 | none |") == {"a/gone"}
    assert named_as_picks("  90: a/gone  91 of 100, then 90 of 100") == {"a/gone"}


def test_the_one_minute_demo_shows_what_the_command_prints(capsys):
    assert cli.main(["options", "--kind", "maths", "--offline"]) == 0
    printed = re.findall(r"^  \d\d: .*$", capsys.readouterr().out, flags=re.M)
    assert len(printed) == 3 and all(line in README for line in printed)


def test_the_front_page_counts_the_settings_in_the_table():
    t = MeasuredTable()
    assert f"{len(t.models)} models in {len(t.entries)} settings answered" in README


def test_the_public_sets_follow_the_same_rule():
    public = MeasuredTable.public_sets()
    shipped = json.loads((config.DATA_DIR / f"public_sets_{public.as_of}_table.json").read_text())["options"]
    then = public.as_measured()
    for kind in then.kinds:
        named = {str(o["bar"]): o["entry"] for o in then.options(kind, PUBLIC_BARS)["options"]}
        assert named == shipped[kind], kind
    gone = MeasuredTable.public_sets(ServedCheck("2000-01-02", [], {"amazon/nova-micro-v1": WHY}))
    o = gone.options("ifeval_following", PUBLIC_BARS)["options"][0]
    assert o["entry"] != "amazon/nova-micro-v1" and "amazon/nova-micro-v1" in o["passed_over"]


def test_the_dated_note_keeps_the_record_and_the_front_page_moves_on():
    t = MeasuredTable()
    note = fill("<!-- t1 --><!-- /t1 -->", t)
    page = fill("<!-- options --><!-- /options -->\n<!-- served --><!-- /served -->", t)
    gone = next(iter(t.served.gone_why))
    assert note == fill("<!-- t1 --><!-- /t1 -->", t.as_measured())
    assert f"`{gone}" not in page.split("Looked up")[0]
