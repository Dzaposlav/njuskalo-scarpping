from pydantic_settings import BaseSettings
from pydantic import Field, ConfigDict
from typing import Optional

class AppConfig(BaseSettings):
    """Configuration loaded from .env."""
    gemini_api_key: str = Field(..., env="LANGEXTRACT_API_KEY", description="Google Gemini API key for langextract")
    base_url: str = Field(default="https://www.njuskalo.hr/iznajmljivanje-stanova/zagreb", description="Base search URL")
    wait_timeout: int = Field(default=10, description="Selenium wait timeout in seconds")
    max_pages: int = Field(default=5, description="Default max pages to scrape")
    max_listings: int = Field(default=50, description="Default max listings per run")
    data_dir: str = Field(default="data", description="Output directory")
    headless: bool = Field(default=False, description="Run Selenium headless")
    # Add more: e.g., proxy, user_agents list

    model_config = ConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

# Global config instance for easy import
config = AppConfig()