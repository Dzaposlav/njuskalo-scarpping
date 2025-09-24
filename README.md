# Njuskalo Scraping

A modular Python scraper for Njuskalo.hr real estate listings (focused on Zagreb apartment rentals). Uses Selenium for crawling dynamic pages and langextract (LLM-based) for structured data extraction from free-form descriptions, including inferred features like air conditioning or pet allowance. Outputs validated structured data to CSV/JSON with screenshots.

## Features
- **Crawling**: Paginated URL collection and raw data fetch (HTML, description, screenshots) with CAPTCHA handling.
- **Extraction**: Combines HTML parsing (price, size, location) with LLM extraction for nuanced text (e.g., "ima_klimu" from description).
- **Validation**: Pydantic schemas for data integrity.
- **Output**: Timestamped CSV/JSON files in `data/`.
- **Configurable**: Via `.env` (e.g., GEMINI_API_KEY for langextract).
- **CLI**: Easy runs with options for pages, listings, headless mode.

## Installation
1. Ensure Python 3.12+ and Poetry.
2. Clone or navigate to project.
3. Set up `.env`:
   ```
   GEMINI_API_KEY=your_google_gemini_api_key
   BASE_URL=https://www.njuskalo.hr/iznajmljivanje-stanova/zagreb
   ```
4. Install dependencies:
   ```
   poetry install
   ```

## Usage
Run the full pipeline:
```
poetry run python -m njuskalo_scraping.cli run --max-pages 1 --max-listings 2 --headless False --format csv
```

- `--max-pages`: Limit search pages (default 5).
- `--max-listings`: Limit processed listings (default 50).
- `--headless`: Run browser without UI (default False; set True for production, but CAPTCHA may need manual).
- `--format`: Output as "csv" or "json" (default csv).

Outputs to `data/` with timestamp, e.g., `2509200318_zagreb_apartmani.csv`. Screenshots in `data/screenshots/`.

For CAPTCHA, the browser opens; solve manually and press Enter in terminal.

## Architecture
- **src/njuskalo_scraping/**: Main package.
  - **core/**: `scraper.py` (Selenium crawling to RawListing), `extractor.py` (HTML + langextract to StructuredListing).
  - **models/**: Pydantic schemas (RawListing, StructuredListing, AppConfig).
  - **utils/**: Logger (loguru), output (pandas/JSON save).
  - **cli.py**: Typer entry point.
- **data/**: Outputs and screenshots.
- **tests/**: Unit tests (expand as needed).

Data flow:
1. CLI loads config.
2. Scraper fetches raw listings (URLs, HTML, description, screenshot).
3. Extractor parses HTML (BeautifulSoup) and LLM (langextract on description).
4. Merge/validate to StructuredListing.
5. Save via utils.

See [docs/Architecture diagram.md](docs/Architecture diagram.md) for Mermaid diagram.

## Data Schema
StructuredListing includes:
- Basics: title, url, price_eur, size_sqm, location, property_type (enum: stan, garsonijera, etc.).
- Features: furnished, has_parking, has_ac, allows_pets, etc. (booleans from LLM inference).
- Advanced: deposit_eur, landmarks (list), raw_description.
- Metadata: extracted_at, screenshot_path.

Full schema in [`src/njuskalo_scraping/models/listing.py`](src/njuskalo_scraping/models/listing.py).

Langextract uses few-shot examples for Croatian real estate text, schema from docs/Ekstrakcija podataka iz Njuskalo oglasa.md.

## Metrics
Various computable metrics for market insights:
- **Price/Size**: Price per square meter (price_eur / size_sqm).
- Add more: e.g., price per room, furnished vs unfurnished averages (use pandas post-scrape).

## Development
- Run in Poetry shell: `poetry shell`.
- Lint: `poetry run black .` or `ruff check .`.
- Tests: `poetry run pytest` (add to deps if needed).
- Docs: Expand in `docs/`.

## Future
- [ ] Integrate Dash for visualization (https://github.com/plotly/dash).
- [ ] Auto-CAPTCHA solver or proxy rotation.
- [ ] Database storage (e.g., SQLite).
- [ ] Filters (price range, location) in scraper URL.
- [ ] More examples for langextract accuracy.

## Notes
- Ethical scraping: Rate-limited, respects robots.txt (allows /nekretnine/).
- API Key: Required for langextract; get from Google AI Studio.
- Errors: Logged to `errors.log`; check for CAPTCHA blocks.

See [`docs/Ekstrakcija podataka iz Njuskalo oglasa.md`](docs/Ekstrakcija podataka iz Njuskalo oglasa.md) for extraction details.
