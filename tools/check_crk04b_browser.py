"""Recorridos de conocimiento sobre el portal construido, bajo un subdirectorio."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import threading
from playwright.sync_api import sync_playwright, expect


def exercise(site):
    raw = json.loads((site/"culinary_knowledge.json").read_bytes())
    with TemporaryDirectory() as tmp:
        shutil.copytree(site,Path(tmp)/"NovaCoquinaria")
        server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=tmp))
        thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
        try:
            with sync_playwright() as p:
                browser=p.chromium.launch()
                for width in (1280,390):
                    page=browser.new_page(viewport={"width":width,"height":844})
                    requests=[];errors=[]
                    page.on("request",lambda req: requests.append(req.url) if "culinary_knowledge.json" in req.url else None)
                    page.on("pageerror",lambda e: errors.append(str(e)))
                    page.goto(f"http://127.0.0.1:{server.server_port}/NovaCoquinaria/culinary-explorer.html")
                    expect(page.locator("#mode-knowledge")).to_be_enabled()
                    expect(page.locator("#results article").first).to_be_visible()
                    page.locator("#title").fill("arroz")
                    page.get_by_role("button",name="Buscar",exact=True).click()
                    expect(page.locator("#results article").first).to_be_visible()
                    assert not requests
                    page.locator("#mode-knowledge").click()
                    expect(page.locator("#knowledge-search")).to_be_enabled()
                    expect(page.locator("#knowledge-kind")).to_be_enabled()
                    expect(page.locator("#knowledge-status")).to_contain_text(str(len(raw["nodes"]))+" documentos")
                    assert len(requests)==1
                    page.locator("#knowledge-kind").select_option("tecnica")
                    expect(page.locator("#knowledge-status")).to_contain_text(str(raw["inventory"]["tecnica"])+" documentos")
                    page.locator("#knowledge-kind").select_option("plantilla")
                    expect(page.locator("#knowledge-status")).to_contain_text(str(raw["inventory"]["plantilla"])+" documentos")
                    page.locator("#knowledge-kind").select_option("receta")
                    page.locator("#knowledge-search").fill("PLA-0213")
                    expect(page.locator("#knowledge-kind")).to_have_value("")
                    page.get_by_role("button",name="Consultar PLA-0213").click()
                    expect(page.locator("#knowledge-detail-heading")).to_be_focused()
                    expect(page.locator("[data-direction=incoming]")).to_contain_text("Sin referencias")
                    expect(page.locator("[data-direction=outgoing]")).to_contain_text("REC-0158")
                    evidence=page.locator("[data-direction=outgoing] summary").first
                    evidence.focus();page.keyboard.press("Enter")
                    expect(page.locator("[data-direction=outgoing] details").first).to_have_attribute("open","")
                    outgoing=page.locator("[data-direction=outgoing] article > details").first
                    expect(outgoing.locator("a").first).to_have_attribute("href",raw["nodes"]["PLA-0213"]["href"])
                    expect(outgoing.locator("a").nth(1)).to_have_attribute("href",raw["nodes"]["REC-0158"]["href"])
                    page.locator("[data-direction=outgoing]").get_by_role("button",name="Consultar REC-0158").click()
                    expect(page.locator("[data-direction=incoming]")).to_contain_text("PLA-0213")
                    expect(page.locator("[data-direction=outgoing]")).not_to_contain_text("PLA-0213")
                    href=page.get_by_role("link",name="Abrir documento original").get_attribute("href")
                    assert page.request.get(f"http://127.0.0.1:{server.server_port}/NovaCoquinaria/{href}").ok
                    page.locator("#knowledge-kind").select_option("")
                    page.locator("#knowledge-search").fill("curry verde de pollo")
                    expect(page.get_by_role("button",name="Consultar REC-0023")).to_be_visible()
                    expect(page.get_by_role("button",name="Consultar REC-0071")).to_be_visible()
                    page.locator("#knowledge-search").fill("PLA-0012")
                    page.get_by_role("button",name="Consultar PLA-0012").click()
                    expect(page.locator("[data-direction=incoming]")).to_contain_text("2 documentos · 3 enlaces")
                    evidence=page.locator("[data-direction=incoming] article > details").first
                    evidence.locator("summary").first.click()
                    link=evidence.get_by_role("link",name="Salsa teriyaki base")
                    expect(link).to_have_attribute("href",raw["nodes"]["PLA-0012"]["href"])
                    expect(link).to_be_visible()
                    origin=evidence.get_by_role("link",name="Caballa japonesa (REC-0009)",exact=True)
                    expect(origin).to_have_attribute("href",raw["nodes"]["REC-0009"]["href"])
                    expect(origin).to_be_visible()
                    expect(evidence.locator("pre")).not_to_be_visible()
                    evidence.get_by_text("Ver fragmento Markdown original",exact=True).click()
                    expect(evidence.locator("pre")).to_contain_text("[Salsa teriyaki base]")
                    expect(evidence).to_contain_text(raw["nodes"]["REC-0009"]["path"])
                    page.locator("#knowledge-search").fill("arroz de calabaza")
                    expect(page.get_by_role("button",name="Consultar REC-0158")).to_be_visible()
                    page.locator("#knowledge-search").fill("PLA-0014")
                    page.get_by_role("button",name="Consultar PLA-0014").click()
                    expect(page.locator("[data-direction=incoming]")).to_contain_text("Sin referencias")
                    expect(page.locator("[data-direction=outgoing]")).to_contain_text("Sin referencias")
                    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
                    page.locator("#knowledge-search").fill("REC-no-existe")
                    expect(page.locator("#knowledge-status")).to_have_text("Sin resultados de conocimiento.")
                    page.locator("#mode-recipes").click()
                    expect(page.locator("#title")).to_have_value("arroz")
                    expect(page.locator("#results article").first).to_be_visible()
                    assert not errors,errors
                    page.close()
                for invalid in ("network","json","commit","version","path","index"):
                    page=browser.new_page()
                    def intercept(route):
                        if invalid=="network":route.abort()
                        elif invalid=="json":route.fulfill(status=200,body="{")
                        else:
                            from copy import deepcopy
                            changed=deepcopy(raw)
                            if invalid=="commit":changed["source_commit"]="0"*40
                            elif invalid=="version":changed["crk_version"]="invalid"
                            elif invalid=="path":changed["nodes"]["PLA-0213"]["href"]="../../evil.html"
                            else:changed["index"]["PLA-0213"]["outgoing"]=[]
                            route.fulfill(json=changed)
                    page.route("**/culinary_knowledge.json",intercept)
                    page.goto(f"http://127.0.0.1:{server.server_port}/NovaCoquinaria/culinary-explorer.html")
                    expect(page.locator("#mode-knowledge")).to_be_enabled()
                    page.locator("#mode-knowledge").click()
                    expect(page.locator("#knowledge-status")).to_contain_text("No se pudo cargar")
                    expect(page.locator("#knowledge-controls")).to_have_attribute("disabled","")
                    expect(page.locator("#knowledge-search")).to_be_disabled()
                    expect(page.locator("#knowledge-kind")).to_be_disabled()
                    page.locator("#mode-recipes").click()
                    expect(page.locator("#results article").first).to_be_visible()
                    page.close()
                browser.close()
        finally:
            server.shutdown();server.server_close()
    print("CRK-04B: recorridos y aislamiento correctos")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site",type=Path,required=True)
    exercise(parser.parse_args().site)
