# Scripts

## `export_live_feed.py`

Scans `public/<slug>/index.html` article pages and writes:

`public/data/live-feed.json`

Used by the homepage live feed + son dakika strip.

### Local

```bash
npm run export:live-feed
# or
python scripts/export_live_feed.py
# or
pwsh scripts/export-live-feed.ps1
```

### Auto

- **GitHub Actions** (`.github/workflows/export-live-feed.yml`): runs when article HTML under `public/` changes on `main`, commits refreshed JSON.
- **Deploy workflow**: regenerates feed before Cloudflare deploy.
- **`npm run deploy`**: `predeploy` regenerates feed first.

Homepage uses only the existing **Son Gelişmeler** strip (no separate son dakika bar).


## Technology magazine maintenance

Published pages use `public/assets/magazine/site.css` and `site.js`. Browser tools share `tools.css` and `tools.js`. The search index includes all published articles and preserves their categories and dates.

After editing article HTML, refresh the category lists, homepage, metadata and index in this order:

```powershell
python scripts/build_category_pages.py
python scripts/refresh_listings.py
python scripts/refresh_metadata.py
python scripts/export_live_feed.py
python scripts/verify_site.py
python scripts/export_live_feed.py --check
```

`refresh_tools.py` rebuilds the six tool pages and application directory. Run metadata refresh afterwards. `publish_updates.py` contains the three reviewed December updates; it is not an automatic news scraper. Keep source links, original dates and summaries accurate when adding content.

For browser integration tests (requires Python Playwright and Pillow), serve `public` on localhost port 8789 and run `python scripts/test_tools_browser.py`. This exercises real image conversion, PDF merging and text extraction, OCR, search and responsive layouts. OCR/PDF dependencies require internet access. Cloudflare's Git integration deploys the main branch; verify the new pages after deployment.
