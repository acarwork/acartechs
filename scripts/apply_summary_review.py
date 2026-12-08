"""Apply reviewed article titles and summaries without changing publication dates."""
from pathlib import Path
from html import escape, unescape
import json
import re
from export_live_feed import parse_article

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / 'public'
review = json.loads((ROOT / 'content/summary-review.json').read_text('utf-8'))
changes = {x['id']: x for x in review['changes']}
for slug, row in changes.items():
    path = PUBLIC / slug / 'index.html'
    text = path.read_text('utf-8')
    before = parse_article(path)
    assert before and before['date'] == row['originalDate'], slug
    title, summary = escape(row['title']), escape(row['summary'], quote=True)
    text = re.sub(r'<title>.*?</title>', lambda m: '<title>' + title + ' · Acartechs</title>', text, count=1)
    text = re.sub(r'<meta name="description" content="[^"]*"', lambda m: '<meta name="description" content="' + summary + '"', text, count=1)
    text = re.sub(r'<h1[^>]*>.*?</h1>', lambda m: '<h1>' + title + '</h1>', text, count=1, flags=re.S)
    text, count = re.subn(r'(<header class="article-intro">.*?</h1>\s*)<p>.*?</p>', lambda m: m.group(1) + '<p>' + escape(row['summary']) + '</p>', text, count=1, flags=re.S)
    assert count == 1, (slug, 'article introduction not found')
    path.write_text(text, 'utf-8')
    after = parse_article(path)
    assert after['date'] == before['date'] and after['title'] == row['title'] and after['excerpt'] == row['summary'], slug

# Related-story links can occur on any article, outside regenerated lists.
for path in PUBLIC.rglob('index.html'):
    text = path.read_text('utf-8')
    def update_link(match):
        row = changes.get(match.group(2))
        if row and unescape(match.group(3)).strip():
            return match.group(1) + escape(row['title']) + '</a>'
        return match.group(0)
    text = re.sub(r'(<a\b[^>]*href="(?:https://acartechs.com)?/([a-z0-9-]+)/"[^>]*>)([^<]*)</a>', update_link, text)
    def update_nested_heading(match):
        row = changes.get(match.group(2))
        if row and '<h3' in match.group(3):
            inner = re.sub(r'<h3\b[^>]*>.*?</h3>', lambda m: '<h3>' + escape(row['title']) + '</h3>', match.group(3), flags=re.S)
            return match.group(1) + inner + '</a>'
        return match.group(0)
    text = re.sub(r'(<a\b[^>]*href="(?:https://acartechs.com)?/([a-z0-9-]+)/"[^>]*>)(.*?)</a>', update_nested_heading, text, flags=re.S)
    path.write_text(text, 'utf-8')
print('Applied reviewed titles and summaries:', len(changes), '; publication dates preserved')
