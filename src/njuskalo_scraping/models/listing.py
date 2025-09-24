from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum

class PropertyType(str, Enum):
    """Enum for property types based on Njuskalo listings."""
    STAN = "stan"
    GARSONIJERA = "garsonijera"
    KUC = "kuća"
    SOBA = "soba"
    # Add more as needed from docs

class RawListing(BaseModel):
    """Intermediate model for raw data from crawler."""
    url: str = Field(..., description="Full listing URL")
    html_snippet: str = Field(..., description="HTML of basic details table")
    description: str = Field(..., description="Full free-form description text")
    screenshot_path: Optional[str] = Field(None, description="Path to saved screenshot PNG")
    ad_id: Optional[str] = Field(None, description="Ad ID from page")

class StructuredListing(BaseModel):
    """Final structured model post-extraction and validation."""
    id: Optional[str] = Field(None, description="Ad ID")
    title: str = Field(..., description="Listing title")
    url: str = Field(..., description="Full URL")
    price_eur: Optional[float] = Field(None, ge=0, description="Rent price in EUR")
    size_sqm: Optional[float] = Field(None, ge=0, description="Area in square meters")
    location: str = Field(..., description="Neighborhood or street")
    property_type: PropertyType = Field(..., description="Type of property")
    num_bedrooms: Optional[int] = Field(None, ge=0, description="Number of bedrooms")
    num_bathrooms: Optional[int] = Field(None, ge=0, description="Number of bathrooms")
    furnished: bool = Field(default=False, description="Whether furnished (je_namjesten)")
    has_parking: bool = Field(default=False, description="Has parking")
    has_garage: bool = Field(default=False, description="Has garage parking")
    has_balcony: bool = Field(default=False, description="Has balcony")
    has_garden: bool = Field(default=False, description="Has garden")
    has_ac: bool = Field(default=False, description="Has air conditioning (ima_klimu)")
    has_washing_machine: bool = Field(default=False, description="Has washing machine")
    allows_pets: bool = Field(default=False, description="Pets allowed")
    smoking_allowed: bool = Field(default=False, description="Smoking allowed indoors")
    deposit_eur: Optional[float] = Field(None, ge=0, description="Deposit amount")
    utilities_eur: Optional[float] = Field(None, ge=0, description="Fixed utilities (rezije_fiksne_eur)")
    rental_duration_months: Optional[int] = Field(None, ge=1, description="Minimum rental months")
    landmarks: List[str] = Field(default_factory=list, description="Nearby landmarks")
    contact_viber: bool = Field(default=False)
    contact_whatsapp: bool = Field(default=False)
    no_agencies: bool = Field(default=False, description="Agencies excluded")
    raw_description: str = Field(..., description="Original description for audit")
    extracted_at: datetime = Field(default_factory=datetime.now, description="Extraction timestamp")
    screenshot_path: Optional[str] = Field(None, description="Screenshot path")