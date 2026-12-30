"""Offline integration checks for StampDock by vbqu."""
import os
from pathlib import Path

from playwright.sync_api import sync_playwright


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM"))
    p = browser.new_page(offline=True, timezone_id="Europe/Prague",
                         viewport={"width": 1180, "height": 830})
    errors = []
    p.on("pageerror", lambda e: errors.append(str(e)))
    p.set_default_timeout(4000)
    p.goto(Path(__file__).resolve().with_name("index.html").as_uri())
    assert not errors, errors
    if os.getenv("SCREENSHOT"):
        p.screenshot(path="preview.png", full_page=True)
    p.set_viewport_size({"width": 360, "height": 800})
    assert p.evaluate("document.body.scrollWidth <= innerWidth")
    def out():
        return p.input_value("#out")

    p.fill('#when','2026-03-29T02:30')
    assert not out()
    p.select_option('#zone',label='UTC')
    p.fill('#when','2026-01-01T00:00')
    assert '<t:1767225600:F>' in out() and '<t:1767231000:f>' in out()
    p.fill('#duration','0')
    assert not out()
    p.fill('#duration','60')
    assert '<t:1767229200:f>' in out()

    with p.expect_download() as save:
        p.click('#save')
    assert save.value.path().read_text(encoding="utf-8")==out()

    assert not errors, errors
    browser.close()
    print("StampDock passed")
