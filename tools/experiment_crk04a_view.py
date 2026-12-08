"""Vista HTML local de CRK, sin integración en el portal."""
import argparse
from html import escape
from pathlib import Path
from urllib.parse import quote

from common import ROOT_DIR
from experiment_crk03 import build, query
from extract_recipe_metadata import snapshot_bytes

STYLE = """body{font:1rem/1.6 system-ui,sans-serif;max-width:70rem;margin:auto;padding:1rem;color:#203128;background:#fff}
a{color:#14563c}a:focus-visible,summary:focus-visible,input:focus-visible,select:focus-visible{outline:3px solid #14563c;outline-offset:3px}
nav,form{display:flex;flex-wrap:wrap;gap:.7rem;align-items:center}input,select{font:inherit;max-width:100%;padding:.4rem}
section,article{border:1px solid #acb9ae;padding:1rem;margin:1rem 0;border-radius:.5rem}
pre,code{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit}summary{cursor:pointer}li{margin:.35rem 0}
[hidden]{display:none}h1,h2,h3{overflow-wrap:anywhere}"""
NOTICE = "Referencias documentales, no pruebas de aplicación culinaria, equivalencia ni experiencia doméstica."


def filename(identity):
    return quote(identity, safe="") + ".html"


def page(title, body):
    return ('<!doctype html><html lang="es"><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{escape(title)} — CRK-04A</title><style>{STYLE}</style><body>'
            '<header><p>CRK-04A · Exploración local de conocimiento</p>'
            f'<h1>{escape(title)}</h1><p>{NOTICE}</p></header>{body}</body></html>')


def link(node):
    return f'<a href="{escape(filename(node["id"]))}">{escape(node["titulo"])} · {escape(node["id"])}</a>'


def catalog_html(view):
    rows = []
    for node in sorted(view["nodes"].values(), key=lambda n: (n["titulo"].casefold(), n["id"])):
        rows.append(f'<li data-kind="{escape(node["tipo"])}">{link(node)} · {escape(node["tipo"])}</li>')
    body = """<main><form role="search" onsubmit="return false">
<label for="search">Título o identificador</label><input id="search" type="search" autocomplete="off">
<label for="kind">Tipo</label><select id="kind"><option value="">Todos</option><option value="tecnica">Técnicas</option><option value="plantilla">Plantillas</option><option value="receta">Recetas</option></select>
</form><p id="count" role="status" aria-live="polite"></p><ul id="results">""" + "\n".join(rows) + """</ul></main>
<script>
const input=document.querySelector('#search'), kind=document.querySelector('#kind'), rows=[...document.querySelectorAll('#results li')];
const normalize=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
function filter(){let count=0; const term=normalize(input.value.trim());
for(const row of rows){row.hidden=!(normalize(row.textContent).includes(term)&&(!kind.value||row.dataset.kind===kind.value));if(!row.hidden)count++;}
document.querySelector('#count').textContent=count ? count+(count===1?' resultado':' resultados') : 'Sin resultados';}
input.addEventListener('input',filter);kind.addEventListener('change',filter);filter();
</script>"""
    return page("Catálogo de conocimiento culinario", body)


def detail_html(view, identity, raw):
    from hashlib import sha256
    node = view["nodes"][identity]
    if sha256(raw).hexdigest() != node["sha256"]:
        raise ValueError("Fuente incompatible")
    result = query(view, identity, "receta" if node["tipo"] == "receta" else "documento", view["source_commit"])
    body = ['<nav><a href="index.html">Volver al catálogo</a></nav><main>',
            f'<p>{escape(node["tipo"])} · {escape(identity)} · versión {escape(node["version"])}</p>',
            f'<p>Snapshot: <code>{escape(view["source_commit"])}</code></p>',
            f'<p>Fuente: <code>{escape(node["path"])}</code> · SHA-256 <code>{escape(node["sha256"])}</code></p>']
    labels = ("Documentos que referencian esta receta", "Documentos referenciados por esta receta") if node["tipo"]=="receta" else ("Recetas que referencian este documento", "Recetas enlazadas desde este documento")
    for direction, label in zip(("incoming","outgoing"), labels):
        groups = result[direction]
        count = result["counts"][direction]
        body.append(f'<section aria-labelledby="{direction}"><h2 id="{direction}">{label}</h2><p>{count["groups"]} documentos · {count["occurrences"]} enlaces</p>')
        if not groups:
            body.append('<p>Sin referencias en esta dirección. No implica ausencia de aplicación.</p>')
        for group in groups:
            body.append(f'<article><h3>{link(group["descriptor"])}</h3>')
            for e in group["occurrences"]:
                source = view["nodes"][e["source_id"]]
                loc = e["source_location"]["start_line"]
                body.append(f'<details><summary>Ver evidencia · línea {loc}</summary><p>Origen: {link(source)} · <code>{escape(source["path"])}</code></p>'
                            f'<p>Sección: {escape(e["heading"] or "Sin encabezado")}</p><pre>{escape(e["evidence"])}</pre></details>')
            body.append('</article>')
        body.append('</section>')
    body.append(f'<section><h2>Fuente original (Markdown)</h2><details><summary>Ver documento completo</summary><pre>{escape(raw.decode("utf-8-sig"))}</pre></details></section></main>')
    return page(node["titulo"], "\n".join(body))


def generate(output, ref="HEAD"):
    view = build(ref=ref)
    output = output.resolve()
    if output.is_relative_to(ROOT_DIR.resolve()) or (output.exists() and any(output.iterdir())):
        raise ValueError("La salida debe ser un directorio vacío fuera del repositorio")
    output.mkdir(parents=True, exist_ok=True)
    (output / "index.html").write_text(catalog_html(view), encoding="utf-8")
    for identity,node in view["nodes"].items():
        raw = snapshot_bytes(ROOT_DIR, view["source_commit"], node["path"])
        (output / filename(identity)).write_text(detail_html(view,identity,raw), encoding="utf-8")
    return view["inventory"]


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--ref",default="HEAD")
    args=parser.parse_args()
    output=args.output.resolve()
    if output.is_relative_to(ROOT_DIR.resolve()):
        parser.error("Salida experimental fuera del repositorio")
    print(generate(output,args.ref))
