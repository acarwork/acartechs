"""Apply individually edited article bodies and retain original publication dates."""
from pathlib import Path
from html import escape
from html.parser import HTMLParser
from urllib.parse import urlsplit
from datetime import date
import json, re, math, hashlib

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / 'public'
SOURCE_OVERRIDES = {
    29: [('BTK · Merkezi Cihaz Kayıt Sistemi', 'https://tuketici.btk.gov.tr/merkezi-cihaz-kayit-sistemi'), ('e-Devlet · IMEI Kaydet', 'https://www.turkiye.gov.tr/btk-imei-kaydet')],
    32: [('GitHub · Desktop 3.6 sürüm notu', 'https://blog.github.com/changelog/2026-06-26-github-desktop-3-6-worktrees-and-deeper-copilot-integration/')],
    33: [('Google · Finance yenilikleri', 'https://blog.google/products-and-platforms/products/search/google-finance-updates-june-2026/'), ('Google · Finance yardım belgesi', 'https://support.google.com/websearch/answer/16490185')],
    37: [('Microsoft · Tüketici ESU programı', 'https://www.microsoft.com/en-us/windows/extended-security-updates')],
    45: [('OpenAI · Sağlık yanıtlarının geliştirilmesi', 'https://openai.com/index/improving-health-intelligence-in-chatgpt/')],
    47: [('Disney · Haziran 2026 arşivi', 'https://www.disneyplus.com/explore/articles/new-to-disney-plus-june-2026'), ('Disney · Avatar: Fire and Ash', 'https://movies.disney.com/avatar-fire-and-ash')],
    49: [('Google · Gemini 3.5 duyurusu', 'https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-5/')],
    62: [('Samsung · Sağlık takibi ve kullanım sınırları', 'https://www.samsung.com/us/support/owners/app/samsung-health')],
    69: [('Open Source Initiative · Lisans metinleri', 'https://opensource.org/licenses')],
    71: [('Google · Android’de Quick Share', 'https://support.google.com/android/answer/9286773?hl=tr')],
    86: [('Samsung · Galaxy Watch sağlık özelliklerinin kapsamı', 'https://www.samsung.com/ae/support/apps-services/is-the-galaxy-watch-a-medical-device/')],
    84: [('ABD Enerji Bakanlığı · Evde araç şarjı', 'https://afdc.energy.gov/fuels/electricity-charging-home')],
    103: [('IHS · Yazılım güncellemeleri ve CISA önerileri', 'https://www.ihs.gov/oit/security/ncsam2022/Updating-Your-Software/')],
    105: [('CISA · Çok aşamalı doğrulama', 'https://www.cisa.gov/sites/default/files/2024-09/Secure-Our-World-MFA-Tip-Sheet.pdf')],
    107: [('Ticaret Bakanlığı · Tüketici bilgi rehberi', 'https://tuketici.ticaret.gov.tr/yayinlar/tuketici-bilgi-rehberi/mesafeli-sozlesmeler-hakkinda-bilgilendirme')],
    108: [('Ticaret Bakanlığı · Mesafeli alışveriş bilgisi', 'https://tuketici.ticaret.gov.tr/yayinlar/tuketici-bilgi-rehberi/mesafeli-sozlesmeler-hakkinda-bilgilendirme')],
    123: [('Google · Quick Share ve AirDrop ile paylaşım', 'https://support.google.com/android/answer/9286773?hl=tr')],
    137: [('Apple · Şarj sınırı ve iyileştirilmiş şarj', 'https://support.apple.com/en-us/108055'), ('Apple · Sıcaklık yönetimi', 'https://support.apple.com/en-us/118431')],
    138: [('FTC · Ses taklidine dayalı acil durum dolandırıcılığı', 'https://consumer.ftc.gov/consumer-alerts/2023/03/scammers-use-ai-enhance-their-family-emergency-schemes')],
    127: [('Ticaret Bakanlığı · Mesafeli sözleşmeler', 'https://tuketici.ticaret.gov.tr/yayinlar/tuketici-bilgi-rehberi/mesafeli-sozlesmeler-hakkinda-bilgilendirme')],
    136: [('OSHA · Endüstriyel robot sistemlerinin güvenliği', 'https://www.osha.gov/otm/section-4-safety-hazards/chapter-4')],
    142: [('T.C. Cumhurbaşkanlığı · OECD Beceriler Zirvesi konuşma kaydı', 'https://www.youtube.com/watch?v=wc2Q3ZnZ208')],
}

path = ROOT / 'content/body-review.json'
reviews = json.loads(path.read_text('utf-8')) if path.exists() else {}
draft = ROOT / 'content/body-review-drafts.tsv'
if draft.exists():
    inventory = json.loads((ROOT / '.test-results/article-body-review.json').read_text('utf-8'))
    for line in draft.read_text('utf-8').splitlines():
        index, intro, h1, p1, h2, p2 = line.split('\t')
        source = inventory[int(index)]
        article_path = PUBLIC / source['id'] / 'index.html'
        article = article_path.read_text('utf-8')
        original_body = article[article.index('<div class="article-text">'):article.index('</div><aside', article.index('<div class="article-text">'))]
        links = list(dict.fromkeys(re.findall(r'href="(https?[^\"]+)"', original_body)))
        sources = SOURCE_OVERRIDES.get(int(index), [(urlsplit(u).netloc, u) for u in links if 'blogger.com/blog/post/edit/' not in u])
        reviews[source['id']] = {'intro': intro, 'sections': [[h1, p1], [h2, p2]], 'sources': sources, 'reviewed': '2026-12-08'}
    path.write_text(json.dumps(reviews, ensure_ascii=False, indent=2) + '\n', 'utf-8')

for slug, row in reviews.items():
    article_path = PUBLIC / slug / 'index.html'
    text = article_path.read_text('utf-8')
    body = row.get('html', '<p>' + escape(row.get('intro', '')) + '</p>')
    toc = ''
    for i, (heading, paragraph) in enumerate(row.get('sections', []), 1):
        anchor = f'bolum-{i}'
        body += f'<h2 id="{anchor}">{escape(heading)}</h2><p>{escape(paragraph)}</p>'
        toc += f'<a class="side-link" href="#{anchor}">{escape(heading)}</a>'
    if row.get('html'):
        for anchor, heading in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body, re.S):
            toc += f'<a class="side-link" href="#{escape(anchor, quote=True)}">{re.sub("<[^>]*>", "", heading)}</a>'
    if row.get('sources'):
        body += '<div class="source-note"><b>Kaynaklar</b>' + ''.join(f'<a href="{escape(url, quote=True)}" target="_blank" rel="noopener">{escape(label)}</a>' for label, url in row['sources']) + '</div>'
    reviewed_date = date.fromisoformat(row["reviewed"])
    months = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
    visible_reviewed = f'{reviewed_date.day} {months[reviewed_date.month - 1]} {reviewed_date.year}'
    body += f'<p class="article-note" data-reviewed="{row["reviewed"]}">İçerik {visible_reviewed}’da gözden geçirildi.</p>'
    text, count = re.subn(r'(<div class="article-text">).*?(</div><aside)', lambda m: m[1] + body + m[2], text, count=1, flags=re.S)
    assert count == 1, slug
    text = re.sub(r'<section class="side-panel"><h2>Bu yazıda</h2>.*?</section>', lambda m: '<section class="side-panel"><h2>Bu yazıda</h2>' + toc + '</section>', text, count=1, flags=re.S)
    if row.get('kind') in {'Haber', 'Rehber', 'Yorum'}:
        text = re.sub(r'(<header class="article-intro">).*?(</header>)', lambda m: re.sub(r'<span>(?:Haber|Rehber|Yorum)</span>', '<span>'+row['kind']+'</span>', m[0]), text, count=1, flags=re.S)
    words = len(re.sub('<[^>]*>', ' ', body).split())
    text = re.sub(r'<span>\d+ dk okuma</span>', f'<span>{max(1, math.ceil(words / 180))} dk okuma</span>', text, count=1)
    article_path.write_text(text, 'utf-8')
print('Individually reviewed article bodies:', len(reviews))

class BodyText(HTMLParser):
    def __init__(self):
        super().__init__(); self.depth = 0; self.parts = []
    def handle_starttag(self, tag, attrs):
        if tag == 'div' and (self.depth or dict(attrs).get('class') == 'article-text'):
            self.depth += 1
    def handle_endtag(self, tag):
        if self.depth and tag in ('p', 'h2', 'h3', 'li'): self.parts.append('\n')
        if tag == 'div' and self.depth: self.depth -= 1
    def handle_data(self, text):
        if self.depth: self.parts.append(text)

summary_path = ROOT / 'content/summary-review.json'
summary_review = json.loads(summary_path.read_text('utf-8'))
for row in summary_review['changes']:
    if row['id'] not in reviews: continue
    parser = BodyText()
    parser.feed((PUBLIC / row['id'] / 'index.html').read_text('utf-8'))
    body_text = '\n'.join(' '.join(line.split()) for line in ''.join(parser.parts).splitlines() if line.strip())
    row['reviewedBodySha256'] = hashlib.sha256(body_text.encode()).hexdigest()
summary_path.write_text(json.dumps(summary_review, ensure_ascii=False, indent=2) + '\n', 'utf-8')
