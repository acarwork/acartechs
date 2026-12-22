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
python scripts/apply_body_review.py
python scripts/apply_summary_review.py
python scripts/build_category_pages.py
python scripts/refresh_listings.py
python scripts/refresh_metadata.py
python scripts/export_live_feed.py
python scripts/refresh_brand_header.py
python scripts/verify_site.py
python scripts/export_live_feed.py --check
```

`refresh_tools.py` rebuilds the six tool pages and application directory. Run metadata refresh afterwards. `publish_updates.py` contains the three reviewed December updates; it is not an automatic news scraper. Keep source links, original dates and summaries accurate when adding content.

For browser integration tests (requires Python Playwright and Pillow), serve `public` on localhost port 8789 and run `python scripts/test_tools_browser.py`. This exercises real image conversion, PDF merging and text extraction, OCR, search and responsive layouts. OCR/PDF dependencies require internet access. Cloudflare's Git integration deploys the main branch; verify the new pages after deployment.


### PDF document exports and live verification

The PDF tool creates real Office Open XML DOCX and XLSX packages from extracted page text using `office-export.js`. It does not reconstruct the original PDF layout or table columns. Excel cells store literal text, including leading equals signs; long page text is split across rows without exceeding cell limits.

`python scripts/test_office_exports.py` exercises browser downloads and validates them with independent python-docx and openpyxl readers. Install those test-only dependencies alongside Playwright when running the integration suite. `python scripts/verify_live.py` checks all canonical pages, games, deployment asset hashes, the search index, redirects and the 404 page against the checkout. Run it after Cloudflare reports the new main build is ready.

`refresh_brand_header.py` applies the shared editorial masthead, active category navigation, current headline strip and idempotent article-cover frames. Run it last after rebuilding pages. Article covers use `edition.css`; a decorative duplicate fills the frame with a blurred image while the foreground remains uncropped.

Reviewed article titles and summaries are stored by slug in `content/summary-review.json`. Apply this review before rebuilding lists; the script preserves original publication dates and updates related-story labels.

Individually edited article bodies are in `content/body-review.json`. `apply_body_review.py` restores these bodies, their section navigation and source links, records the review date separately from publication, and refreshes the body fingerprints used by the summary review. Update this reviewed source when editing one of these articles. Live verification also compares the full article text, so unchanged titles cannot hide stale body content.

The homepage excludes stories already used in its lead, editor selections or practical-guide sidebar from subsequent feed and category cards. The shared headline strip uses only articles published within the last three days; it disappears when no recent story exists. Visible dates use Turkish month names while machine-readable publication dates remain unchanged. Search appends results in batches of 20 and supports retry after a failed index request.

The search index also has a separate `tools` collection built from the six tool pages; these do not count as news articles. Corporate pages with update dates are explicitly excluded from article discovery. Tool cards expose actual file limits and use one primary named link per card, with a distinct OCR help link on the PDF extraction card. The browser integration suite also records outgoing HTTP request methods and bodies during sample-file processing.
