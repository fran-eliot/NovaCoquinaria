"""Contraste dirigido de la vista experimental, sin construir ni publicar el portal."""
import argparse
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory

from playwright.sync_api import sync_playwright, expect
from experiment_ckr04a_view import render
from experiment_ckr03_requirements import run
from extract_recipe_metadata import build_projection, snapshot_bytes
from common import ROOT_DIR


def exercise(executable=None):
    report = run()
    baseline = build_projection(ROOT_DIR, report["source_commit"])
    current = build_projection(ROOT_DIR)
    read = lambda path: snapshot_bytes(ROOT_DIR, current["source_commit"], path)
    with TemporaryDirectory() as tmp, sync_playwright() as p:
        browser = p.chromium.launch(executable_path=executable)
        page = browser.new_page(viewport={"width": 390, "height": 844})
        def show(identity, projection=current, reader=read):
            path = Path(tmp) / (identity + ".html")
            path.write_text(render(identity, projection, baseline, report, reader), encoding="utf-8")
            page.goto(path.as_uri())
        for case in report["results"]:
            show(case["recipe_id"])
            expect(page.locator("article")).to_have_count(len(case["assertions"]))
            expect(page.get_by_role("status")).to_contain_text("sin revisión semántica")
            expect(page.locator("pre")).to_be_visible()
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            first = page.locator("summary").first
            # Tab from the page start through six navigation links to evidence.
            for _ in range(7):
                page.keyboard.press("Tab")
            expect(first).to_be_focused()
            page.keyboard.press("Enter")
            expect(page.locator("details").first).to_have_attribute("open", "")
            expect(page.locator("details").first).to_contain_text("Línea")
        for identity, phrase in [
            ("REC-362", "azúcar o miel"),
            ("REC-321", "No sumar de nuevo"),
            ("REC-0220", "Opcional"),
            ("REC-0035", "cocidos, escurridos"),
        ]:
            show(identity)
            expect(page.locator("article").filter(has_text=phrase).first).to_be_visible()
        other = next(r["id"] for r in current["recipes"] if r["id"] not in {c["recipe_id"] for c in report["results"]})
        show(other)
        expect(page.get_by_role("status")).to_have_text("Sin explicación revisada")
        expect(page.locator("pre")).to_be_visible()
        expect(page.locator("article")).to_have_count(0)
        show("REC-NO-EXISTE")
        expect(page.get_by_role("status")).to_have_text("Receta ausente")
        stale = deepcopy(current)
        next(r for r in stale["recipes"] if r["id"] == "REC-321")["source"]["sha256"] = "0"*64
        show("REC-321", stale)
        expect(page.get_by_role("status")).to_contain_text("modificada")
        expect(page.locator("article")).to_have_count(0)
        expect(page.locator("pre")).to_be_visible()
        incompatible = deepcopy(current)
        incompatible["extractor_version"] = "incompatible"
        show("REC-321", incompatible)
        expect(page.get_by_role("status")).to_have_text("Proyección incompatible")
        expect(page.locator("article")).to_have_count(0)
        target = next(a["target"]["path"] for c in report["results"] for a in c["assertions"] if "target" in a)
        show("REC-362", reader=lambda path: b"cambio" if path == target else read(path))
        expect(page.get_by_role("status")).to_contain_text("modificada")
        expect(page.locator("article")).to_have_count(0)
        browser.close()
    print("CKR-04A: seis vistas, cuatro tareas dirigidas y cinco estados de abstención correctos")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chromium")
    exercise(parser.parse_args().chromium)
