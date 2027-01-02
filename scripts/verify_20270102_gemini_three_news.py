from pathlib import Path
import json
import re

root = Path(__file__).resolve().parents[1] / "public"
slugs = [
    "agility-robotics-digit-5-ces-2027-prototip-demo",
    "lg-display-97-inc-oled-panel-ces-2027-parlaklik-iddiasi",
    "lg-innotek-robot-kamera-palm-kamera-sensor-ces-2027",
]
pages = [root / "index.html", root / "haberler/index.html", root / "teknoloji/index.html"]
sitemap = (root / "wp-sitemap.xml").read_text("utf-8")
feed = json.loads((root / "data/live-feed.json").read_text("utf-8"))
feed_slugs = {item.get("id") for item in feed.get("items", []) if isinstance(item, dict)}

for slug in slugs:
    path = root / slug / "index.html"
    html = path.read_text("utf-8")
    image = re.search(r'<img class="article-cover" src="(/[^\"]+)"', html)
    assert re.search(r"<h1[^>]*>.+?</h1>", html, re.S), f"missing H1: {slug}"
    assert "<figcaption>" in html, f"missing image credit: {slug}"
    assert image and (root / image.group(1).lstrip("/")).is_file(), f"missing cover: {slug}"
    assert f"https://acartechs.com/{slug}/" in sitemap, f"missing sitemap URL: {slug}"
    assert slug in feed_slugs, f"missing search/live feed entry: {slug}"
    for listing in pages:
        assert f'href="/{slug}/"' in listing.read_text("utf-8"), f"missing listing link: {slug} in {listing}"
    print(f"OK {slug}: article, credited cover, homepage/archive/category, sitemap and live feed")
