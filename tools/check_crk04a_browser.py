"""Contraste de navegación de CRK-04A en Chromium."""
from pathlib import Path
from tempfile import TemporaryDirectory
from playwright.sync_api import sync_playwright, expect
from experiment_crk04a_view import generate


def exercise():
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        generate(root, "ad9295bbfed7e263ada2d7a3b64c57ccbbf16e69")
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width":390,"height":844})
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.goto((root/"index.html").as_uri())
            expect(page.get_by_role("status")).to_have_text("675 resultados")
            page.locator("#kind").select_option("tecnica")
            expect(page.get_by_role("status")).to_have_text("52 resultados")
            page.locator("#kind").select_option("plantilla")
            expect(page.get_by_role("status")).to_have_text("33 resultados")
            page.locator("#search").fill("arroz meloso o caldoso")
            expect(page.get_by_role("status")).to_have_text("1 resultado")
            page.get_by_role("link",name="Arroz meloso o caldoso base · PLA-0213").click()
            expect(page.locator("section").filter(has=page.locator("#incoming"))).to_contain_text("Sin referencias")
            expect(page.locator("section").filter(has=page.locator("#outgoing"))).to_contain_text("REC-0158")
            # Keyboard opens the first evidence from the first outgoing group.
            page.keyboard.press("Tab")
            page.keyboard.press("Tab")
            page.keyboard.press("Tab")
            expect(page.locator("summary").first).to_be_focused()
            page.keyboard.press("Enter")
            expect(page.locator("details").first).to_have_attribute("open","")
            expect(page.locator("details").first).to_contain_text("Sección:")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            page.get_by_role("link",name="Arroz meloso de calabaza y setas · REC-0158").first.click()
            expect(page.locator("section").filter(has=page.locator("#incoming"))).to_contain_text("PLA-0213")
            expect(page.locator("section").filter(has=page.locator("#outgoing"))).not_to_contain_text("PLA-0213")
            page.get_by_role("link",name="Volver al catálogo").click()
            page.locator("#search").fill("curry verde de pollo")
            expect(page.get_by_role("link",name="Curry verde de pollo · REC-0023")).to_be_visible()
            expect(page.get_by_role("link",name="Curry verde de pollo con coco · REC-0071")).to_be_visible()
            page.locator("#search").fill("PLA-0012")
            page.get_by_role("link",name="Salsa teriyaki base · PLA-0012").click()
            incoming = page.locator("section").filter(has=page.locator("#incoming"))
            expect(incoming).to_contain_text("2 documentos · 3 enlaces")
            expect(incoming.locator("article")).to_have_count(2)
            expect(page.get_by_text("Referencias documentales, no pruebas",exact=False)).to_be_visible()
            page.get_by_text("Ver documento completo").click()
            expect(page.locator("details").last).to_have_attribute("open","")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            page.get_by_role("link",name="Volver al catálogo").click()
            page.locator("#search").fill("REC-no-existe")
            expect(page.get_by_role("status")).to_have_text("Sin resultados")
            page.locator("#search").fill("PLA-0014")
            page.locator("#results li:visible a").click()
            expect(page.locator("section").filter(has=page.locator("#incoming"))).to_contain_text("Sin referencias")
            expect(page.locator("section").filter(has=page.locator("#outgoing"))).to_contain_text("Sin referencias")
            assert not errors, errors
            browser.close()
    print("CRK-04A: catálogo, filtros, direcciones, evidencia, teclado y estados vacíos correctos")


if __name__ == "__main__":
    exercise()
