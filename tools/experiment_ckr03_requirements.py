"""CKR-03: explicación de anotaciones revisadas, no reconocimiento automático."""
import argparse
from copy import deepcopy
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import posixpath

from common import ROOT_DIR
from extract_recipe_metadata import build_projection, serialize, snapshot_bytes
from experiment_culinary_requirements import represent, require
import yaml

FIXTURE = ROOT_DIR / "tools/fixtures/ckr03_reviewed.json"
EXPECTED = ROOT_DIR / "tools/fixtures/ckr03_expectations.json"


def explain(projection, fixture, read_source):
    """Return only reviewed assertions and opaque source occurrences."""
    before = serialize(projection)
    results = represent(projection, fixture, read_source)
    annotations = {c["id"]: c for c in fixture["cases"]}
    records = {r["id"]: r for r in projection["recipes"]}
    output = []
    for record in results:
        rid = record["recipe_id"]
        if not any("id" in root for root in record["roots"]):
            continue
        source = record["source"]
        assertions, opaque = [], []
        for root in record["roots"]:
            positions = root["positions"]
            entries = [record["occurrences"][p] for p in positions]
            if "id" not in root:
                opaque.extend({"position": p, "raw": e["raw"],
                               "reason": "sin revisión semántica"} for p, e in zip(positions, entries))
                continue
            annotation = annotations[root["id"]]
            require(set(annotation) <= {"id", "recipe_id", "path", "positions", "evidence", "tree", "reference", "allocation", "adjustment_line"}, "Unknown annotation field")
            evidence = {e["line"]: e["text"] for e in root["evidence"]}
            tree = root["tree"]
            # Keep raw quantities and the original identity resolution; no invented IDs.
            quantities = [{ "position": p, "quantity": deepcopy(e["quantity"]),
                            "resolution": e["resolution"], "ingredient_id": e["ingredient_id"]}
                          for p, e in zip(positions, entries)]
            def emit(kind, text, **fields):
                assertions.append({"key": f"{root['id']}:{kind}", "kind": kind, "text": text,
                                   "positions": positions, "evidence": deepcopy(root["evidence"]), **fields})
            def label(node):
                if "children" not in node:
                    return node["label"]
                joiner = {"any": " o ", "choice":" / ", "all":" y "}[node["type"]]
                return "(" + joiner.join(label(c) for c in node["children"]) + ")"
            name = label(tree)
            presence = tree["presence"]
            qualifier = ", ".join(tree.get("qualifiers", []))
            if qualifier:
                name += " (" + qualifier + ")"
            # The raw ingredient lines retain range, units, optionality and any unparsed detail.
            literal = " | ".join(e["raw"] for e in entries)
            description = {"required":"Requisito", "optional":"Opcional",
                           "unknown":"Presencia no determinada", "conditional":"Condicionado"}[presence]
            if tree["type"] == "choice":
                description = "A elegir; cardinalidad y presencia no determinadas"
            emit("requirement", f"{description}: {name}. Fuente: {literal}",
                 tree=deepcopy(tree), quantities=quantities)
            for i, condition in enumerate(tree.get("conditions", [])):
                require(any(condition["text"] in line for line in evidence.values()), "Condition evidence mismatch")
                scope = {"preparation":"Preparación", "adjustment":"Ajuste", "presence":"Presencia", "unknown":"Alcance desconocido"}[condition["scope"]]
                emit(f"condition-{i}", f"{scope}: {condition['text']} (no evaluada)",
                     condition=deepcopy(condition), evaluated=False)
            if "reference" in annotation:
                ref = annotation["reference"]
                require(ref["line"] in evidence, "Reference evidence missing")
                # A relative Markdown reference must resolve to the declared path.
                targets = re.findall(r"\]\(([^)]+)\)", evidence[ref["line"]])
                require(any(posixpath.normpath(posixpath.join(posixpath.dirname(source["path"]), t)) == ref["path"]
                            for t in targets), "Reference target mismatch")
                raw = read_source(ref["path"])
                header = raw.decode("utf-8-sig").split("---", 2)[1]
                meta = yaml.safe_load(header)
                require(meta.get("id") == ref["id"] and meta.get("tipo") == "plantilla", "Reference identity mismatch")
                emit("reference", f"Referencia a {ref['id']}; no añade ingredientes ni dosis.",
                     target={**ref, "sha256": hashlib.sha256(raw).hexdigest()}, expanded=False)
            if "allocation" in annotation:
                a = annotation["allocation"]
                if a["kind"] == "unknown_parts":
                    require(set(a) == {"kind", "lines"} and len(set(a["lines"])) >= 2
                            and all(n in evidence for n in a["lines"]), "Missing allocation evidence")
                    emit("allocation", "Distribución indicada; cantidades parciales no determinadas.",
                         allocation={"kind":"unknown_parts", "lines":a["lines"], "parts":None})
                else:
                    require(a["kind"] == "total_parts" and set(a) == {"kind", "total_line", "parts"}
                            and len(entries) == 1, "Invalid allocation")
                    q = entries[0]["quantity"]
                    require(q["status"] == "exact" and not q["approximate"] and q["min"] == q["max"]
                            and a["total_line"] == entries[0]["source_location"]["start_line"]
                            and a["total_line"] in evidence and "total" in evidence[a["total_line"]].lower(),
                            "No explicit exact total")
                    require(len(a["parts"]) >= 2 and len({part["line"] for part in a["parts"]}) == len(a["parts"]),
                            "Invalid parts")
                    for part in a["parts"]:
                        require(part["unit"] == q["unit"] and part["line"] in evidence and part["line"] != a["total_line"]
                                and re.search(r"(?<![\d.,])" + re.escape(part["value"]) + r"\s+" + re.escape(part["unit"]) + r"\b", evidence[part["line"]])
                                and Fraction(part["value"]) > 0, "Invalid part evidence or unit")
                    require(sum(Fraction(p["value"]) for p in a["parts"]) == Fraction(q["min"]), "Parts do not match total")
                    emit("allocation", f"Total {q['min']} {q['unit']}; partes incluidas: " +
                         " y ".join(f"{p['value']} {p['unit']}" for p in a["parts"]) + ". No sumar de nuevo.",
                         allocation={"kind":"total_parts", "total":q["min"], "unit":q["unit"], "parts":deepcopy(a["parts"])})
            if "adjustment_line" in annotation:
                n = annotation["adjustment_line"]
                require(n in evidence and "ajustar" in evidence[n].lower(), "Adjustment evidence mismatch")
                emit("adjustment", "Ajuste posterior: cantidad no determinada.", amount=None)
        output.append({"recipe_id":rid, "source":deepcopy(source), "yield":deepcopy(records[rid]["yield"]),
                       "assertions":assertions, "opaque":opaque, "occurrences":len(record["occurrences"])})
    require(before == serialize(projection), "Projection mutated")
    return output


def evaluate(results, expected):
    """Independent, predeclared structural checks; no recipe-specific rendering."""
    by_id = {r["recipe_id"]:r for r in results}
    checks = []
    for family in expected:
        r = by_id[family["recipe_id"]]
        assertions = {a["key"]:a for a in r["assertions"]}
        for check in family["checks"]:
            a = assertions[check["assertion"]]
            value = a
            for key in check["path"]:
                value = value[key]
            checks.append({"family":family["family"], "kind":check["kind"], "passed":value == check["equals"]})
    return checks


def run():
    fixture = json.loads(FIXTURE.read_text(encoding="utf-8"))
    expected = json.loads(EXPECTED.read_text(encoding="utf-8"))
    commit = fixture["source_commit"]
    projection = build_projection(ROOT_DIR, commit)
    before = serialize(projection)
    read = lambda path: snapshot_bytes(ROOT_DIR, commit, path)
    saved_fixture = deepcopy(fixture)
    results = explain(projection, fixture, read)
    require(results == explain(projection, fixture, read) and before == serialize(projection)
            and fixture == saved_fixture, "Mutation or nondeterminism")
    checks = evaluate(results, expected)
    require(all(c["passed"] for c in checks), "Reserved expectation failed")
    for family in expected:
        require({c["kind"] for c in checks if c["family"] == family["family"]} == {"positive","negative"}, "Missing comparison")
    return {"source_commit":commit, "projection_sha256":fixture["projection_sha256"],
            "annotations_sha256":hashlib.sha256(FIXTURE.read_bytes()).hexdigest(),
            "expectations_sha256":hashlib.sha256(EXPECTED.read_bytes()).hexdigest(),
            "scope":"anotaciones revisadas; no reconocimiento automático ni aceptación culinaria",
            "assertions":sum(len(r["assertions"]) for r in results),
            "opaque_occurrences":sum(len(r["opaque"]) for r in results),
            "occurrences":sum(r["occurrences"] for r in results),
            "checks":checks, "results":results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = (ROOT_DIR / args.output).resolve()
    require(output.is_relative_to((ROOT_DIR / "site").resolve()), "Output outside site")
    report = run()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2)+"\n", encoding="utf-8")
    print(json.dumps({k:v for k,v in report.items() if k != "results"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
