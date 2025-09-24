import time
import re
from typing import List, Optional
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import TimeoutException, NoSuchElementException

from ..models.config import AppConfig
from ..models.listing import RawListing
from ..utils.logger import log_info, log_error

class NjuskaloScraper:
    def __init__(self, config: AppConfig):
        self.config = config
        self.unfamiliar_keys = set()  # Keep for potential future use
        self.driver = None
        self.setup_driver()

    def setup_driver(self):
        """Initialize Chrome WebDriver with config options."""
        chrome_options = Options()
        
        if self.config.headless:
            chrome_options.add_argument("--headless")
        
        # Set realistic user agent
        chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
        
        # Additional options to appear more human-like
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        # Initialize driver
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        log_info("WebDriver initialized")

    def wait_for_captcha_solution(self):
        """Wait for user to manually solve CAPTCHA."""
        log_info("=" * 60)
        log_info("CAPTCHA DETECTED! Please solve the CAPTCHA in the browser window.")
        log_info("Once solved, press ENTER in this console to continue...")
        log_info("=" * 60)
        
        # Wait for user input
        input("Press ENTER after solving CAPTCHA...")
        
        # Additional wait to ensure page loads after CAPTCHA
        time.sleep(3)

    def check_for_captcha(self):
        """Check if CAPTCHA page is displayed."""
        try:
            # Look for CAPTCHA indicators
            captcha_indicators = [
                "//h1[contains(text(), 'Ispričavam se zbog neugodnosti')]",
                "//h1[contains(text(), 'I apologize for the inconvenience')]",
                "//div[contains(@class, 'h-captcha')]",
                "//title[contains(text(), 'ShieldSquare Captcha')]"
            ]
            
            for indicator in captcha_indicators:
                if self.driver.find_elements(By.XPATH, indicator):
                    return True
            return False
        except Exception:
            return False

    def get_listings_from_page(self):
        """Extract listing URLs from current page."""
        listings = []
        try:
            # Wait for listings to load
            WebDriverWait(self.driver, self.config.wait_timeout).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "li.EntityList-item--Regular"))
            )
            
            # Find all listing elements
            listing_elements = self.driver.find_elements(By.CSS_SELECTOR, "li.EntityList-item--Regular")
            log_info(f"Found {len(listing_elements)} initial listing elements")
            
            for element in listing_elements:
                try:
                    # Find the link within the listing
                    link_element = element.find_element(By.CSS_SELECTOR, "a[href*='nekretnine']")
                    if link_element and link_element.get_attribute('href'):
                        listings.append(link_element.get_attribute('href'))
                except NoSuchElementException:
                    continue
                    
        except TimeoutException:
            log_error("Timeout waiting for listings to load")
        
        return listings

    def get_all_listings(self, max_pages: Optional[int] = None):
        """Get all listing URLs with pagination."""
        if max_pages is None:
            max_pages = self.config.max_pages
        
        all_listings = []
        
        for page in range(1, max_pages + 1):
            log_info(f"Processing page {page}...")
            
            # Construct URL for current page
            if page == 1:
                url = self.config.base_url
            else:
                url = f"{self.config.base_url}?page={page}"
            
            # Navigate to the page
            self.driver.get(url)
            time.sleep(2)  # Wait for page to load
            
            # Check for CAPTCHA
            if self.check_for_captcha():
                self.wait_for_captcha_solution()
            
            # Get listings from current page
            page_listings = self.get_listings_from_page()
            all_listings.extend(page_listings)
            
            log_info(f"Found {len(page_listings)} listings on page {page}")
            log_info(f"Total listings so far: {len(all_listings)}")
            
            # Add delay between pages
            time.sleep(2)
        
        return all_listings

    def parse_listing(self, url: str) -> Optional[RawListing]:
        """Extract raw data from a single listing page."""
        try:
            log_info(f"Scraping: {url}")
            self.driver.get(url)
            time.sleep(2)
            
            # Check for CAPTCHA
            if self.check_for_captcha():
                self.wait_for_captcha_solution()
                # Reload the page after CAPTCHA
                self.driver.get(url)
                time.sleep(2)

            # Extract listing ID
            try:
                ad_id_element = self.driver.find_element(By.CSS_SELECTOR, 'div.ClassifiedDetailSummary-adCode')
                ad_id = ad_id_element.text.split(": ")[-1]
            except NoSuchElementException:
                ad_id = None
                log_error(f"Could not find ad ID for {url}")

            # Ensure screenshots dir
            screenshots_dir = Path(self.config.data_dir) / "screenshots"
            screenshots_dir.mkdir(parents=True, exist_ok=True)
            
            # Capture screenshot with timestamp
            ts = datetime.now(ZoneInfo("Europe/Zagreb")).strftime("%y%m%d_%H%M%S")
            screenshot_filename = f"{ad_id or 'unknown'}_{ts}.png"
            screenshot_path = screenshots_dir / screenshot_filename
            self.driver.save_screenshot(str(screenshot_path))
            log_info(f"Screenshot saved to {screenshot_path}")

            # Extract HTML snippet of basic details table
            try:
                basic_table = self.driver.find_element(By.CSS_SELECTOR, 'dl.ClassifiedDetailBasicDetails-list.cf')
                html_snippet = basic_table.get_attribute('outerHTML')
            except NoSuchElementException:
                html_snippet = ""
                log_error(f"No basic details table found for {url}")

            # Extract description text block
            try:
                description_element = self.driver.find_element(By.CSS_SELECTOR, 'div.ClassifiedDetailDescription-textWrapper')
                description = description_element.text.strip()
            except NoSuchElementException:
                description = ""
                log_error(f"No description found for {url}")

            return RawListing(
                url=url,
                ad_id=ad_id,
                html_snippet=html_snippet,
                description=description,
                screenshot_path=str(screenshot_path)
            )
            
        except Exception as e:
            log_error(f"Error parsing {url}: {str(e)}")
            return None

    def scrape(self, max_pages: Optional[int] = None, max_listings: Optional[int] = None) -> List[RawListing]:
        """Main scraping method: Get raw listings."""
        if max_pages is None:
            max_pages = self.config.max_pages
        if max_listings is None:
            max_listings = self.config.max_listings
        
        log_info("Starting Njuskalo scraper...")
        log_info("Note: You may need to solve CAPTCHA manually when prompted.")
        
        try:
            # Get all listing URLs
            all_urls = self.get_all_listings(max_pages)
            
            # Limit the number of listings to scrape
            urls_to_scrape = all_urls[:max_listings]
            
            log_info(f"Found {len(all_urls)} total URLs")
            log_info(f"Will scrape details for {len(urls_to_scrape)} listings")
            
            # Scrape raw data for each listing
            raw_listings = []
            for i, url in enumerate(urls_to_scrape, 1):
                log_info(f"[{i}/{len(urls_to_scrape)}] Processing listing...")
                raw = self.parse_listing(url)
                if raw:
                    raw_listings.append(raw)
                
                # Add delay between requests
                time.sleep(1)
            
            log_info(f"Scraped {len(raw_listings)} raw listings")
            if self.unfamiliar_keys:
                log_info(f"Unfamiliar keys encountered: {self.unfamiliar_keys}")
            
            return raw_listings
            
        except Exception as e:
            log_error(f"Error during scraping: {str(e)}")
            return []
        finally:
            if self.driver:
                self.driver.quit()
                log_info("WebDriver closed")