from njuskalo_scraping.models.config import config
from njuskalo_scraping.core.scraper import NjuskaloScraper
from njuskalo_scraping.core.extractor import ListingExtractor
from njuskalo_scraping.utils.logger import setup_logger
from njuskalo_scraping.utils.output import save_listings

def test_imports():
    """Test basic imports and config load."""
    assert config.base_url == "https://www.njuskalo.hr/iznajmljivanje-stanova/zagreb"
    assert isinstance(config, type(config))

def test_scraper_init():
    """Test scraper initialization (no run, just init)."""
    scraper = NjuskaloScraper(config)
    assert scraper.driver is not None
    scraper.driver.quit()

def test_extractor_init():
    """Test extractor initialization."""
    extractor = ListingExtractor(config)
    assert extractor.config == config

def test_output():
    """Test output with dummy data."""
    from njuskalo_scraping.models.listing import StructuredListing
    dummy = StructuredListing(
        title="Test",
        url="http://test.com",
        location="Test",
        property_type="stan",
        raw_description="Test desc"
    )
    filepath = save_listings([dummy], format="json")
    assert filepath is not None
    # Clean up optional

if __name__ == "__main__":
    import pytest
    pytest.main([__file__])