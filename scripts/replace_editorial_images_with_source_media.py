"""Replace six repetitive editorial covers with original source media."""
from pathlib import Path
import re

PUBLIC = Path(__file__).resolve().parents[1] / "public"
ITEMS = {
    "hollanda-meta-akilli-gozluk-satis-yasagi-mahkeme-karari": (
        "/assets/magazine/meta-smart-glasses-dutch-ruling.svg",
        "/assets/magazine/meta-smart-glasses-photo.jpg", 1200, 675,
        "Ray-Ban Meta akıllı gözlüklerini takan üç kişi",
        "Fotoğraf: Meta Newsroom.",
    ),
    "instagram-hesabi-nasil-dondurulur-ve-kalici-silinir": (
        "/assets/magazine/instagram-deactivate-delete-guide.svg",
        "/assets/magazine/instagram-accounts-center-meta.png", 960, 836,
        "Meta Accounts Center uygulama ekranında hesap ayarları menüsü",
        "Ekran görüntüsü: Meta Newsroom (2023). Menü adı ve görünümü güncellenmiş olabilir.",
    ),
    "openai-eim1-ajanlari-yaratici-davranis-guvenlik-olayi": (
        "/assets/magazine/openai-eim1-agents.svg",
        "/assets/magazine/openai-eim1-incident-artifact.webp", 1000, 642,
        "OpenAI’ın EIM-1 raporunda paylaşılan sanal oyun sahnesinde uçan turna kuşu ve karakterler",
        "Görsel: OpenAI — EIM-1 ajan oturumunda oluşturulan sanal oyun sahnesi.",
    ),
    "tencent-hy41-flash-acik-agirlikli-model-1-milyon-token": (
        "/assets/magazine/tencent-hy41-flash.svg",
        "/assets/magazine/tencent-hy41-benchmark.png", 3072, 2040,
        "Tencent’in Hy4.1 Flash için yayımladığı WorkIndex 2.0 performans ve görev maliyeti grafiği",
        "Grafik: Tencent Hunyuan model kartı — WorkIndex 2.0 kıyaslaması; şirketin kendi ölçümü.",
    ),
    "metr-anthropic-ic-ajan-denetimi-monitorler-uyarilari-insana-ulastiramadi": (
        "/assets/magazine/metr-monitoring-pipeline.svg",
        "/assets/magazine/metr-round1-monitoring.png", 1880, 1019,
        "METR’nin ilk test turunda saldırı izlerinin izleme hattından geçişini gösteren akış diyagramı",
        "Grafik: METR — ilk test turunun izleme hattı sonuçları.",
    ),
    "yapay-zeka-banka-hesabina-erisim-salt-okunur-islem-yetkisi-guvenlik": (
        "/assets/magazine/ai-bank-access.svg",
        "/assets/magazine/claude-personal-finance-hero.png", 3168, 1782,
        "Claude Personal Finance beta arayüzünde kişisel finans soruları",
        "Ekran görüntüsü: Claude / Anthropic. Özellik, kaynağın yayımlandığı tarihte ABD’de beta olarak sunuluyordu.",
    ),
}


def main() -> None:
    for slug, (old, new, width, height, alt, caption) in ITEMS.items():
        path = PUBLIC / slug / "index.html"
        html = path.read_text(encoding="utf-8")
        html = html.replace(old, new)
        if slug.startswith("metr-"):
            html = html.replace("/assets/magazine/metr-round1-monitoring.svg", new)
        visual = re.compile(
            r'(<figure\b[^>]*class="[^"]*\barticle-visual\b[^"]*"[^>]*>)(.*?)(</figure>)',
            re.I | re.S,
        )

        def update_figure(match: re.Match[str]) -> str:
            inner = match.group(2)
            cover = re.compile(
                r'<img\b(?=[^>]*class="[^"]*\barticle-cover\b(?!-backdrop)[^"]*")[^>]*>',
                re.I,
            )

            def update_cover(image: re.Match[str]) -> str:
                tag = image.group(0)
                tag = re.sub(r'\bwidth="[^"]*"', f'width="{width}"', tag, count=1)
                tag = re.sub(r'\bheight="[^"]*"', f'height="{height}"', tag, count=1)
                tag = re.sub(r'\balt="[^"]*"', f'alt="{alt}"', tag, count=1)
                return tag

            inner = cover.sub(update_cover, inner, count=1)
            backdrop = re.compile(
                r'<img\b(?=[^>]*class="[^"]*\barticle-cover-backdrop\b[^"]*")[^>]*>',
                re.I,
            )
            inner = backdrop.sub(
                lambda image: re.sub(r'\balt="[^"]*"', 'alt=""', image.group(0), count=1),
                inner,
                count=1,
            )
            if "<figcaption" not in inner:
                inner = re.sub(r'</div>\s*$', f'</div><figcaption>{caption}</figcaption>', inner, count=1)
            return match.group(1) + inner + match.group(3)

        updated = visual.sub(update_figure, html, count=1)
        if updated == html:
            print(f"No figure change: {slug}")
        else:
            path.write_text(updated, encoding="utf-8")
            print(f"Updated: {slug}")


if __name__ == "__main__":
    main()
