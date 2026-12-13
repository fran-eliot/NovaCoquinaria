"""CWI-02: piloto puro y local, limitado a dos fichas revisadas."""
from copy import deepcopy
from decimal import Decimal
import hashlib
import json
import re
import subprocess
from pathlib import Path

BASE = "bef5d1ff298dba5388619892b11ae28b46bfba44"
ROOT = Path(__file__).resolve().parents[1]
# Posiciones base cero, líneas base uno. Revisión manual acotada, no parser general.
SOURCES = {
    "REC-0157": ("01_Arroces/arroz_con_pollo_y_verduras.md", (
        (6, 40, "- 2 dientes de ajo", "2", "dientes", "ajo"),
        (7, 41, "- 3 cucharadas de aceite de oliva virgen extra", "3", "cucharadas", "aove"),
        (8, 42, "- 900–1100 ml de caldo de pollo caliente, ajustables", None, None, "caldo-pollo"),
    )),
    "REC-0178": ("01_Arroces/arroz_seco_de_verduras_con_azafran.md", (
        (5, 39, "- 2 dientes de ajo picados", "2", "dientes", "ajo"),
        (6, 40, "- 3 cucharadas de aceite de oliva virgen extra", "3", "cucharadas", "aove"),
        (7, 41, "- aproximadamente 800–900 ml de caldo de verduras caliente, ajustable según arroz y recipiente", None, None, "caldo-verduras"),
    )),
}


def pinned(path):
    return subprocess.check_output(["git", "show", f"{BASE}:{path}"], cwd=ROOT)


def working(path):
    return (ROOT / path).read_bytes()


def catalog(reference=pinned, current=working):
    """Verificar documento entero y pasajes contra el corte fijado."""
    result = {}
    for recipe, (path, rows) in SOURCES.items():
        try:
            original = reference(path)
            if original != current(path):
                continue
            lines = original.decode("utf-8-sig").splitlines()
            if f"id: {recipe}" not in lines[:15]:
                continue
            if any(lines[line - 1] != raw for _, line, raw, *_ in rows):
                continue
        except (OSError, UnicodeError, IndexError, subprocess.CalledProcessError):
            continue
        for position, line, raw, quantity, unit, identity in rows:
            result[(recipe, position)] = dict(recipe_id=recipe, position=position,
                path=path, start_line=line, end_line=line, raw=raw, commit=BASE,
                sha256=hashlib.sha256(original).hexdigest(),
                quantity=quantity, unit=unit, identity_candidate=identity, state="ingrediente_preparacion")
    return result


def amount(value, zero=False):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{1,9}(?:\.[0-9]{1,6})?", value):
        raise ValueError("cantidad no exacta")
    n = Decimal(value)
    if n < 0 or (not zero and n == 0):
        raise ValueError("cantidad no positiva")
    return n


def token(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                     separators=(",", ":")).encode()).hexdigest()


def propose(plan, selections, groups, lots, sources, snapshot):
    """Sin escritura; grupos y alcance deben proceder de confirmaciones explícitas."""
    if len(plan) != 2 or len({e["id"] for e in plan}) != 2:
        raise ValueError("seleccionar dos entradas distintas")
    entries = {e["id"]: e for e in plan}
    lot_map = {l["id"]: l for l in lots}
    if len(lot_map) != len(lots):
        raise ValueError("lote repetido")
    seen = set()
    contributions = {}
    for s in selections:
        key = (s["entry"], s["position"])
        if key in seen or s["entry"] not in entries:
            raise ValueError("selección duplicada o ajena")
        seen.add(key)
        entry = entries[s["entry"]]
        source = sources.get((entry.get("recipe"), s["position"]))
        if (entry.get("factor") != "1" or entry.get("commit") != BASE or not source
                or entry.get("path") != source["path"]):
            contributions[key] = {"entry": key[0], "position": key[1],
                                  "reason": "referencia_o_factor_no_verificable"}
        else:
            contributions[key] = {"entry": key[0], **deepcopy(source)}
    used, used_lots, results, diagnostics = set(), set(), [], []
    for group in groups:
        keys = [tuple(k) for k in group["members"]]
        ids = group["lots"]
        if (not keys or len(set(keys)) != len(keys) or used.intersection(keys)
                or any(k not in contributions for k in keys)):
            raise ValueError("ocurrencia repetida, vacía o desconocida")
        if len(set(ids)) != len(ids) or used_lots.intersection(ids) or any(i not in lot_map for i in ids):
            raise ValueError("lote repetido o desconocido")
        used.update(keys)
        used_lots.update(ids)
        rows = [contributions[k] for k in keys]
        relevant_lots = [deepcopy(lot_map[i]) for i in ids]
        result = dict(contributions=rows, lots=relevant_lots, requirement=None,
                      subtotal=None, balance=None, reason=None)
        results.append(result)
        if group.get("confirmed") is not True:
            result.update(status="pendiente", reason="identidad_no_confirmada")
            continue
        identity, unit = group.get("identity"), group.get("unit")
        state = group.get("state")
        if (not identity or not unit or not state or any(r.get("identity_candidate") != identity
                or r.get("state") != state or r.get("unit") not in (unit, None) for r in rows)):
            result.update(status="no_cuantificable", reason="identidad_unidad_o_fuente_incompatible")
            continue
        subtotal = sum((amount(r["quantity"]) for r in rows if r.get("quantity") is not None), Decimal(0))
        result["subtotal"] = str(subtotal)
        if any(r.get("quantity") is None for r in rows):
            result.update(status="no_cuantificable", reason="cantidad_no_exacta")
            continue
        result.update(status="necesidad_cuantificada", requirement=str(subtotal))
        if group.get("inventory_complete") is not True:
            result["reason"] = "inventario_no_confirmado"
            continue
        if not ids and group.get("zero_confirmed") is not True:
            result["reason"] = "cero_no_confirmado"
            continue
        if any(l.get("confirmed") is not True or l.get("identity") != identity
               or l.get("unit") != unit or l.get("state") != state for l in relevant_lots):
            result["reason"] = "lote_no_comparable"
            continue
        try:
            stock = sum((amount(l["quantity"]) for l in relevant_lots), Decimal(0))
        except (ValueError, KeyError):
            result["reason"] = "cantidad_lote_no_exacta"
            continue
        balance = max(Decimal(0), subtotal - stock)
        result.update(status="saldo_declarado" if balance else "sin_saldo_adicional_declarado",
                      balance=str(balance))
    for k in contributions:
        if k not in used:
            diagnostics.append({"contribution": contributions[k], "reason": "sin_agrupacion_confirmada"})
    for e in plan:
        if not e.get("recipe") or e.get("factor") != "1" or e.get("commit") != BASE or not any(
                r == e.get("recipe") and s["path"] == e.get("path") for (r, _), s in sources.items()):
            diagnostics.append({"entry": e["id"], "reason": "entrada_no_evaluable"})
    # No se confunde alcance de fixture con totalidad de ingredientes de receta.
    return {"scope": "ocurrencias_seleccionadas", "groups": results, "diagnostics": diagnostics,
            "token": token([plan, selections, groups, lots, sorted(sources.values(), key=lambda s:
                           (s["recipe_id"], s["position"])), snapshot])}


def review(proposal, current, cancelled=False):
    """Únicamente valida vigencia; no transfiere ni persiste."""
    if cancelled:
        return "cancelled"
    return "reviewable" if proposal == current else "invalidated"
