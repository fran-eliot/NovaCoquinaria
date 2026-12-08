"""Consulta documental bidireccional experimental, independiente del portal."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path

from common import ROOT_DIR
from extract_recipe_metadata import (build_projection, snapshot_paths, snapshot_bytes,
                                     snapshot_commit, read_metadata, git, serialize as projection_json)
from extract_recipe_content import extract_sections
from extract_recipe_details import extract_references
from build_recipe_index import SUPPORTED_INPUT, require, serialize


def digest(raw):
    return sha256(raw).hexdigest()


def kind(path, metadata):
    if metadata.get("tipo") == "tecnica" and path.startswith("00_Bases/03_Tecnicas/"):
        return "tecnica"
    if metadata.get("tipo") == "plantilla" and path.startswith("12_Plantillas/"):
        return "plantilla"
    if metadata.get("tipo") == "receta":
        return "receta"
    return None


def catalog(root, commit, projection):
    known = {p.decode() for p in git(root, "ls-tree", "-r", "-z", "--name-only", commit).split(b"\0") if p}
    lookup, nodes, sources = {}, {}, {}
    recipes = {r["source"]["path"]: r for r in projection["recipes"]}
    for path in snapshot_paths(root, commit):
        raw = snapshot_bytes(root, commit, path)
        meta, _ = read_metadata(raw, path)
        if not meta:
            continue
        identity = meta.get("id")
        if isinstance(identity, str) and identity.strip():
            lookup[path] = identity
        category = kind(path, meta)
        if category == "receta":
            record = recipes.pop(path)
            require(record["source"]["commit"] == commit and record["source"]["sha256"] == digest(raw)
                    and record["id"] == identity and record["title"] == meta.get("titulo"),
                    "Receta incompatible con snapshot")
        if category is None:
            continue
        require(isinstance(identity, str) and identity.strip() and identity not in nodes,
                "Identidad ausente o duplicada")
        require(isinstance(meta.get("titulo"), str) and meta["titulo"].strip()
                and isinstance(meta.get("version"), str) and meta["version"].strip(), "Descriptor inválido")
        nodes[identity] = {"id": identity, "tipo": category, "titulo": meta["titulo"],
                           "version": meta["version"], "path": path, "sha256": digest(raw)}
        sources[identity] = raw
    require(not recipes, "Recetas sin fuente")
    identities = Counter(lookup.values())
    require(all(identities[i] == 1 for i in nodes), "Identidad conflictiva")
    return nodes, sources, lookup, known


def occurrences(nodes, sources, lookup, known, recipe_refs):
    edges, diagnostics = [], []
    for identity, node in sorted(nodes.items()):
        raw = sources[identity]
        sections = extract_sections(raw)
        refs, _ = extract_references(sections, node["path"], lookup, known)
        if node["tipo"] == "receta":
            require(refs == recipe_refs[identity], "Referencias de proyección incompatibles")
        lines = raw.decode("utf-8-sig").splitlines()
        for ordinal, ref in enumerate(refs):
            target = nodes.get(ref["target_id"])
            loc = ref["source_location"]
            if ref["status"] != "resolved":
                if ref["status"] == "unresolved":
                    diagnostics.append({"source_id": identity, "ordinal": ordinal, **ref, "reason": "unresolved"})
                continue
            if target is None:
                diagnostics.append({"source_id": identity, "ordinal": ordinal, **ref,
                                    "reason": "missing_identity" if ref["target_id"] is None else "out_of_scope"})
                continue
            require(target["path"] == ref["resolved_path"], "Conflicto ID/ruta")
            if (node["tipo"] == "receta") == (target["tipo"] == "receta"):
                continue
            start, end = loc["start_line"], loc["end_line"]
            require(1 <= start <= end <= len(lines), "Localizador inválido")
            section = next((s for s in sections if s["source_location"]["start_line"] <= start
                            <= s["source_location"]["end_line"]), None)
            heading = section["heading"] if section else None
            edges.append({"source_id": identity, "target_id": target["id"], "ordinal": ordinal,
                          "label": ref["label"], "raw_target": ref["raw_target"], "source_location": loc,
                          "heading": heading, "heading_location": section["source_location"]["start_line"] if heading else None,
                          "evidence": "\n".join(lines[start-1:end])})
    return edges, diagnostics


def build(root=ROOT_DIR, ref="HEAD"):
    commit = snapshot_commit(root, ref)
    projection = build_projection(root, commit)
    require(tuple(projection.get(k) for k in ("contract_version", "extractor_version", "stage")) == SUPPORTED_INPUT,
            "Proyección incompatible")
    nodes, sources, lookup, known = catalog(root, commit, projection)
    edges, diagnostics = occurrences(nodes, sources, lookup, known,
                                     {r["id"]: r["references"] for r in projection["recipes"]})
    index = {i: {"incoming": [], "outgoing": []} for i in sorted(nodes)}
    keyed = {}
    for e in edges:
        key = f'{e["source_id"]}:{e["ordinal"]}'
        require(key not in keyed, "Ocurrencia duplicada")
        keyed[key] = e
        index[e["source_id"]]["outgoing"].append(key)
        index[e["target_id"]]["incoming"].append(key)
    counts = {k: sum(n["tipo"] == k for n in nodes.values()) for k in ("receta", "tecnica", "plantilla")}
    counts.update(occurrences=len(edges), pairs=len({(e["source_id"], e["target_id"]) for e in edges}),
                  recipe_to_document=sum(nodes[e["source_id"]]["tipo"] == "receta" for e in edges),
                  document_to_recipe=sum(nodes[e["target_id"]]["tipo"] == "receta" for e in edges),
                  reusable_without_incoming=sum(not index[i]["incoming"] for i,n in nodes.items() if n["tipo"] != "receta"),
                  reusable_without_outgoing=sum(not index[i]["outgoing"] for i,n in nodes.items() if n["tipo"] != "receta"))
    return {"crk_version": "0.1.0", "stage": "reusable_knowledge_preview", "source_commit": commit,
            "contract_version": projection["contract_version"], "extractor_version": projection["extractor_version"],
            "projection_sha256": digest(projection_json(projection).encode()), "nodes": nodes,
            "occurrences": keyed, "index": index, "diagnostics": diagnostics, "inventory": counts}


def query(view, identity, category, expected_commit, expected_sha256=None):
    """Consult a freshly built view; optionally verify bytes against a trusted digest."""
    result = {"source_commit": view.get("source_commit"), "descriptor": None, "incoming": [], "outgoing": []}
    if (expected_sha256 is not None and digest(serialize(view).encode()) != expected_sha256) or (view.get("crk_version"), view.get("stage"), view.get("source_commit"),
        view.get("contract_version"), view.get("extractor_version")) != (
            "0.1.0", "reusable_knowledge_preview", expected_commit, *SUPPORTED_INPUT[:2]):
        return {**result, "status": "incompatible_snapshot"}
    node = view["nodes"].get(identity)
    if node is None:
        return {**result, "status": "unknown_id"}
    if category not in ("receta", "documento") or (node["tipo"] == "receta") != (category == "receta"):
        return {**result, "status": "wrong_type"}
    result["descriptor"] = node
    for direction, other in (("incoming", "source_id"), ("outgoing", "target_id")):
        groups = defaultdict(list)
        for key in view["index"][identity][direction]:
            e = view["occurrences"][key]
            groups[e[other]].append(e)
        result[direction] = [{"descriptor": view["nodes"][i], "occurrences": sorted(es, key=lambda e: e["ordinal"])}
                             for i, es in sorted(groups.items())]
    result["counts"] = {d: {"groups": len(result[d]), "occurrences": sum(len(g["occurrences"]) for g in result[d])}
                        for d in ("incoming", "outgoing")}
    result["status"] = "ok" if result["incoming"] or result["outgoing"] else "empty"
    result["projection_sha256"] = view["projection_sha256"]
    result["view_sha256"] = digest(serialize(view).encode())
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ref", default="HEAD")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--id")
    parser.add_argument("--class", dest="category", choices=("receta", "documento"))
    args = parser.parse_args()
    if bool(args.id) != bool(args.category) or not (args.output or args.id):
        parser.error("Indicar --output o --id y --class")
    if args.output and args.output.resolve().is_relative_to(ROOT_DIR.resolve()):
        parser.error("La salida experimental debe quedar fuera del repositorio")
    view = build(ref=args.ref)
    if args.output:
        args.output.write_text(serialize(view), encoding="utf-8")
    print(serialize(query(view, args.id, args.category, view["source_commit"]) if args.id else view["inventory"]))


if __name__ == "__main__":
    main()
