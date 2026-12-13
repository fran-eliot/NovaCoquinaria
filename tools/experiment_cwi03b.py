"""Genera un contraste local autocontenido, sin servicios ni persistencia."""
import argparse
import json
from pathlib import Path
from experiment_cwi02 import BASE, SOURCES, catalog, propose

TEMPLATE = Path(__file__).with_name("templates") / "cwi03b.html"


def fixture(sources):
    if len(sources) != 6:
        raise ValueError("Fuentes CWI no verificadas")
    cases = []
    for case, recipes in [("T01", ["REC-0157", "REC-0178"]), ("T02", ["REC-0157", "REC-0157"])]:
        plan = [dict(id=entry, recipe=recipe, factor="1", commit=BASE, path=SOURCES[recipe][0])
                for entry, recipe in zip(("a", "b"), recipes)]
        rows = [dict(entry=e["id"], **row) for e in plan for (rid, _), row in sources.items()
                if rid == e["recipe"]]
        for row in rows:
            row["key"] = f'{row["entry"]}:{row["position"]}'
        selected = [r for r in rows if r["identity_candidate"] == "ajo"]
        selections = [dict(entry=r["entry"], position=r["position"]) for r in selected]
        group = dict(members=[[r["entry"], r["position"]] for r in selected], lots=["L"],
                     confirmed=True, identity="ajo", unit="dientes", state="ingrediente_preparacion",
                     inventory_complete=True)
        lots = [dict(id="L", identity="ajo", quantity="1", unit="dientes",
                     state="ingrediente_preparacion", confirmed=True)]
        result = propose(plan, selections, [group], lots, sources, "synthetic-cwi03b")["groups"][0]
        if (result["requirement"], result["balance"]) != ("4", "3"):
            raise ValueError("Resultado inesperado")
        cases.append(dict(id=case, plan=plan, rows=rows, lot=lots[0],
                          oracle=result, keys=[r["key"] for r in selected]))
    return cases


def render(sources):
    data = json.dumps(fixture(sources), ensure_ascii=False).replace("<", "\\u003c")
    return TEMPLATE.read_text(encoding="utf-8").replace("__CASE_DATA__", data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.write_text(render(catalog()), encoding="utf-8")


if __name__ == "__main__":
    main()
