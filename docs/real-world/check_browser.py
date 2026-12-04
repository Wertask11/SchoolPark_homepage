"""Run against a local static server. Requires Playwright for Python and Chromium."""

import argparse
import json
import time
from pathlib import Path
from urllib.parse import unquote, urlsplit

from playwright.sync_api import sync_playwright

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--port", default=8080, type=int)
parser.add_argument("--output", required=True, type=Path)
parser.add_argument("--chromium", default="/usr/bin/chromium")
args = parser.parse_args()
root = Path(__file__).resolve().parents[2]
base = f"http://127.0.0.1:{args.port}/"
args.output.mkdir(parents=True, exist_ok=True)
pages = sorted(p for p in root.glob("*.html") if "real-world.css" in p.read_text())
issues = []
times = []


def check_link(href, source):
    path = urlsplit(href)
    if path.scheme or path.netloc:
        return
    target = root / unquote(path.path) if path.path else root / source
    if not target.exists():
        issues.append(f"{source}: missing {href}")
    elif path.fragment and f'id="{unquote(path.fragment)}"' not in target.read_text():
        issues.append(f"{source}: missing anchor {href}")


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=args.chromium)
    page = browser.new_page(device_scale_factor=1)
    page.on("pageerror", lambda error: issues.append(f"{page.url}: {error}"))
    page.on(
        "console",
        lambda msg: (
            issues.append(f"{page.url}: {msg.text}") if msg.type == "error" else None
        ),
    )
    for width in [360, 390, 430, 768, 1024, 1440, 1920]:
        page.set_viewport_size({"width": width, "height": 900})
        for source in pages:
            start = time.monotonic()
            assert page.goto(base + source.name).ok
            times.append(time.monotonic() - start)
            assert page.locator("h1").count() == 1
            for selector in [
                "title",
                'meta[name="description"]',
                'meta[property="og:image"]',
            ]:
                assert page.locator(selector).count() == 1
            if page.evaluate("document.documentElement.scrollWidth > innerWidth"):
                issues.append(f"{source.name} at {width}px: overflow")
            if page.evaluate(
                "[...document.images].some(x => !x.complete || !x.naturalWidth)"
            ):
                issues.append(f"{source.name} at {width}px: missing image")
            if width == 360:
                for href in page.locator("a[href]").evaluate_all(
                    "(els) => els.map(x => x.getAttribute('href'))"
                ):
                    check_link(href, source.name)
            page.screenshot(
                path=args.output / f"{source.stem}-{width}.jpg",
                quality=70,
                full_page=width in [390, 1440],
            )
        if width <= 1100:
            page.goto(base)
            page.locator("summary").click()
            page.locator("details nav").get_by_text("事業", exact=True).click()
            assert page.url.endswith("business.html")
    page.goto(base + "partner-schools.html")
    page.locator('a[href^="contact.html#"]').click()
    assert unquote(page.locator(":target a").get_attribute("href")).endswith(
        "SchoolPark｜探究学習の導入"
    )
    browser.close()

result = dict(
    pages=[p.name for p in pages],
    views=len(times),
    issues=issues,
    max_local_load_s=round(max(times), 3),
)
(args.output / "results.json").write_text(
    json.dumps(result, ensure_ascii=False, indent=2)
)
print(json.dumps(result, ensure_ascii=False))
raise SystemExit(bool(issues))
