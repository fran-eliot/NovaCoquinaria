"""Transporte acotado y verificable de CRK para el Explorador."""
import hashlib
import json
from pathlib import Path
from urllib.parse import quote

from build_recipe_index import require
from experiment_crk03 import build


def build_knowledge(root, docs, projection_raw, index_raw, explorer):
    view = build(root, explorer["source_commit"])
    require(view["projection_sha256"] == hashlib.sha256(projection_raw).hexdigest(),
            "Proyección CRK incompatible")
    require(explorer["index_sha256"] == hashlib.sha256(index_raw).hexdigest(), "Índice incompatible")
    nodes = view["nodes"]
    recipes = {n["id"]: n["path"] for n in nodes.values() if n["tipo"] == "receta"}
    require(recipes == {r["id"]: r["source_path"] for r in explorer["recipes"]}, "Catálogo incompatible")
    docs = docs.resolve()
    for node in nodes.values():
        path = node["path"]
        require(path.endswith(".md") and not any(c in path for c in "\\:#?") and
                not any(ord(c) < 32 or ord(c) == 127 for c in path) and
                all(p not in ("", ".", "..") for p in path.split("/")), "Ruta inválida")
        source = (docs / path).resolve()
        require(source.is_relative_to(docs) and source.is_file(), "Fuente no publicada")
        node["href"] = quote(path[:-3] + ".html", safe="/")
    view.pop("diagnostics")
    view["index_sha256"] = explorer["index_sha256"]
    return json.dumps(view, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")
