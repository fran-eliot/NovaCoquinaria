"""Contraste de navegador CWI-03B sobre HTML generado."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright


def check(page, url):
    page.goto(url)
    page.locator("#start").click()
    for i, (case, mode) in enumerate([("T01", "manual"), ("T01", "assisted"),
                                       ("T02", "assisted"), ("T02", "manual")]):
        assert case in page.locator("#heading").inner_text()
        assert ("Manual" if mode == "manual" else "Asistido") in page.locator("#heading").inner_text()
        page.locator("#entry-a").check()
        page.locator("#entry-b").check()
        page.locator('[id="occ-a:6"]').check()
        second = "b:5" if case == "T01" else "b:6"
        page.locator(f'[id="occ-{second}"]').check()
        for field in ("identity", "lot", "scope"):
            page.locator("#"+field).check()
        if mode == "manual":
            for field, value in [("need", "4"), ("balance", "3"), ("refa", "a:6"), ("refb", second)]:
                page.locator("#"+field).fill(value)
        page.locator("#review").click()
        assert page.locator("#result").is_visible()
        assert "saldo declarado: 3" in page.locator("#summary").inner_text()
        assert len(page.locator("#summary p").all()) == 3
        report = json.loads(page.locator("#report").inner_text())
        assert report["results"][-1]["actions"] == (12 if mode == "manual" else 8), report
        assert report["results"][-1]["errors"] == 0
        page.locator("#next").click()
    assert all(abs(c["reduction"]-1/3)<0.00001 for c in report["comparisons"])
    page.locator("#order").select_option("B")
    page.locator("#start").click()
    page.locator("#review").click()
    assert "rechazadas" in page.locator("#count").inner_text()
    assert not page.locator("#result").is_visible()
    page.locator("#cancel").click()
    cancelled = json.loads(page.locator("#report").inner_text())["results"][0]
    assert cancelled["outcome"] == "cancelled" and cancelled["errors"] == 1
    assert page.locator("#heading").inner_text() == "T01 · Manual"
    assert page.evaluate("localStorage.length + sessionStorage.length") == 0
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--chromium", default=None)
    args = parser.parse_args()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=args.chromium)
        page = browser.new_page()
        report = check(page, args.html.resolve().as_uri())
        browser.close()
    report["evidence"] = "automated_browser_not_human"
    args.output.write_text(json.dumps(report, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
