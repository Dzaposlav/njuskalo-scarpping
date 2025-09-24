import typer
from typing import Optional

from .models.config import config
from .core.scraper import NjuskaloScraper
from .core.extractor import ListingExtractor
from .utils.output import save_listings
from .utils.logger import log_info

app = typer.Typer(help="Njuskalo scraping CLI")

@app.callback(invoke_without_command=True)
def main(
    max_pages: Optional[int] = typer.Option(None, "--max-pages", help="Max pages to scrape"),
    max_listings: Optional[int] = typer.Option(None, "--max-listings", help="Max listings to process"),
    headless: bool = typer.Option(False, "--headless", help="Run browser headless"),
    output_format: str = typer.Option("csv", "--format", help="Output format (csv or json)")
):
    """Run the full scraping and extraction pipeline."""
    # Update config with CLI overrides
    config.headless = headless
    
    log_info("Starting Njuskalo scraping pipeline...")
    
    # Scrape raw data
    scraper = NjuskaloScraper(config)
    raw_listings = scraper.scrape(max_pages, max_listings)
    
    if not raw_listings:
        log_info("No raw listings obtained. Exiting.")
        raise typer.Exit(code=1)
    
    log_info(f"Obtained {len(raw_listings)} raw listings")
    
    # Extract structured data
    extractor = ListingExtractor(config)
    structured_listings = []
    for raw in raw_listings:
        structured = extractor.extract(raw)
        if structured:
            structured_listings.append(structured)
    
    if not structured_listings:
        log_info("No structured listings extracted. Exiting.")
        raise typer.Exit(code=1)
    
    log_info(f"Extracted {len(structured_listings)} structured listings")
    
    # Save output
    filepath = save_listings(structured_listings, config.data_dir, output_format)
    if filepath:
        log_info(f"Pipeline complete. Output saved to: {filepath}")
    else:
        raise typer.Exit(code=1)

if __name__ == "__main__":
    # Temporary log to validate CLI setup (remove after confirmation)
    import logging
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)
    logger.info("CLI app invoked successfully")
    app()