"""Command line for the S(M,T) router.

  python -m router options                 the three options for every measured kind of job
  python -m router options --kind maths    the three options for one kind
  python -m router route --kind maths --bar 90 "A train covers 120 km in 2 hours. Its speed?"
  python -m router route --type math "A train covers 120 km in 2 hours. Its speed?"
  python -m router table --kind science    every measured setting on one kind, cheapest first
  python -m router report                  every table of the research note, recounted from data/
  python -m router served                  which measured models OpenRouter still serves today

Kinds: maths, science, claims, exam. Nothing here calls a model. options, route and table first read
OpenRouter's public model list, so a withdrawn model is not named as a pick. With --offline, or when the
list cannot be read, they use the last check we kept, data/served.json, and print its date.
"""

import argparse
import sys
from datetime import date

from router.engine import RoutingEngine
from router.measured import PUBLIC_BARS, MeasuredTable
from router.models import Task, TaskType
from router.served import SERVED_PATH, ServedCheck, fetch_list


def _day(iso: str) -> str:
    d = date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%B %Y')}"


def _live_check() -> ServedCheck:
    """Every measured model, looked up now. Raises OSError or ValueError when the list cannot be read."""
    measured_on = {}
    for table in (MeasuredTable.public_sets(), MeasuredTable()):
        measured_on.update(dict.fromkeys(table.models, table.as_of))
    return ServedCheck.from_list(fetch_list(), measured_on)


def _table(offline: bool) -> MeasuredTable:
    """The measured table with today's check on it, or with the check we kept."""
    if not offline:
        try:
            return MeasuredTable(served=_live_check())
        except (OSError, ValueError):
            pass
    return MeasuredTable()


def _print_check(table: MeasuredTable, offline: bool, passed_over=()) -> None:
    c = table.served
    why = {table.entries[n]["model"]: table.gone(n) for n in passed_over}
    if why:
        print("\nNo longer served as we measured them:")
        for model in sorted(why):
            print(f"  {model}: {why[model]}")
    if c.live:
        print(f"\nChecked {_day(c.checked)} against OpenRouter's public list.")
    elif offline:
        print(f"\nLast checked against OpenRouter's public list on {_day(c.checked)}.")
    else:
        print(f"\nOpenRouter's list could not be read now. Last checked on {_day(c.checked)}.")


def _print_options(res) -> None:
    print(f"{res['label']}, measured {res['as_of']}")
    for o in res["options"]:
        if o["entry"]:
            print(
                f"  {o['bar']}: {o['entry']}  {o['right']} of {o['n']}, then {o['fresh_right']} of "
                f"{o['fresh_n']} on fresh tasks  ${o['usd_per_1000']:.2f} per 1,000 tasks"
            )
        else:
            print(f"  {o['bar']}: none. {o['why']}")
        print(
            f"      {o['settings_that_hit']} settings hit {o['bar']} on the first tasks; "
            f"{o['settings_retested']} of them were re-tested on fresh tasks; {o['settings_that_held']} held"
        )
        if o["passed_over"]:
            print(f"      cheaper, but no longer served: {', '.join(o['passed_over'])}")


def cmd_options(a) -> int:
    table = _table(a.offline)
    kinds = [a.kind] if a.kind else list(table.kinds)
    passed_over = set()
    for i, k in enumerate(kinds):
        res = table.options(k)
        if res is None:
            print(f"NOT MEASURED: no measured kind called {k!r}. Measured kinds: maths, science, claims, exam")
            return 1
        if i:
            print()
        _print_options(res)
        passed_over |= {n for o in res["options"] for n in o["passed_over"]}
    _print_check(table, a.offline, passed_over)
    return 0


def cmd_route(a) -> int:
    table = _table(a.offline)
    engine = RoutingEngine(measured=table)
    task = Task(query=a.query, kind=a.kind, bar=a.bar, task_type=TaskType(a.type))
    try:
        decision = engine.route(task)
    except ValueError as e:
        print(f"REFUSED: {e}")
        return 2
    print(engine.explain(decision, max_filtered=a.show_filtered))
    _print_check(table, a.offline)
    if decision.selected and not table.served.knows(decision.selected.endpoint.model_id):
        print(f"{decision.selected.endpoint.model_id} was not looked up in that check.")
    return 0 if decision.selected else 1


def cmd_table(a) -> int:
    table = _table(a.offline)
    kind = table.resolve_kind(a.kind)
    if kind is None:
        print(f"NOT MEASURED: no measured kind called {a.kind!r}. Measured kinds: maths, science, claims, exam")
        return 1
    rows = table.ranking(kind)
    print(f"{table.label(kind)}, measured {table.as_of}: {len(rows)} settings, cheapest first")
    print(f"  {'setting':52s} {'right':>9s} {'fresh':>9s} {'$ per 1,000':>12s}")
    for r in rows[: a.top] if a.top else rows:
        fresh = f"{r['fresh_right']}/{r['fresh_n']}" if r.get("fresh_n") else "-"
        print(
            f"  {r['entry']:52s} {r['right']:>5d}/{r['n']:<3d} {fresh:>9s} {r['usd_per_task'] * 1000:>12.3f}"
            + ("  gone" if table.gone(r["entry"]) else "")
        )
    _print_check(table, a.offline)
    return 0


def cmd_served(a) -> int:
    """Exit 0 when every pick we ship is still served, 1 when one is gone, 2 when the list cannot be read."""
    try:
        now = _live_check()
    except (OSError, ValueError) as e:
        print(f"CANNOT CHECK: {e}")
        return 2
    picks = {*MeasuredTable().picks(), *MeasuredTable.public_sets().picks(PUBLIC_BARS)}
    print(f"{len(now.served)} of {len(now.served) + len(now.gone_why)} measured models are served today")
    for model, why in sorted(now.gone_why.items()):
        print(f"  {'PICK GONE' if model in picks else 'gone':9s}  {model}: {why}")
    if a.write:
        SERVED_PATH.write_text(now.to_json())
        print(f"wrote {SERVED_PATH}. Next: python -m router report --fill README.md")
        return 0
    return 1 if picks & set(now.gone_why) else 0


def cmd_report(a) -> int:
    from pathlib import Path

    from router.report import fill, render

    if a.fill:
        path = Path(a.fill)
        path.write_text(fill(path.read_text()))
        print(f"filled the table blocks in {path}")
        return 0
    print(render(a.only))
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m router", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    sub = ap.add_subparsers(dest="cmd")

    o = sub.add_parser("options", help="the cheapest setting at 90, 95 and 98 right in 100")
    o.add_argument("--kind", help="maths, science, claims or exam; all four when left out")
    o.set_defaults(fn=cmd_options)

    r = sub.add_parser("route", help="route one task and explain the choice")
    r.add_argument("query")
    r.add_argument("--kind", help="maths, science, claims or exam")
    r.add_argument("--bar", type=int, help="right answers wanted out of 100, for example 90")
    r.add_argument(
        "--type", default="general", choices=[t.value for t in TaskType], help="task type, used when no kind is given"
    )
    r.add_argument("--show-filtered", type=int, default=5, help="how many filtered-out endpoints to list")
    r.set_defaults(fn=cmd_route)

    t = sub.add_parser("table", help="every measured setting on one kind, cheapest first")
    t.add_argument("--kind", required=True)
    t.add_argument("--top", type=int, default=0, help="show only the cheapest N")
    t.set_defaults(fn=cmd_table)

    s = sub.add_parser("served", help="which measured models OpenRouter still serves today")
    s.add_argument("--write", action="store_true", help="keep today's answer in data/served.json")
    s.set_defaults(fn=cmd_served)

    for x in (o, r, t):
        x.add_argument("--offline", action="store_true", help="use the check in data/served.json; read nothing online")

    p = sub.add_parser("report", help="every table of the research note, recounted from data/")
    p.add_argument("--only", choices=["t1", "t2", "t3", "t4", "t5", "t6", "t7", "t8"])
    p.add_argument("--fill", help="rewrite the marked table blocks in this Markdown file from data/")
    p.set_defaults(fn=cmd_report)

    a = ap.parse_args(argv)
    if not getattr(a, "fn", None):
        ap.print_help()
        return 2
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
