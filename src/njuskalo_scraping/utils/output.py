from pathlib import Path
from datetime import datetime
from typing import List
import pandas as pd
import json
from ..models.listing import StructuredListing
from .logger import log_info, log_error

def ensure_data_dir(data_dir: str = "data"):
    """Ensure data directory exists."""
    Path(data_dir).mkdir(parents=True, exist_ok=True)

def save_to_csv(listings: List[StructuredListing], data_dir: str = "data", filename_prefix: str = "zagreb_apartmani"):
    """Save structured listings to timestamped CSV."""
    try:
        ensure_data_dir(data_dir)
        ts = datetime.now().strftime("%y%m%d%H%M")
        filename = f"{filename_prefix}_{ts}.csv"
        filepath = Path(data_dir) / filename
        
        # Convert to dict for pandas
        data = [listing.model_dump() for listing in listings]
        df = pd.DataFrame(data)
        df.to_csv(filepath, index=False)
        
        log_info(f"Saved {len(listings)} listings to {filepath}")
        return str(filepath)
    except Exception as e:
        log_error(f"Error saving CSV: {e}")
        return None

def save_to_json(listings: List[StructuredListing], data_dir: str = "data", filename_prefix: str = "zagreb_apartmani"):
    """Save structured listings to timestamped JSON."""
    try:
        ensure_data_dir(data_dir)
        ts = datetime.now().strftime("%y%m%d%H%M")
        filename = f"{filename_prefix}_{ts}.json"
        filepath = Path(data_dir) / filename
        
        data = [listing.model_dump() for listing in listings]
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        log_info(f"Saved {len(listings)} listings to {filepath}")
        return str(filepath)
    except Exception as e:
        log_error(f"Error saving JSON: {e}")
        return None

def save_listings(listings: List[StructuredListing], data_dir: str = "data", format: str = "csv"):
    """Save to specified format (csv or json)."""
    if format.lower() == "csv":
        return save_to_csv(listings, data_dir)
    elif format.lower() == "json":
        return save_to_json(listings, data_dir)
    else:
        log_error(f"Unsupported format: {format}")
        return None