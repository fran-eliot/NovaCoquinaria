"""Chromium smoke against the published site in fresh, disposable browser contexts.

This is automated public-browser evidence, not manual PUB-01–PUB-07 acceptance.
No forms are submitted to create, update, import or transfer local data.
"""
import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin, urlsplit


DEFAULT_BASE = "https://fran-eliot.github.io/NovaCoquinaria/"
PAGES = (
    ("culinary-explorer.html", "#title"),
    ("recipe-assistant.html?id=REC-0017", "#assistant"),
    ("culinary-pantry.html", "#entry-controls"),
    ("culinary-shopping.html", "#list-controls"),
    ("culinary-planner.html", "#entry-controls"),
)


def check_base(base):
    parsed = urlsplit(base)
    if parsed.scheme != "https" or parsed.netloc != "fran-eliot.github.io" or parsed.path != "/NovaCoquinaria/" or parsed.query or parsed.fragment:
        raise ValueError("Only the official public NovaCoquinaria HTTPS base is allowed")


def exercise(base=DEFAULT_BASE):
    check_base(base)
    from playwright.sync_api import sync_playwright, expect
    records = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            for path, ready_selector in PAGES:
                context = browser.new_context(viewport={"width": 390, "height": 844},
                                              accept_downloads=False)
                page = context.new_page()
                errors = []
                knowledge_requests = []
                page.on("request", lambda r: knowledge_requests.append(r.url) if "culinary_knowledge.json" in r.url else None)
                page.on("pageerror", lambda error: errors.append(str(error)))
                try:
                    response = page.goto(urljoin(base, path), wait_until="domcontentloaded", timeout=30000)
                    if response is None or response.status != 200:
                        raise AssertionError(f"HTTP error opening {path}")
                    expect(page.locator(ready_selector)).to_be_visible(timeout=20000)
                    if path.startswith("culinary-explorer"):
                        expect(page.locator("#title")).to_be_enabled()
                        expect(page.locator("#results-section")).to_be_visible()
                        if page.locator("#results > *").count() == 0:
                            raise AssertionError("Explorer did not render catalog results")
                        page.locator("#title").fill("arroz")
                        page.get_by_role("button", name="Buscar", exact=True).click()
                        expect(page.locator("#results-section")).to_be_visible()
                        if page.locator("#results > *").count() == 0:
                            raise AssertionError("Explorer search returned no results for arroz")
                        assert not knowledge_requests, "Knowledge fetched before mode activation"
                        page.locator("#mode-knowledge").click()
                        expect(page.locator("#knowledge-search")).to_be_enabled(timeout=20000)
                        expect(page.locator("#knowledge-status")).to_contain_text("documentos")
                        assert len(knowledge_requests)==1
                        page.locator("#knowledge-kind").select_option("plantilla")
                        page.locator("#knowledge-search").fill("PLA-0213")
                        page.get_by_role("button",name="Consultar PLA-0213").click()
                        expect(page.locator("[data-direction=incoming]")).to_contain_text("Sin referencias")
                        expect(page.locator("[data-direction=outgoing]")).to_contain_text("REC-0158")
                        page.locator("[data-direction=outgoing] summary").first.click()
                        expect(page.locator("[data-direction=outgoing] details").first).to_have_attribute("open","")
                        page.locator("[data-direction=outgoing]").get_by_role("button",name="Consultar REC-0158").click()
                        expect(page.locator("[data-direction=incoming]")).to_contain_text("PLA-0213")
                        expect(page.locator("[data-direction=outgoing]")).not_to_contain_text("PLA-0213")
                        assert not page.evaluate("document.documentElement.scrollWidth > innerWidth")
                        page.locator("#mode-recipes").click()
                        expect(page.locator("#title")).to_have_value("arroz")
                        expect(page.locator("#results-section")).to_be_visible()
                        # Comprobar en la publicación el enlace real Explorer -> Assistant,
                        # utilizando el título publicado, sin editar datos persistentes.
                        title = page.evaluate("""async () => {
                            const response = await fetch("culinary_explorer.json", {cache: "no-cache"});
                            if (!response.ok) throw Error("Public catalog unavailable");
                            const catalog = await response.json();
                            const entry = catalog.recipes.find(x => x.id === "REC-0017");
                            if (!entry?.title) throw Error("Known recipe not found");
                            return entry.title;
                        }""")
                        page.locator("#title").fill(title)
                        page.locator("#title-mode").select_option("exact")
                        page.get_by_role("button", name="Buscar", exact=True).click()
                        page.get_by_role("link", name="Preparar receta", exact=True).first.click()
                        expect(page).to_have_url(urljoin(base, "recipe-assistant.html?id=REC-0017"))
                        expect(page.locator("#assistant")).to_be_visible(timeout=20000)
                        expect(page.locator("#recipe-title")).to_have_text(title)
                        if page.locator("#ingredients input").count() == 0:
                            raise AssertionError("Recipe selected from Explorer lacks ingredients")
                        if page.locator("#step-title").count() == 0:
                            raise AssertionError("Recipe selected from Explorer lacks guided steps")
                        # La selección para Planner es temporal, no crea entradas persistentes.
                        page.locator("#plan-recipe").click()
                        expect(page.locator("#assistant-confirm-dialog")).to_be_visible()
                        expect(page.locator("#assistant-confirm-title")).to_have_text("Abrir el planificador")
                        page.locator("#assistant-confirm-accept").click()
                        expect(page).to_have_url(urljoin(base, "culinary-planner.html"))
                        expect(page.locator("#entry-controls")).to_be_enabled(timeout=20000)
                        expect(page.locator("#entry-source")).to_contain_text("Receta seleccionada")
                        expect(page.locator("#entry-title")).to_have_value(title)
                        expect(page.locator("#day-entries article")).to_have_count(0)
                        assert page.evaluate(
                            "(key) => localStorage.getItem(key)",
                            "novacoquinaria.culinary-planner") is None, "Planning created an entry without confirmation"
                    elif path.startswith("recipe-assistant"):
                        expect(page.locator("#recipe-title")).not_to_be_empty()
                        if page.locator("#ingredients input").count() == 0:
                            raise AssertionError("Recipe Assistant has no ingredient controls")
                        if page.locator("#step-title").count() == 0:
                            raise AssertionError("Recipe Assistant has no guided steps")
                        # Revisión aislada: seleccionar una ocurrencia y abrir Shopping
                        # sin confirmar un artículo ni crear listas o lotes.
                        page.get_by_text("Seleccionar ingredientes para comprar", exact=True).click()
                        checks = page.locator("#shopping-selection input")
                        expect(checks.first).to_be_visible()
                        expect(page.locator("#send-shopping")).to_be_disabled()
                        checks.first.check()
                        expect(page.locator("#send-shopping")).to_be_enabled()
                        page.locator("#send-shopping").click()
                        expect(page.locator("#assistant-confirm-dialog")).to_be_visible()
                        expect(page.locator("#assistant-confirm-title")).to_have_text("Abrir compras")
                        page.locator("#assistant-confirm-accept").click()
                        expect(page).to_have_url(urljoin(base, "culinary-shopping.html"))
                        expect(page.locator("#recipe-review")).to_be_visible(timeout=20000)
                        expect(page.locator("#review-items fieldset")).to_have_count(1)
                        expect(page.locator("#review-source")).to_contain_text("REC-0017")
                        expect(page.locator("#review-confirm")).to_be_disabled()
                        assert page.evaluate(
                            "(key) => localStorage.getItem(key)",
                            "novacoquinaria.culinary-shopping") is None, "Shopping saved an unconfirmed article"
                        assert page.evaluate(
                            "(key) => localStorage.getItem(key)",
                            "novacoquinaria.culinary-pantry") is None, "Shopping created a pantry entry"
                    else:
                        expect(page.locator(ready_selector)).to_be_enabled(timeout=20000)
                    if errors:
                        raise AssertionError(f"JavaScript errors on {path}: {errors[:3]}")
                    if page.evaluate("document.documentElement.scrollWidth > innerWidth"):
                        raise AssertionError(f"Horizontal overflow on mobile viewport: {path}")
                    record = {"page": path, "http": 200, "javascript": "ready",
                              "viewport_width": 390, "page_errors": 0}
                    if path.startswith("recipe-assistant"):
                        record["assistant_to_shopping_review"] = True
                        record["shopping_article_created"] = False
                        record["pantry_lot_created"] = False
                    if path.startswith("culinary-explorer"):
                        record["knowledge_mode"] = True
                        record["knowledge_lazy_load"] = True
                        record["knowledge_recipe_state_preserved"] = True
                        record["linked_recipe_id"] = "REC-0017"
                        record["explorer_to_assistant"] = True
                        record["assistant_to_planner_selection"] = True
                        record["planner_entry_created"] = False
                    records.append(record)
                finally:
                    context.close()
        finally:
            browser.close()
    return {"passed": True, "scope": "public-chromium-disposable-read-only",
            "checked_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "base_url": base, "pages": records, "manual_browser_acceptance": False,
            "personal_storage_accessed": False, "mutating_ui_actions": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default=DEFAULT_BASE)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    try:
        report = exercise(args.base_url)
    except Exception as error:
        report = {"passed": False, "scope": "public-chromium-disposable-read-only",
                  "base_url": args.base_url, "error": str(error),
                  "manual_browser_acceptance": False}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
