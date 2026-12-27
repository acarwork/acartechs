#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Export public/data/live-feed.json from published static article pages.

Usage:
  python scripts/export_live_feed.py
  python scripts/export_live_feed.py --public public --out public/data/live-feed.json

Wire-in:
  - npm run export:live-feed
  - GitHub Actions (auto on content push)
  - Call after adding/updating any article under public/<slug>/
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from html import unescape
from pathlib import Path

TR = timezone(timedelta(hours=3))
WORKER = Path(__file__).resolve().parents[1] / 'src' / 'worker.js'
REDIRECT_PATHS = {a for a, b in re.findall(r"\['(/[^']+)', '(/[^']+)'\]", WORKER.read_text(encoding='utf-8'))} if WORKER.exists() else set()

SKIP_DIRS = {
    "assets",
    "data",
    "wp-content",
    "wp-includes",
    "wp-json",
    "wp-admin",
    "cdn-cgi",
    # category / static / tools
    "oyun",
    "yazilim",
    "yapay-zeka",
    "teknoloji",
    "mobil",
    "bilgisayar",
    "sinema-dizi",
    "haberler",
    "rehberler",
    "marketpos",
    "indir",
    "uygulamalar",
    "hakkimizda",
    "kunye",
    "yazar",
    "yayin-ilkeleri",
    "iletisim",
    "gizlilik-politikasi",
    "cerez-politikasi",
    "kullanim-sartlari",
    "pdf-birlestirici",
    "pdf-word-excel-donusturucu",
    "gorselden-metne-ocr",
    "format-donusturucu",
    "gorsel-sikistirici",
    "kelime-karakter-sayici",
}

CAT_RULES: list[tuple[re.Pattern[str], str, str]] = [
    (re.compile(r"xbox|playstation|game-pass|oyun|nintendo|steam|halo|espor|e-spor", re.I), "oyun", "Oyun"),
    # GitHub / Copilot / IDE tools = Yazılım (before generic AI keywords)
    (re.compile(r"github|copilot|vscode|visual-studio|yazilim|kodlama|api-|developer|android-studio", re.I), "yazilim", "Yazılım"),
    (re.compile(r"yapay-zeka|chatgpt|openai|gemini|claude|siri|litert", re.I), "yapay-zeka", "Yapay Zeka"),
    (re.compile(r"samsung|android|iphone|ios|telefon|pixel|galaxy|mobil", re.I), "mobil", "Mobil"),
    (re.compile(r"laptop|bilgisayar|windows|ssd|mini-pc|dizustu", re.I), "bilgisayar", "Bilgisayar"),
    (re.compile(r"netflix|disney|dizi|film|sinema|fragman|prime-video", re.I), "sinema-dizi", "Sinema-Dizi"),
]

LABEL_HINTS = [
    ("Yapay Zeka", "yapay-zeka"),
    ("Yazılım", "yazilim"),
    ("Yazilim", "yazilim"),
    ("Oyun", "oyun"),
    ("Mobil", "mobil"),
    ("Teknoloji", "teknoloji"),
    ("Bilgisayar", "bilgisayar"),
    ("Sinema-Dizi", "sinema-dizi"),
    ("Sinema", "sinema-dizi"),
]

TR_MONTHS = {
    "ocak": 1,
    "subat": 2,
    "şubat": 2,
    "mart": 3,
    "nisan": 4,
    "mayis": 5,
    "mayıs": 5,
    "haziran": 6,
    "temmuz": 7,
    "agustos": 8,
    "ağustos": 8,
    "eylul": 9,
    "eylül": 9,
    "ekim": 10,
    "kasim": 11,
    "kasım": 11,
    "aralik": 12,
    "aralık": 12,
}

TR_DATE_RE = re.compile(
    r"(\d{1,2})\s+"
    r"(Ocak|Şubat|Subat|Mart|Nisan|Mayıs|Mayis|Haziran|Temmuz|Ağustos|Agustos|"
    r"Eylül|Eylul|Ekim|Kasım|Kasim|Aralık|Aralik)\s+"
    r"(20\d{2})",
    re.I,
)


def clean(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text or "")
    text = unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def parse_tr_date(text: str) -> datetime | None:
    m = TR_DATE_RE.search(text or "")
    if not m:
        return None
    day = int(m.group(1))
    month = TR_MONTHS.get(m.group(2).lower())
    year = int(m.group(3))
    if not month:
        return None
    try:
        return datetime(year, month, day, 12, 0, 0, tzinfo=TR)
    except ValueError:
        return None


def guess_category(slug: str, html: str) -> tuple[str, str]:
    own = re.search(r'<header class="article-intro">(.*?)</header>', html, re.S)
    if own:
        match = re.search(r'class="category" href="/([^/]+)/"[^>]*>(.*?)</a>', own.group(1), re.S)
        if match:
            return match.group(1), clean(match.group(2))
    html = re.sub(r'<nav\b.*?</nav>', '', html, flags=re.S)
    for label, cat in LABEL_HINTS:
        if re.search(rf">\s*{re.escape(label)}\s*<", html[:12000]):
            return cat, label.replace("Yazilim", "Yazılım")
    for rx, cat, label in CAT_RULES:
        if rx.search(slug) or rx.search(html[:4000]):
            return cat, label
    return "haberler", "Haberler"


def parse_article(path: Path) -> dict | None:
    slug = path.parent.name
    if slug in SKIP_DIRS or slug.startswith(".") or f'/{slug}/' in REDIRECT_PATHS:
        return None

    try:
        html = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None

    # Pages explicitly held for editorial rewrite must not re-enter public
    # listings, search, or the sitemap until their bodies are ready.
    robots = re.search(r'<meta\s+name="robots"\s+content="([^"]+)"', html, re.I)
    if robots and re.search(r"\bnoindex\b", robots.group(1), re.I):
        return None

    # Real single-article pages use this meta block (category pages don't).
    is_single = "acartechs-single-meta" in html or "acartechs-single" in html or 'class="article-text"' in html
    if not is_single:
        # Still allow classic WP time tags
        if not re.search(r"<time[^>]*datetime=", html, re.I):
            return None

    dt: datetime | None = None
    date_label = ""

    time_m = re.search(
        r'<time[^>]*datetime="([^"]+)"[^>]*>(.*?)</time>',
        html,
        re.I | re.S,
    )
    if time_m:
        date_raw = time_m.group(1)
        date_label = clean(time_m.group(2)) or date_raw[:10]
        try:
            iso_full = date_raw
            if "T" not in iso_full:
                iso_full = f"{date_raw[:10]}T12:00:00+03:00"
            elif iso_full.endswith("Z"):
                iso_full = iso_full.replace("Z", "+00:00")
            dt = datetime.fromisoformat(iso_full)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=TR)
        except ValueError:
            dt = None

    if dt is None:
        meta_t = re.search(
            r'property="article:published_time"\s+content="([^"]+)"',
            html,
            re.I,
        )
        if meta_t:
            try:
                raw = meta_t.group(1)
                if raw.endswith("Z"):
                    raw = raw.replace("Z", "+00:00")
                if "T" not in raw:
                    raw = f"{raw[:10]}T12:00:00+03:00"
                dt = datetime.fromisoformat(raw)
                if dt.tzinfo is None:
                    dt = dt.replace(tzinfo=TR)
                date_label = dt.strftime("%d %B %Y")
            except ValueError:
                dt = None

    if dt is None:
        # Turkish visible date in single meta: "21 Temmuz 2026"
        meta_block = re.search(
            r'class="acartechs-single-meta"[^>]*>([\s\S]{0,800}?)</div>',
            html,
            re.I,
        )
        hay = meta_block.group(1) if meta_block else html[:12000]
        dt = parse_tr_date(hay)
        if dt:
            m = TR_DATE_RE.search(hay)
            date_label = m.group(0) if m else dt.date().isoformat()

    # Undated archive articles remain searchable without inventing publication dates.
    if dt is None and 'class="article-text"' not in html:
        return None
    date = dt.astimezone(TR).date().isoformat() if dt else ""

    title_m = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.I | re.S)
    if title_m:
        title = clean(title_m.group(1))
    else:
        title_m = re.search(r'property="og:title"\s+content="([^"]+)"', html, re.I)
        title = clean(title_m.group(1)) if title_m else ""
        title = re.sub(r"\s*[–-]\s*AcarTechs\s*$", "", title, flags=re.I).strip()
    if not title or len(title) < 8:
        return None

    desc_m = re.search(r'name="description"\s+content="([^"]+)"', html, re.I)
    if not desc_m:
        desc_m = re.search(r'property="og:description"\s+content="([^"]+)"', html, re.I)
    if not desc_m:
        # first paragraph after h1
        desc_m = re.search(r"<h1[^>]*>[\s\S]*?</h1>\s*<p>(.*?)</p>", html, re.I)
    excerpt = clean(desc_m.group(1))[:240] if desc_m else ""

    # Prefer the marked cover, regardless of attribute order. Article templates
    # commonly put style/size attributes between class and src.
    image = ""
    cover_tag = re.search(
        r'<img\b(?=[^>]*\bclass=["\'][^"\']*\barticle-cover\b(?!-backdrop)[^"\']*["\'])[^>]*>',
        html,
        re.I,
    )
    if cover_tag:
        src_m = re.search(r'\b(?:src|data-src)=["\']([^"\']+)', cover_tag.group(0), re.I)
        image = unescape(src_m.group(1)) if src_m else ""

    # New stories should also work when their first image is in the standard
    # article visual but the authoring template omitted the optional class.
    if not image:
        visual_m = re.search(
            r'<figure\b[^>]*class=["\'][^"\']*\barticle-visual\b[^"\']*["\'][^>]*>([\s\S]*?)</figure>',
            html,
            re.I,
        )
        if visual_m:
            img_tag = re.search(r'<img\b[^>]*>', visual_m.group(1), re.I)
            if img_tag:
                src_m = re.search(r'\b(?:src|data-src)=["\']([^"\']+)', img_tag.group(0), re.I)
                image = unescape(src_m.group(1)) if src_m else ""

    # Legacy pages without an article-text wrapper can still use their social
    # preview or local WordPress cover as a fallback.
    if not image and 'class="article-text"' not in html:
        img_m = re.search(r'property="og:image"\s+content="([^"]+)"', html, re.I)
        if img_m:
            candidate = unescape(img_m.group(1))
            if not candidate.endswith("/brand-cover.png"):
                image = candidate
    if not image and 'class="article-text"' not in html:
        img_m = re.search(r'<img[^>]+src="(/wp-content/uploads/[^"]+)"', html, re.I)
        image = unescape(img_m.group(1)) if img_m else ""
    if image.startswith("http"):
        image_host = re.match(r"^https?://([^/]+)", image, re.I)
        if image_host and image_host.group(1).lower() in {"acartechs.com", "www.acartechs.com"}:
            image = re.sub(r"^https?://[^/]+", "", image)

    cat, cat_label = guess_category(slug, html)

    return {
        "id": slug,
        "title": title,
        "url": f"/{slug}/",
        "category": cat,
        "categoryLabel": cat_label,
        "date": date,
        "iso": dt.astimezone(TR).isoformat(timespec="seconds") if dt else "",
        "excerpt": excerpt,
        "image": image,
        "_sort": dt.timestamp() if dt else 0,
    }


def export_feed(public: Path, out: Path, limit: int = 500, write: bool = True) -> dict:
    items: list[dict] = []
    for index in public.glob("*/index.html"):
        item = parse_article(index)
        if item:
            items.append(item)

    items.sort(key=lambda x: (-x["_sort"], x["id"]))
    items = items[:limit]
    for it in items:
        it.pop("_sort", None)

    tools = []
    for slug in ['kelime-karakter-sayici', 'format-donusturucu', 'gorsel-sikistirici', 'pdf-birlestirici', 'pdf-word-excel-donusturucu', 'gorselden-metne-ocr']:
        tool_path = public / slug / 'index.html'
        if not tool_path.exists():
            continue
        text = tool_path.read_text(encoding='utf-8')
        title = re.search(r'<h1[^>]*>(.*?)</h1>', text, re.S)
        description = re.search(r'<meta name="description" content="([^"]+)"', text)
        if title and description:
            tools.append({'id': slug, 'title': clean(title.group(1)), 'url': f'/{slug}/', 'category': 'uygulamalar', 'categoryLabel': 'Araç', 'date': '', 'excerpt': clean(description.group(1)), 'image': ''})

    payload = {
        "updatedAt": datetime.now(TR).isoformat(timespec="seconds"),
        "items": items,
        "tools": tools,
    }

    if out.exists():
        try:
            previous = json.loads(out.read_text(encoding="utf-8"))
            if previous.get("items") == items and previous.get("tools") == tools:
                payload["updatedAt"] = previous.get("updatedAt", payload["updatedAt"])
        except (OSError, json.JSONDecodeError):
            pass

    out.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    if write:
        out.write_text(text, encoding="utf-8")
    return payload


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Export AcarTechs live-feed.json")
    parser.add_argument(
        "--public",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "public",
        help="Public site root",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Output JSON path (default: public/data/live-feed.json)",
    )
    parser.add_argument("--limit", type=int, default=500)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit 1 if output would change (CI drift check)",
    )
    args = parser.parse_args(argv)

    public = args.public.resolve()
    out = (args.out or (public / "data" / "live-feed.json")).resolve()

    if not public.is_dir():
        print(f"public dir not found: {public}", file=sys.stderr)
        return 2

    if args.check and out.exists():
        old = out.read_text(encoding="utf-8")
    else:
        old = None

    payload = export_feed(public, out, limit=args.limit, write=not args.check)
    print(f"{'Checked' if args.check else 'Wrote'} {out} ({len(payload['items'])} items)")
    if payload["items"]:
        print("latest:", payload["items"][0]["title"][:80])

    if args.check:
        try:
            old_data = json.loads(old) if old else {}
            old_items = old_data.get("items")
        except json.JSONDecodeError:
            old_items = None
            old_data = {}
        old_tools = old_data.get("tools")
        if old_items != payload["items"] or old_tools != payload["tools"]:
            print("live-feed items drifted", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
