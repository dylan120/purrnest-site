#!/usr/bin/env python3

from html.parser import HTMLParser
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
PAGES = [ROOT / "index.html", ROOT / "privacy/index.html", ROOT / "support/index.html"]
EXPECTED = {
    "product": "PurrNest",
    "email": "dylan120liu@gmail.com",
    "copyright": "© 2026 Dylan Liu",
}
FORBIDDEN = [
    "Focus Pet Island",
    "Pocket Squeeze",
    "Event Voice Booth",
    "TODO",
    "PLACEHOLDER",
    "com.local",
    "com.dylanliu.purrnest",
]


class LinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "a":
            href = dict(attrs).get("href")
            if href:
                self.links.append(href)


def fail(message: str) -> None:
    print(f"ERROR: {message}")
    raise SystemExit(1)


for page in PAGES:
    if not page.is_file():
        fail(f"Missing required page: {page.relative_to(ROOT)}")
    text = page.read_text(encoding="utf-8")
    if "<meta name=\"viewport\"" not in text:
        fail(f"Missing viewport metadata: {page.relative_to(ROOT)}")
    if EXPECTED["product"] not in text or EXPECTED["copyright"] not in text:
        fail(f"Missing verified product or copyright fact: {page.relative_to(ROOT)}")
    for forbidden in FORBIDDEN:
        if forbidden.lower() in text.lower():
            fail(f"Forbidden placeholder or copied product fact '{forbidden}': {page.relative_to(ROOT)}")

    parser = LinkParser()
    parser.feed(text)
    for href in parser.links:
        if re.match(r"^(https?:|mailto:|#)", href):
            continue
        target = (page.parent / href).resolve()
        if target.is_dir():
            target = target / "index.html"
        if not target.is_file() or ROOT not in target.parents:
            fail(f"Broken local link '{href}' in {page.relative_to(ROOT)}")

all_text = "\n".join(page.read_text(encoding="utf-8") for page in PAGES)
if EXPECTED["email"] not in all_text:
    fail("Verified support email is missing")
for phrase in [
    "Restore Purchases",
    "Delete All Local Data",
    "iOS 17",
    "iOS 26",
    "Lifetime Premium",
    "next seven",
    "AlarmKit",
    "Apple Clock",
    "PurrNest Rise",
    "System Default",
    "Ringtone and Alerts",
    "Ten relaxing mini-games",
    "seven mini-games",
    "all nine sounds",
    "six current cat actions",
    "up to eight additional named Morning plans",
    "up to eight different alarm times on one date",
    "30 photo scenes",
    "No subscription",
]:
    if phrase not in all_text:
        fail(f"Required release fact is missing: {phrase}")

for stale_phrase in ["50 differentiated", "50 tactile", "47 games", "48 scenes", "Bubble Wrap", "crafted material toys", "seven material toys"]:
    if stale_phrase.lower() in all_text.lower():
        fail(f"Stale superseded product claim is present: {stale_phrase}")

css = ROOT / "assets/site.css"
if not css.is_file() or "prefers-reduced-motion" not in css.read_text(encoding="utf-8"):
    fail("Responsive/reduced-motion stylesheet is missing")

print("PurrNest site validation passed: 3 pages, verified facts, links, privacy, and support guidance.")
