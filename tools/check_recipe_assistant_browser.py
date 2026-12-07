"""Recorridos del asistente sobre el portal construido bajo un subdirectorio."""
import argparse
import hashlib
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import re
from pathlib import Path
import shutil
import tempfile
import threading
from urllib.parse import urlencode, unquote

from playwright.sync_api import sync_playwright, expect


def confirm_modal(page, trigger, accept):
    page.locator(trigger).click()
    dialog = page.locator("#assistant-confirm-dialog")
    expect(dialog).to_be_visible()
    expect(page.locator("#assistant-confirm-cancel")).to_be_focused()
    page.locator("#assistant-confirm-accept" if accept else "#assistant-confirm-cancel").click()
    expect(dialog).to_be_hidden()


def exercise(site):
    catalog = json.loads((site / "culinary_explorer.json").read_bytes())
    manifest = json.loads((site / "recipe_assistant/manifest.json").read_bytes())
    recipes = {r["id"]: r for r in catalog["recipes"]}
    report = {"source_commit": manifest["source_commit"], "samples": []}
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        shutil.copytree(site, root / "NovaCoquinaria")
        server = ThreadingHTTPServer(("127.0.0.1", 0),
                                     partial(SimpleHTTPRequestHandler, directory=directory))
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch()
                page = browser.new_page(viewport={"width": 390, "height": 844}, accept_downloads=True)
                errors = []
                loaded_modules = []
                page.on("request", lambda req: loaded_modules.append(req.url) if ".mjs" in req.url else None)
                page.on("pageerror", lambda e: errors.append(str(e)))
                base = f"http://127.0.0.1:{server.server_port}/NovaCoquinaria/"
                def url(identity, commit=None):
                    return base + "recipe-assistant.html?" + urlencode({
                        "id": identity, "commit": commit or manifest["source_commit"],
                        "index": manifest["index_sha256"]})
                identity = "REC-0017"
                page.goto(base + "culinary-explorer.html")
                expect(page.locator("#title")).to_be_enabled(timeout=15000)
                page.locator("#title").fill(recipes[identity]["title"])
                page.locator("#title-mode").select_option("exact")
                page.get_by_role("button", name="Buscar", exact=True).click()
                page.get_by_role("link", name="Preparar receta", exact=True).first.click()
                expect(page.locator("#assistant")).to_be_visible(timeout=15000)
                expect(page.locator("#recipe-title")).to_have_text(recipes[identity]["title"])
                expect(page.locator("#preparation-feedback")).to_be_visible()
                expect(page.locator("#feedback-message")).to_be_empty()
                def warns_on_exit():
                    return page.evaluate("""() => {
                        const event = new Event('beforeunload', {cancelable: true});
                        window.dispatchEvent(event);
                        return event.defaultPrevented;
                    }""")
                assert not warns_on_exit()
                page.locator("#feedback-export").click()
                expect(page.locator("#feedback-message")).to_contain_text("Escribe alguna observación")
                page.locator("#feedback-copy").click()
                expect(page.locator("#feedback-message")).to_contain_text("Escribe alguna observación")
                page.locator("#feedback-result").fill("Resultado observado: bien")
                assert warns_on_exit()
                expect(page.locator("#feedback-preference")).to_be_hidden()
                expect(page.locator("#feedback-proposal")).to_be_hidden()
                page.locator("#feedback-optional summary").click()
                expect(page.locator("#feedback-preference")).to_be_visible()
                page.locator("#feedback-preference").fill("Conservar la versión original")
                page.locator("#feedback-proposal").fill("Pendiente de probar: menos sal")
                page.locator("#feedback-optional summary").click()
                expect(page.locator("#feedback-preference")).to_be_hidden()
                expect(page.locator("#feedback-preview")).to_be_hidden()
                page.locator("#feedback-preview-button").click()
                expect(page.locator("#feedback-preview")).to_be_visible()
                expect(page.locator("#feedback-preview")).to_contain_text("Resultado observado: bien")
                assert page.locator("#feedback-preview img, #feedback-preview script").count() == 0
                with page.expect_download() as note_download:
                    page.locator("#feedback-export").click()
                note_file = root / "observation.md"
                note_download.value.save_as(note_file)
                exported_note = note_file.read_text(encoding="utf-8")
                assert not warns_on_exit()
                assert "Preparación no confirmada" in exported_note
                assert "Resultado observado: bien" in exported_note
                assert "Conservar la versión original" in exported_note
                assert "Pendiente de probar: menos sal" in exported_note
                assert identity in exported_note and manifest["source_commit"] in exported_note
                assert "Fecha efectiva de preparación: no documentada" in exported_note
                assert page.locator("#feedback-preview").text_content() == exported_note
                page.locator("#feedback-result").fill("<img src=x onerror=alert(1)>")
                assert warns_on_exit()
                expect(page.locator("#feedback-preview")).to_be_hidden()
                page.locator("#feedback-preview-button").click()
                expect(page.locator("#feedback-preview")).to_contain_text("<img src=x onerror=alert(1)>")
                assert page.locator("#feedback-preview img").count() == 0
                page.locator("#feedback-result").fill("Resultado observado: bien")
                page.context.grant_permissions(["clipboard-read", "clipboard-write"])
                page.locator("#feedback-copy").click()
                expect(page.locator("#feedback-message")).to_contain_text("Nota copiada")
                copied_note = page.evaluate("navigator.clipboard.readText()")
                assert not warns_on_exit()
                assert copied_note == exported_note
                page.evaluate("""() => {
                    Object.defineProperty(navigator.clipboard, 'writeText', {
                        configurable: true,
                        value: value => new Promise(resolve => {
                            window.__pendingCopyText = value;
                            window.__resolvePendingCopy = resolve;
                        })
                    });
                    document.querySelector('#feedback-message').textContent = '';
                }""")
                page.locator("#feedback-copy").click()
                page.wait_for_function("typeof window.__resolvePendingCopy === 'function'")
                assert page.evaluate("window.__pendingCopyText") == exported_note
                page.locator("#feedback-result").fill("Modificado mientras se copia")
                assert warns_on_exit()
                page.evaluate("window.__resolvePendingCopy()")
                expect(page.locator("#feedback-message")).to_contain_text("Nota copiada")
                assert warns_on_exit(), "Una edición posterior al inicio de la copia sigue pendiente"
                page.evaluate("delete navigator.clipboard.writeText")
                page.locator("#feedback-result").fill("Otra observación pendiente")
                assert warns_on_exit()
                page.locator("#feedback-result").fill("Resultado observado: bien")
                assert not warns_on_exit(), "La nota vuelve a coincidir con la versión exportada"
                page.locator("#feedback-message").evaluate("(element) => element.textContent = ''")
                page.locator("#feedback-copy").click()
                expect(page.locator("#feedback-message")).to_contain_text("Nota copiada")
                assert not warns_on_exit()
                expect(page.locator("#feedback-date")).to_be_disabled()
                page.locator("#feedback-status").select_option("confirmada")
                expect(page.locator("#feedback-date")).to_be_enabled()
                page.locator("#feedback-date").fill("2026-11-20")
                assert warns_on_exit()
                with page.expect_download() as confirmed_download:
                    page.locator("#feedback-export").click()
                confirmed_file = root / "confirmed-observation.md"
                confirmed_download.value.save_as(confirmed_file)
                confirmed_note = confirmed_file.read_text(encoding="utf-8")
                assert not warns_on_exit()
                assert "Fecha efectiva de preparación: 2026-11-20" in confirmed_note
                assert "Preparación confirmada" in confirmed_note
                page.locator("#feedback-status").select_option("no_confirmada")
                expect(page.locator("#feedback-date")).to_be_disabled()
                assert page.locator("#feedback-date").input_value() == ""
                confirm_modal(page, "#feedback-clear", False)
                expect(page.locator("#feedback-result")).to_have_value("Resultado observado: bien")
                page.locator("#feedback-clear").click()
                expect(page.locator("#assistant-confirm-dialog")).to_be_visible()
                page.keyboard.press("Escape")
                expect(page.locator("#assistant-confirm-dialog")).to_be_hidden()
                expect(page.locator("#feedback-result")).to_have_value("Resultado observado: bien")
                expect(page.locator("#feedback-clear")).to_be_focused()
                confirm_modal(page, "#feedback-clear", True)
                expect(page.locator("#feedback-status")).to_have_value("no_confirmada")
                expect(page.locator("#feedback-date")).to_be_disabled()
                expect(page.locator("#feedback-result")).to_have_value("")
                expect(page.locator("#feedback-differences")).to_have_value("")
                expect(page.locator("#feedback-preference")).to_have_value("")
                expect(page.locator("#feedback-proposal")).to_have_value("")
                expect(page.locator("#feedback-preview")).to_be_hidden()
                assert not page.locator("#feedback-optional").evaluate("(element) => element.open")
                expect(page.locator("#feedback-status")).to_be_focused()
                expect(page.locator("#feedback-message")).to_contain_text("Formulario limpio")
                assert not warns_on_exit()
                page.locator("#feedback-message").is_visible()
                assert page.url == base + "recipe-assistant.html?id=REC-0017"
                nav = page.get_by_role("navigation", name="Secciones de preparación")
                expect(nav.get_by_role("link")).to_have_count(4)
                for destination, section in [
                    ("Ingredientes", "ingredients-section"),
                    ("Elaboración guiada", "steps-section"),
                ]:
                    nav.get_by_role("link", name=destination, exact=True).click()
                    assert page.url.endswith("#" + section)
                    expect(page.locator("#" + section)).to_be_visible()
                expect(page.locator("#feedback-shortcut")).to_have_attribute("href", "#preparation-feedback")
                assert page.evaluate("""() => {
                    const section = document.querySelector('#preparation-feedback');
                    return section.nextElementSibling?.id === 'context';
                }""")
                page.locator("#feedback-shortcut").click()
                expect(page).to_have_url(base + "recipe-assistant.html?id=REC-0017#preparation-feedback")
                assert page.evaluate("""() => {
                    const section = document.querySelector('#preparation-feedback');
                    const box = section.getBoundingClientRect();
                    return box.top < innerHeight && box.bottom > 0;
                }""")
                assert any("recipe-assistant-ui." in u and not u.endswith("-ui.mjs") for u in loaded_modules)
                assert any("culinary-explorer-ui." in u and not u.endswith("-ui.mjs") for u in loaded_modules)
                assert any("recipe-assistant-markdown." in u and not u.endswith("-markdown.mjs") for u in loaded_modules)
                assert page.locator("#context-text h3, #context-text h4").count() > 0
                assert page.locator("#context-text table").count() > 0
                assert page.locator("#context-text li").count() > 0
                expect(page.locator("#context-text")).to_contain_text("74 °C")
                expect(page.locator("#mise")).to_contain_text("Mise en place")
                expect(page.locator("#step-picker option")).to_have_count(9)
                expect(page.locator("#step-picker")).to_have_value("1")
                expect(page.locator('#step-picker option[value="1"]')).to_have_text("Paso 1 — pendiente")
                page.locator("#step-picker").select_option("7")
                expect(page.locator("#step-title")).to_have_text("Paso 7 de 9")
                expect(page.locator("#step-picker")).to_have_value("7")
                expect(page.locator("#step-progress")).to_contain_text("0 de 9")
                expect(page.locator("#step-title")).to_be_focused()
                page.locator("#previous").click()
                expect(page.locator("#step-picker")).to_have_value("6")
                page.locator("#step-picker").select_option("1")
                expect(page.locator("#step-title")).to_have_text("Paso 1 de 9")
                assert page.evaluate("""async () => {
                    const {createCookingSession} = await import('./assets/recipe-assistant-session.mjs');
                    const recipe = {id:'REC-TEST', ingredients:[],steps:[{order:1},{order:2}]};
                    const session = createCookingSession(recipe);
                    try { session.goToStep(0); return false; } catch(error) {}
                    try { session.goToStep(3); return false; } catch(error) {}
                    session.goToStep(2);
                    if(session.snapshot().current!==2) return false;
                    session.goToStep(1);
                    if(session.firstPending()!==1) return false;
                    session.markStep(1,true);
                    if(session.firstPending()!==2) return false;
                    session.jumpToFirstPending();
                    if(session.snapshot().current!==2) return false;
                    session.markStep(2,true);
                    if(session.firstPending()!==null) return false;
                    session.jumpToFirstPending();
                    if(session.snapshot().current!==2) return false;
                    session.markStep(1,false);
                    if(session.firstPending()!==1) return false;
                    session.jumpToFirstPending();
                    return session.snapshot().current===1;
                }""")
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
                assert page.locator("#context-text script, #context-text iframe").count() == 0
                page.evaluate("""async () => { const {renderMarkdown}=await import(\'./assets/recipe-assistant-markdown.mjs\'); const div=document.createElement(\'div\'); renderMarkdown(div,\'<img src=x onerror=alert(1)> [texto](javascript:alert(1))\'); if(div.querySelector(\'img,script,a,iframe\')) throw Error(\'HTML activo\'); }""")
                assert page.locator("#ingredient-progress-bar").evaluate("(element) => element.value === 0 && element.max > 0")
                assert page.locator("#step-progress-bar").evaluate("(element) => element.value === 0 && element.max === 9")
                first = page.locator("#ingredients input").first
                first.focus()
                page.keyboard.press("Space")
                expect(first).to_be_checked()
                expect(page.locator("#ingredient-progress")).to_contain_text("1 de ")
                assert page.locator("#ingredient-progress-bar").evaluate("(element) => element.value === 1")
                expect(page.locator("#mark-all-ingredients")).to_be_enabled()
                confirm_modal(page, "#mark-all-ingredients", False)
                expect(page.locator("#ingredient-progress-bar")).to_have_js_property("value", 1)
                confirm_modal(page, "#mark-all-ingredients", True)
                count = page.locator("#ingredients label.check-row").count()
                expect(page.locator("#ingredient-progress-bar")).to_have_js_property("value", count)
                expect(page.locator("#mark-all-ingredients")).to_be_disabled()
                expect(page.locator("#reset-ingredients")).to_be_focused()
                expect(page.locator("#step-progress-bar")).to_have_js_property("value", 0)
                confirm_modal(page, "#reset-ingredients", True)
                expect(page.locator("#ingredients-heading")).to_be_focused()
                expect(page.locator("#mark-all-ingredients")).to_be_enabled()
                expect(page.locator("#ingredient-progress-bar")).to_have_js_property("value", 0)
                first.check()
                expect(page.locator("#ingredient-only-pending")).not_to_be_checked()
                page.locator("#ingredient-only-pending").check()
                expect(page.locator("#ingredients label.check-row").first).to_be_hidden()
                assert page.locator("#ingredients label.check-row:visible").count() == page.locator("#ingredients label.check-row").count() - 1
                assert page.locator("#ingredient-progress-bar").evaluate("(element) => element.value === 1")
                page.locator("#ingredient-only-pending").uncheck()
                expect(page.locator("#ingredients label.check-row").first).to_be_visible()
                expect(first).to_be_checked()
                expect(page.locator("#step-provenance")).not_to_have_attribute("open", "")
                expect(page.locator("#step-location")).to_be_hidden()
                page.locator("#step-provenance summary").click()
                expect(page.locator("#step-location")).to_be_visible()
                expect(page.locator("#step-location")).to_contain_text("Fuente: líneas ")
                first_source = page.locator("#step-location").inner_text()
                page.locator("#step-done").check()
                expect(page.locator('#step-picker option[value="1"]')).to_have_text("Paso 1 — completado")
                expect(page.locator('#step-picker option[value="2"]')).to_have_text("Paso 2 — pendiente")
                page.locator("#next-step").click()
                expect(page.locator("#step-title")).to_have_text("Paso 2 de 9")
                expect(page.locator("#step-location")).to_contain_text("Fuente: líneas ")
                assert page.locator("#step-location").inner_text() != first_source
                expect(page.locator("#step-title")).to_be_focused()
                expect(page.locator("#step-done")).not_to_be_checked()
                page.locator("#next-step").click()
                expect(page.locator("#step-title")).to_have_text("Paso 3 de 9")
                page.locator("#first-pending-step").click()
                expect(page.locator("#step-title")).to_have_text("Paso 2 de 9")
                expect(page.locator("#step-title")).to_be_focused()
                expect(page.locator("#step-done")).not_to_be_checked()
                expect(page.locator("#complete-next-step")).to_be_enabled()
                page.locator("#complete-next-step").click()
                expect(page.locator("#step-title")).to_have_text("Paso 3 de 9")
                expect(page.locator("#step-done")).not_to_be_checked()
                expect(page.locator("#step-progress")).to_contain_text("2 de 9")
                assert page.locator("#step-progress-bar").evaluate("(element) => element.value === 2 && element.max === 9")
                expect(page.locator('#step-picker option[value="2"]')).to_have_text("Paso 2 — completado")
                expect(page.locator("#step-title")).to_be_focused()
                page.locator("#previous").click()
                expect(page.locator("#step-title")).to_have_text("Paso 2 de 9")
                expect(page.locator("#step-done")).to_be_checked()
                expect(page.locator("#complete-next-step")).to_be_disabled()
                page.locator("#previous").click()
                expect(page.locator("#step-done")).to_be_checked()
                page.locator("#minutes").fill("0")
                page.locator("#seconds").fill("3")
                page.locator("#start-timer").click()
                page.locator("#pause-timer").click()
                expect(page.locator("#timer-status")).to_have_text("Pausado")
                page.locator("#resume-timer").click()
                expect(page.locator("#timer-status")).to_contain_text("Tiempo finalizado", timeout=8000)
                expect(page.locator("#step-title")).to_have_text("Paso 1 de 9")
                page.locator("#cancel-timer").click()
                expect(page.locator("#timer-status")).to_have_text("Inactivo")
                expect(page.locator("#reset-ingredients")).to_be_enabled()
                confirm_modal(page, "#reset-ingredients", False)
                expect(first).to_be_checked()
                expect(page.locator("#step-progress")).to_contain_text("2 de 9")
                page.locator("#ingredient-only-pending").check()
                confirm_modal(page, "#reset-ingredients", True)
                expect(first).not_to_be_checked()
                expect(page.locator("#ingredient-only-pending")).to_be_checked()
                expect(page.locator("#ingredients label.check-row").first).to_be_visible()
                expect(page.locator("#reset-ingredients")).to_be_disabled()
                expect(page.locator("#ingredients-heading")).to_be_focused()
                expect(page.locator("#step-progress")).to_contain_text("2 de 9")
                expect(page.locator("#step-done")).to_be_checked()
                assert page.locator("#ingredient-progress-bar").evaluate("(element) => element.value === 0")
                page.locator("#ingredient-only-pending").uncheck()
                for ingredient in page.locator("#ingredients label.check-row input").all():
                    ingredient.check()
                page.locator("#ingredient-only-pending").check()
                expect(page.locator("#ingredient-filter-empty")).to_be_visible()
                assert page.locator("#ingredients label.check-row:visible").count() == 0
                page.locator("#ingredient-only-pending").uncheck()
                expect(page.locator("#ingredient-filter-empty")).to_be_hidden()
                expect(page.locator("#reset-steps")).to_be_enabled()
                confirm_modal(page, "#reset-steps", False)
                expect(page.locator("#step-progress")).to_contain_text("2 de 9")
                expect(page.locator("#step-done")).to_be_checked()
                confirm_modal(page, "#reset-steps", True)
                expect(page.locator("#reset-steps")).to_be_disabled()
                expect(page.locator("#step-progress")).to_contain_text("0 de 9")
                expect(page.locator("#step-done")).not_to_be_checked()
                expect(page.locator('#step-picker option[value="1"]')).to_have_text("Paso 1 — pendiente")
                expect(page.locator('#step-picker option[value="2"]')).to_have_text("Paso 2 — pendiente")
                expect(page.locator("#step-title")).to_have_text("Paso 1 de 9")
                expect(page.locator("#step-progress-bar")).to_have_js_property("value", 0)
                expect(page.locator("#ingredient-progress-bar")).to_have_js_property(
                    "value", page.locator("#ingredients label.check-row").count())
                expect(page.locator("#timer-status")).to_have_text("Inactivo")
                expect(page.locator("#step-title")).to_be_focused()
                confirm_modal(page, "#reset-session", True)
                expect(first).not_to_be_checked()
                expect(page.locator("#step-done")).not_to_be_checked()
                expect(page.locator("#ingredient-only-pending")).not_to_be_checked()
                expect(page.locator("#ingredients label.check-row").first).to_be_visible()
                assert page.locator("#ingredient-progress-bar").evaluate("(element) => element.value === 0")
                assert page.locator("#step-progress-bar").evaluate("(element) => element.value === 0")
                expect(page.locator('#step-picker option[value="1"]')).to_have_text("Paso 1 — pendiente")
                first.check()
                page.reload()
                expect(page.locator("#assistant")).to_be_visible(timeout=15000)
                expect(page.locator("#ingredients input").first).not_to_be_checked()
                expect(page.locator("#timer-status")).to_have_text("Inactivo")
                # Matriz responsive de Chromium; no equivale a pruebas en dispositivos físicos.
                for width, height in [(320, 740), (390, 844), (768, 1024), (1280, 900)]:
                    page.set_viewport_size({"width": width, "height": height})
                    expect(page.locator("#assistant")).to_be_visible()
                    expect(page.locator("#ingredient-progress-bar")).to_be_visible()
                    expect(page.locator("#step-progress-bar")).to_be_visible()
                    expect(page.locator("#ingredient-filter-control")).to_be_visible()
                    expect(page.locator("#step-picker")).to_be_visible()
                    assert page.evaluate(
                        "document.documentElement.scrollWidth <= document.documentElement.clientWidth"
                    ), f"Desbordamiento horizontal a {width}px"
                    assert page.evaluate("""() => [...document.querySelectorAll(
                        '#ingredients-section, #steps-section, #preparation-feedback, #context'
                    )].every(element => element.getBoundingClientRect().width > 0)""")
                    for href in ["#ingredients-section", "#steps-section",
                                 "#preparation-feedback", "#context"]:
                        nav = page.locator(f'.assistant-section-nav a[href="{href}"]')
                        expect(nav).to_be_visible()
                        assert page.locator(href).count() == 1
                page.set_viewport_size({"width": 390, "height": 844})
                page.locator('.assistant-section-nav a[href="#steps-section"]').click()
                expect(page).to_have_url(base + "recipe-assistant.html?id=REC-0017#steps-section")
                expect(page.locator("#steps-section")).to_be_visible()
                page.locator("#step-picker").select_option("3")
                expect(page.locator("#step-title")).to_have_text("Paso 3 de 9")
                expect(page.locator("#step-title")).to_be_focused()
                page.locator("#source-link").click()
                assert page.url.startswith(base) and page.url.endswith(".html")
                expect(page.locator("h1").first).to_be_visible()
                page.set_viewport_size({"width": 1280, "height": 900})
                for identity, snippet in [("REC-0079", "lemon curd"), ("REC-573", "220–260 ml"),
                                          ("REC-0190", "700 g")]:
                    page.goto(url(identity))
                    expect(page.locator("#assistant")).to_be_visible(timeout=15000)
                    expect(page.locator("#recipe-title")).to_have_text(recipes[identity]["title"])
                    expect(page.locator("#context-text")).to_contain_text(snippet)
                    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
                    report["samples"].append(identity)
                # Verificación de escalado sobre una proyección real publicada.
                # Elegir una receta admisible sin fijar identificadores editoriales.
                scaling_candidate = None
                for candidate_id in sorted(manifest["recipes"]):
                    filename = hashlib.sha256(candidate_id.encode("utf-8")).hexdigest() + ".json"
                    candidate = json.loads((site / "recipe_assistant" / filename).read_bytes())
                    y = candidate.get("yield") or {}
                    if (y.get("unit") not in ("racion", "porcion") or
                            y.get("min") != y.get("max")):
                        continue
                    try:
                        original = int(y["min"])
                    except (ValueError, TypeError):
                        continue
                    if not 1 <= original <= 24 or str(original) != y["min"]:
                        continue
                    eligible = [entry for entry in candidate["ingredients"]
                                if entry["quantity"]["status"] == "exact"
                                and entry["quantity"]["approximate"] is False
                                and entry["quantity"]["min"] == entry["quantity"]["max"]
                                and entry["quantity"]["unit"] in ("g", "kg", "ml", "cl", "l")
                                and isinstance(entry["quantity"]["min"], str)
                                and re.fullmatch(r"(?:0|[1-9]\d*)(?:\.\d+)?", entry["quantity"]["min"])
                                and float(entry["quantity"]["min"]) > 0]
                    if eligible:
                        scaling_candidate = (candidate_id, candidate, original, len(eligible))
                        break
                assert scaling_candidate is not None, "No hay ninguna receta apta para verificar escalado"
                scale_id, scale_recipe, original, scaled_count = scaling_candidate
                page.goto(url(scale_id))
                expect(page.locator("#assistant")).to_be_visible(timeout=15000)
                expect(page.locator("#scaling-panel")).to_be_visible()
                expect(page.locator("#scaling-original")).to_have_text(str(original))
                assert page.locator("#scaling-preview li").count() == len(scale_recipe["ingredients"])
                expect(page.locator("#scaling-status")).to_contain_text("Raciones originales")
                expect(page.locator("#shopping-scaling-note")).to_contain_text("sin cantidades propuestas")
                assert page.locator("#scaling-preview li").filter(has_text=" → ").count() == 0
                assert page.locator("#scaling-preview li").filter(has_text="sin ajuste automático").count() == 0
                assert page.locator("#scaling-preview li").all_text_contents() == [
                    entry["raw"] for entry in scale_recipe["ingredients"]]
                shopping_before = page.locator("#shopping-selection label").all_text_contents()
                page.get_by_text("Seleccionar ingredientes para comprar", exact=True).click()
                page.locator("#shopping-selection input").first.check()
                expect(page.locator("#shopping-proposals")).to_contain_text("cantidades originales")
                expect(page.locator("#send-shopping")).to_be_enabled()
                expect(page.locator("#scaling-reset")).to_be_disabled()
                target = original + 1 if original < 24 else original - 1
                page.locator("#scaling-target").fill(str(target))
                expect(page.locator("#shopping-scaling-note")).to_contain_text(f"de {original} a {target} raciones")
                expect(page.locator("#shopping-scaling-note")).to_contain_text("revisarlas antes de guardarlas")
                # El recuento incluye masas, volúmenes, fracciones exactas
                # y unidades contables enteras; la muestra inicial es un mínimo.
                visible_scaled = page.locator("#scaling-preview li").filter(has_text=" → ").count()
                assert scaled_count <= visible_scaled <= len(scale_recipe["ingredients"])
                page.locator("#shopping-select-all").click()
                expect(page.locator("#shopping-proposals")).to_contain_text(
                    f"{visible_scaled} de {len(scale_recipe['ingredients'])} ingredientes con cantidad propuesta")
                expect(page.locator("#shopping-proposals")).to_contain_text(
                    f"{len(scale_recipe['ingredients']) - visible_scaled} requieren revisión manual")
                page.locator("#shopping-clear").click()
                expect(page.locator("#shopping-proposals")).to_contain_text("Selecciona ingredientes")
                page.locator("#shopping-selection input").first.check()
                expect(page.locator("#scaling-status")).to_contain_text(
                    f"{visible_scaled} de {len(scale_recipe['ingredients'])} cantidades ajustadas")
                assert page.locator("#shopping-selection label").all_text_contents() == shopping_before
                page.context.grant_permissions(["clipboard-read", "clipboard-write"])
                page.locator("#copy-scaling").click()
                expect(page.locator("#copy-scaling-status")).to_contain_text("Lista copiada")
                copied = page.evaluate("navigator.clipboard.readText()")
                assert scale_recipe["title"] in copied
                assert "raciones" in copied
                assert ("revisar manualmente" in copied) == (visible_scaled < len(scale_recipe["ingredients"]))
                expect(page.locator("#ingredients .scaled-ingredient-hint:visible")).to_have_count(visible_scaled)
                assert all("Adaptado: " in value for value in
                           page.locator("#ingredients .scaled-ingredient-hint:visible").all_text_contents())
                expect(page.locator("#scaling-reset")).to_be_enabled()
                page.locator("#scaling-reset").click()
                expect(page.locator("#scaling-target")).to_have_value(str(original))
                expect(page.locator("#scaling-target")).to_be_focused()
                expect(page.locator("#scaling-reset")).to_be_disabled()
                expect(page.locator("#scaling-status")).to_contain_text("Raciones originales")
                expect(page.locator("#ingredients .scaled-ingredient-hint:visible")).to_have_count(0)
                assert page.locator("#scaling-preview li").all_text_contents() == [
                    entry["raw"] for entry in scale_recipe["ingredients"]]
                assert page.locator("#shopping-selection label").all_text_contents() == shopping_before
                page.locator("#scaling-target").fill("0")
                expect(page.locator("#scaling-status")).to_contain_text("Indica entre 1 y 24")
                expect(page.locator("#shopping-scaling-note")).to_contain_text("Raciones no válidas")
                expect(page.locator("#shopping-proposals")).to_contain_text("Corrige las raciones")
                expect(page.locator("#send-shopping")).to_be_disabled()
                expect(page.locator("#scaling-reset")).to_be_enabled()
                expect(page.locator("#copy-scaling")).to_be_disabled()
                assert page.locator("#scaling-preview li").count() == 0
                expect(page.locator("#ingredients .scaled-ingredient-hint:visible")).to_have_count(0)
                page.locator("#scaling-reset").click()
                expect(page.locator("#scaling-status")).to_contain_text("Raciones originales")
                expect(page.locator("#send-shopping")).to_be_enabled()
                expect(page.locator("#scaling-reset")).to_be_disabled()
                page.reload()
                expect(page.locator("#scaling-target")).to_have_value(str(original))
                expect(page.locator("#scaling-status")).to_contain_text("Raciones originales")
                expect(page.locator("#ingredients .scaled-ingredient-hint:visible")).to_have_count(0)
                report["scaling_sample"] = scale_id
                # Proyección con referencias Markdown reales a fichas de despensa.
                linked_candidate = None
                for candidate_id in sorted(manifest["recipes"]):
                    filename = hashlib.sha256(candidate_id.encode("utf-8")).hexdigest() + ".json"
                    candidate = json.loads((site / "recipe_assistant" / filename).read_bytes())
                    for ingredient in candidate["ingredients"]:
                        matches = re.findall(
                            r"\[([^\]\n]+)\]\(\.\./(11_Despensa/[^)\n]+\.md)\)",
                            ingredient["raw"])
                        if matches:
                            linked_candidate = (candidate_id, ingredient, matches[0])
                            break
                    if linked_candidate:
                        break
                assert linked_candidate is not None, "No hay ingredientes con referencias a despensa"
                linked_id, linked_ingredient, (linked_name, linked_path) = linked_candidate
                page.goto(url(linked_id))
                expect(page.locator("#assistant")).to_be_visible(timeout=15000)
                position = linked_ingredient["position"]
                shopping = page.locator("#shopping-selection label").nth(position)
                original = linked_ingredient["raw"]
                assert "../11_Despensa/" in original
                assert "../11_Despensa/" not in shopping.inner_text()
                assert "[" + linked_name + "](" not in shopping.inner_text()
                expect(shopping).to_contain_text(linked_name)
                links = page.locator("#shopping-selection a.ingredient-source-link")
                assert links.count() > 0
                expected_href = linked_path.removesuffix(".md") + ".html"
                assert any(expected_href in link.get_attribute("href") for link in links.all())
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
                page.get_by_text("Seleccionar ingredientes para comprar", exact=True).click()
                expect(shopping).to_be_visible()
                source_link = page.locator("#shopping-selection .shopping-ingredient-entry").nth(position).locator("a.ingredient-source-link").first
                expect(source_link).to_be_visible()
                expect(source_link).to_contain_text("Ver ficha de " + linked_name)
                assert source_link.get_attribute("target") == "_blank"
                assert unquote(source_link.get_attribute("href")) == expected_href
                cooking_link = page.locator("#ingredients .cooking-ingredient-entry").nth(position).locator("a.ingredient-source-link").first
                expect(cooking_link).to_be_visible()
                assert unquote(cooking_link.get_attribute("href")) == expected_href
                cooking_checkbox = page.locator("#ingredients .cooking-ingredient-entry").nth(position).locator("input")
                cooking_checkbox.check()
                page.locator("#ingredient-only-pending").check()
                expect(cooking_link).to_be_hidden()
                page.locator("#ingredient-only-pending").uncheck()
                expect(cooking_link).to_be_visible()
                shopping.locator("input").check()
                expect(shopping.locator("input")).to_be_checked()
                report["linked_ingredient_sample"] = linked_id
                page.get_by_role("link", name="Volver al explorador").click()
                expect(page.locator("#title")).to_be_enabled(timeout=15000)
                for invalid in [url("REC-inexistente"), url("REC-0017", "0"*40)]:
                    page.goto(invalid)
                    expect(page.locator("#load-status")).to_contain_text("No se pudo abrir")
                    expect(page.locator("#assistant")).to_be_hidden()
                page.goto(base + "recipe-assistant.html?id=REC-0017")
                expect(page.locator("#assistant")).to_be_visible(timeout=15000)
                page.route("**/recipe_assistant/*.json", lambda route:
                           route.continue_() if route.request.url.endswith("manifest.json")
                           else route.fulfill(body="{}", content_type="application/json"))
                page.goto(url("REC-0017"))
                expect(page.locator("#load-status")).to_contain_text("Huella de receta incorrecta")
                expect(page.locator("#assistant")).to_be_hidden()
                assert not errors, errors
                browser.close()
        finally:
            server.shutdown()
            server.server_close()
            thread.join()
    return {**report, "passed": True, "browser": "Chromium",
            "checklist": True, "timer": True, "reload_reset": True, "invalid_data": True}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = exercise(args.site)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False))
