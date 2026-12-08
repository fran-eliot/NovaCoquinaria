"""Vista HTML local de CKR-03; no forma parte del portal ni de sus datos."""
import argparse
from copy import deepcopy
from html import escape
import hashlib
from pathlib import Path
import subprocess

from common import ROOT_DIR
from extract_recipe_metadata import build_projection, snapshot_bytes
from experiment_ckr03_requirements import run

VERSIONS = ("contract_version", "extractor_version", "stage")


def without_commit(record):
    copy = deepcopy(record)
    copy["source"].pop("commit", None)
    return copy


def select(identity, current, baseline, report, read):
    """Fail closed for incompatible projection, changed source or dependencies."""
    record = next((r for r in current["recipes"] if r["id"] == identity), None)
    reviewed = next((r for r in report["results"] if r["recipe_id"] == identity), None)
    original = next((r for r in baseline["recipes"] if r["id"] == identity), None)
    if record is None:
        return None, None, "Receta ausente"
    if reviewed is None or original is None:
        return record, None, "Sin explicación revisada"
    if any(current.get(k) != baseline.get(k) for k in VERSIONS):
        return record, None, "Proyección incompatible"
    if without_commit(record) != without_commit(original):
        return record, None, "Fuente o proyección de receta modificada"
    dependencies = [reviewed["source"]] + [a["target"] for a in reviewed["assertions"] if "target" in a]
    try:
        for dep in dependencies:
            if hashlib.sha256(read(dep["path"])).hexdigest() != dep["sha256"]:
                return record, None, "Fuente o referencia modificada"
    except (OSError, subprocess.CalledProcessError, KeyError):
        return record, None, "Fuente o referencia no disponible"
    return record, reviewed, None


def render(identity, current, baseline, report, read):
    record, reviewed, reason = select(identity, current, baseline, report, read)
    title = escape(record["title"] if record else identity)
    html = ['<!doctype html><html lang="es"><meta charset="utf-8">',
            '<meta name="viewport" content="width=device-width, initial-scale=1">',
            f'<title>CKR-04A — {title}</title>',
            """<style>
body{font:1rem/1.6 system-ui,sans-serif;max-width:70rem;margin:auto;padding:1rem;color:#202720;background:#fff}
nav{display:flex;flex-wrap:wrap;gap:.6rem}a,summary{color:#14563c}a:focus-visible,summary:focus-visible{outline:3px solid #14563c;outline-offset:3px}
section,article{border:1px solid #adb8ad;padding:1rem;margin:1rem 0;border-radius:.5rem}
pre{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit}code{overflow-wrap:anywhere}summary{cursor:pointer}
</style><body><header><p>CKR-04A · Experimento local, solo lectura</p>""",
            f'<h1>{title}</h1></header><nav aria-label="Recetas del piloto">']
    for case in report["results"]:
        rid = escape(case["recipe_id"])
        html.append(f'<a href="{rid}.html">{rid}</a>')
    html.append('</nav><main><section aria-labelledby="explanation"><h2 id="explanation">Explicación revisada</h2>')
    html.append('<p>Información parcial: no determina disponibilidad, compra definitiva ni cocinabilidad. No sustituye la receta original.</p>')
    if reviewed is None:
        html.append(f'<p role="status">{escape(reason)}</p>')
    else:
        count = reviewed["occurrences"]
        opaque = len(reviewed["opaque"])
        html.append(f'<p role="status">{count-opaque} de {count} ocurrencias revisadas; {opaque} sin revisión semántica.</p>')
        html.append(f'<p>Fuente revisada: <code>{escape(reviewed["source"]["commit"])}</code> · <code>{escape(reviewed["source"]["path"])}</code> · SHA-256 <code>{escape(reviewed["source"]["sha256"])}</code></p>')
        for a in reviewed["assertions"]:
            html.append(f'<article data-assertion="{escape(a["key"])}"><p>{escape(a["text"])}</p><details><summary>Ver evidencia de {escape(a["key"])}</summary>')
            for e in a["evidence"]:
                html.append(f'<p>Línea {e["line"]}: {escape(e["text"])}</p>')
            if "target" in a:
                html.append(f'<p>Referencia: <code>{escape(a["target"]["path"])}</code> · SHA-256 <code>{escape(a["target"]["sha256"])}</code></p>')
            html.append('</details></article>')
    html.append('</section><section aria-labelledby="original"><h2 id="original">Receta original (Markdown)</h2>')
    if record:
        try:
            raw = read(record["source"]["path"])
            html.append(f'<pre>{escape(raw.decode("utf-8-sig"))}</pre>')
        except (OSError, subprocess.CalledProcessError, KeyError):
            html.append('<p>Fuente no disponible.</p>')
    else:
        html.append('<p>Receta no disponible.</p>')
    html.append('</section></main></body></html>')
    return '\n'.join(html)


def generate(output, ref="HEAD"):
    report = run()
    baseline = build_projection(ROOT_DIR, report["source_commit"])
    current = build_projection(ROOT_DIR, ref)
    read = lambda path: snapshot_bytes(ROOT_DIR, current["source_commit"], path)
    output.mkdir(parents=True, exist_ok=True)
    for case in report["results"]:
        rid = case["recipe_id"]
        (output / f"{rid}.html").write_text(render(rid, current, baseline, report, read), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--ref", default="HEAD")
    args = parser.parse_args()
    output = args.output.resolve()
    if output.is_relative_to(ROOT_DIR.resolve()):
        parser.error("La vista local debe generarse fuera del repositorio y del portal")
    generate(output, args.ref)
