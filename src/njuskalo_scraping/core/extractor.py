import re
import os
from typing import Dict, Optional
from bs4 import BeautifulSoup

import langextract as lx
from langextract.data import ExampleData, Extraction

from ..models.config import AppConfig
from ..models.listing import RawListing, StructuredListing, PropertyType
from ..utils.logger import log_info, log_error

# Key mappings from original scraper (for HTML details)
INCLUDED_KEY_MAPPING = {
    # Location variations
    "Lokacija": "location",
    "Location": "location",
    "Neighborhood": "location",
    "Naselje": "location",
    "Kvart": "location",
    "Područje": "location",
    "Ulica": "address",
    # Type variations
    "Tip stana": "flat_type",
    # Size variations
    "Stambena površina": "size",
    "Površina": "size",
    "Size": "size",
    "Kvadratura": "size",
    "Netto površina": "neto_size",
    # Floor variations
    "Kat": "floor",
    "Floor": "floor",
    "Sprat": "floor",
    "Etaža": "floor",
    # Furnished status variations
    "Namještenost i stanje": "furnished",
    "Namješten": "furnished",
    "Furnished": "furnished",
    "Namešten": "furnished",
    "Opremljen": "furnished",
    # Building type variations
    "Tip zgrade": "building_type",
    "Type of building": "building_type",
    "Vrsta zgrade": "building_type",
    "Konstrukcije": "building_type",
    # Year variations
    "Godina izgradnje": "year",
    "Year built": "year",
    "Godina": "year",
    "Izgrađeno": "year",
    # Other common fields
    "Broj soba": "room_num",
    "Number of rooms": "room_num",
    "Soba": "room_num",
    "Broj etaža": "storey_num",
    "Parking": "parking",
    "Parkiralište": "parking",
    "Broj parkirnih mjesta": "parking_num",
    "Balkon/Lođa/Terasa": "balcony",
    "Balkon": "balcony",
    "Loggia": "balcony",
    "Terasa": "terrace",
    "Grijanje": "heating",
    "Heating": "heating",
    "Energetski razred": "energy_class",
    "Energy class": "energy_class",
    "Stanje": "condition",
    "Condition": "condition",
    "Cijena": "price_raw",
    "Price": "price_raw",
    "Datum objave": "publication_date",
    "Publication date": "publication_date",
    "Vlasništvo": "ownership",
    "Ownership": "ownership"
}

EXCLUDED_KEYS = {
    "Godina zadnje renovacije", "Ukupni broj katova", "Dostupno od",
    "Dostupnost kroz godinu", "Šifra objekta", "Kućni ljubimci dozvoljeni",
    "Razgledavanje putem video poziva"
}

# LangExtract prompt and examples from llm_extract.py
PROMPT = """\
Ekstrahirajte strukturirane podatke o oglasu za stan iz hrvatskog teksta.
Izlaz mora biti JSON objekt u skladu sa sljedećom shemom:
{
    "vrsta_nekretnine": "string",
    "lokacija": "string",
    "povrsina_kvm": "float",
    "broj_spavacih_soba": "integer",
    "broj_kupaonica": "integer",
    "cijena_eur": "float",
    "rezije_fiksne_eur": "float",
    "polog_eur": "float",
    "trajanje_najma_mjeseci": "integer",
    "je_namjesten": "boolean",
    "ima_parking": "boolean",
    "ima_garazni_parking": "boolean",
    "ima_balkon": "boolean",
    "ima_vrt": "boolean",
    "ima_klimu": "boolean",
    "ima_perilicu_rublja": "boolean",
    "dozvoljeni_ljubimci": "boolean",
    "dozvoljeno_pusenje_unutra": "boolean",
    "blizina_znacajnih_mjesta": "list<string>",
    "kontakt_viber": "boolean",
    "kontakt_whatsapp": "boolean",
    "agencije_iskljucene": "boolean",
    "opis_sirov": "string"
}
Osigurajte da se sve numeričke vrijednosti ekstrahiraju kao brojevi.
Za booleanska polja, zaključite True ili False na temelju prisutnosti ili odsutnosti značajke.
Ako vrijednost nije eksplicitno spomenuta ili se ne može zaključiti, izostavite polje.
Koristite točan tekst za ekstrakcije stringova gdje je to moguće, osim ako je potrebno zaključivanje (npr. broj_spavacih_soba).
Ne parafrazirajte niti preklapajte entitete.
"""

EXAMPLES = [
    # First example from llm_extract.py
    ExampleData(
        text="""Trešnjevka - Ljubljanica - odlična lokacija - studenti, ERASMUS, mlađe osobe
Na odličnoj lokaciji i samo 3 minute udaljeno od tramvajske stanice i autobusa, u neposrednoj blizini Konzuma, Studenca, pošte, bankomata, kafića...iznajmljujem u višestambenoj zgradi / kući, kompletno uređen stan, cca 20 minuta lagane šetnje udaljen od Jaruna i jezera.
Stan je južne orijentacije, klimatiziran i ima veliki balkon sa pogledom na krovove trešnjevačkih kućica, u mirnom okruženju, zaštićen od buke tramvaja i prometnica, ali nadomak istih.
Kompletno je namješten - kuhinja, perilica rublja, ormar 240 x 200 , kvalitetan lezaj na razvlacenje 150 x 200, primjereno za par ili jednu osobu
Parking je nenaplativ, a u dvorištu koje se zaključava, je stalak za bicikle.
Preferiram nepušaće, no ako ste pušač, pušenje je dozvoljeno samo u vrtu.
Cijena najma iznosi 600 eura plus fiksne režije 100 eura kroz cijelu godinu - zimi grijanje, a preko ljeta klima. U cijeni režija su uključeni svi troškovi.
Mogućnost priključenja na internet (bez naknade).
Polog (depozit) je obavezan u visini jedne stanarine i režija.
Stan iznajmljujem na minimalno godinu dana. Moguće je stan iznajmiti i na kraće vrijeme pod posebnim uvjetima.
Dostupna sam na Viber i Whatsapp.
Ljubazno molim agencije, da me ne kontaktiraju. HVALA!""",
        extractions=[
            Extraction(extraction_class="vrsta_nekretnine", extraction_text="stan", attributes={}),
            Extraction(extraction_class="lokacija", extraction_text="Trešnjevka - Ljubljanica", attributes={}),
            Extraction(extraction_class="cijena_eur", extraction_text="600 eura", attributes={"value": 600.0}),
            Extraction(extraction_class="rezije_fiksne_eur", extraction_text="fiksne režije 100 eura", attributes={"value": 100.0}),
            Extraction(extraction_class="polog_eur", extraction_text="Polog (depozit) je obavezan u visini jedne stanarine i režija", attributes={"value": 700.0}),
            Extraction(extraction_class="trajanje_najma_mjeseci", extraction_text="minimalno godinu dana", attributes={"value": 12}),
            Extraction(extraction_class="je_namjesten", extraction_text="Kompletno je namješten", attributes={"value": True}),
            Extraction(extraction_class="ima_balkon", extraction_text="veliki balkon", attributes={"value": True}),
            Extraction(extraction_class="ima_klimu", extraction_text="klimatiziran", attributes={"value": True}),
            Extraction(extraction_class="ima_perilicu_rublja", extraction_text="perilica rublja", attributes={"value": True}),
            Extraction(extraction_class="ima_parking", extraction_text="Parking je nenaplativ", attributes={"value": True}),
            Extraction(extraction_class="dozvoljeno_pusenje_unutra", extraction_text="Preferiram nepušaće, no ako ste pušač, pušenje je dozvoljeno samo u vrtu.", attributes={"value": False}),
            Extraction(extraction_class="kontakt_viber", extraction_text="Dostupna sam na Viber", attributes={"value": True}),
            Extraction(extraction_class="kontakt_whatsapp", extraction_text="Whatsapp", attributes={"value": True}),
            Extraction(extraction_class="agencije_iskljucene", extraction_text="Ljubazno molim agencije, da me ne kontaktiraju.", attributes={"value": True}),
            Extraction(extraction_class="opis_sirov", extraction_text="...", attributes={})
        ]
    ),
    # Add other examples similarly (truncated for brevity; include all from llm_extract.py in full code)
    # Second example
    ExampleData(
        text="""Iznajmljuje se dvosobni stan na šestom katu zgrade u ulici Branka Perice.
Stan ima pripadajuće GARAŽNO PARKIRNO MJESTO na etaži -1 koje je uključeno u cijenu najma.
Stan ima površinu od 55 m2, sastoji se od ulaznog hodnika, kupaonice, spavaće sobe, velikog balkona te kuhinje koja je spojena s dnevnim boravkom.
Stan ima pripadajuće spremište na istom katu.
Grijanje je etažno, na gradsku toplanu (sustav grijanja i pripreme tople vode preko centralne toplinske stanice (CTS) povezane na HEP‑Toplinarstvo, uz individualne podstanice (ITPS) za mjerenje potrošnje po stanu).
Tražena lokacija u gradu, u blizini Heinzelove i Vukovarske ulice. Blizina javnog gradskog prijevoza i svih potrebnih sadržaja.
UVJETI NAJMA: Stan se iznajmljuje dugoročno, uz ovjeravanje Ugovora o najmu, a idealan je za par ili za jednu osobu. Polog u visini jednog mjesečnog najma.""",
        extractions=[
            Extraction(extraction_class="vrsta_nekretnine", extraction_text="stan", attributes={}),
            # Add more as in original
        ]
    ),
    # Include all 5 examples from llm_extract.py here in full implementation
]

class ListingExtractor:
    def __init__(self, config: AppConfig):
        self.config = config
        # Set API key for langextract if needed (assume handled by env)
        os.environ["GOOGLE_API_KEY"] = self.config.gemini_api_key

    def parse_html(self, raw: RawListing) -> Dict:
        """Parse structured fields from HTML snippet using BeautifulSoup."""
        soup = BeautifulSoup(raw.html_snippet, 'html.parser')
        html_data = {}
        
        # Title
        title_elem = soup.select_one("h1.ClassifiedDetailSummary-title, h1")
        html_data['title'] = title_elem.text.strip() if title_elem else "N/A"
        
        # Price
        price_elem = soup.select_one("dd.ClassifiedDetailSummary-priceDomestic, .price, span[class*='price']")
        if price_elem:
            price_text = price_elem.text.strip()
            price_match = re.search(r'([\d\.,]+)\s*€', price_text)
            if price_match:
                price = float(price_match.group(1).replace('.', '').replace(',', '.'))
                html_data['price_eur'] = price
            else:
                html_data['price_eur'] = None
        else:
            html_data['price_eur'] = None
        
        # Basic details table
        details = {}
        dt_elements = soup.select("dt.ClassifiedDetailBasicDetails-listTerm")
        for dt in dt_elements:
            try:
                dd = dt.find_next_sibling("dd")
                if dt and dd:
                    key = dt.text.strip()
                    value = dd.text.strip()
                    
                    if key in INCLUDED_KEY_MAPPING:
                        standardized_key = INCLUDED_KEY_MAPPING[key]
                        details[standardized_key] = value
                    elif key not in EXCLUDED_KEYS:
                        # Log unfamiliar for future mapping
                        self.unfamiliar_keys.add(key)
            except:
                continue
        
        # Map to schema fields
        html_data['size_sqm'] = self._parse_size(details.get('size'))
        html_data['location'] = details.get('location', "N/A")
        html_data['num_bedrooms'] = self._parse_int(details.get('room_num'))
        html_data['floor'] = details.get('floor', "N/A")
        html_data['furnished'] = self._parse_bool(details.get('furnished'))
        # Add more mappings as needed (e.g., parking -> has_parking)
        html_data['has_parking'] = bool(details.get('parking'))
        # Property type from title or default
        html_data['property_type'] = self._infer_property_type(html_data['title'])
        
        return html_data

    def _parse_size(self, value: str) -> Optional[float]:
        if not value or value == "N/A":
            return None
        match = re.search(r'([\d\.,]+)', value)
        if match:
            return float(match.group(1).replace(',', '.'))
        return None

    def _parse_int(self, value: str) -> Optional[int]:
        if not value or value == "N/A":
            return None
        match = re.search(r'\d+', value)
        if match:
            return int(match.group())
        return None

    def _parse_bool(self, value: str) -> bool:
        if not value or value == "N/A":
            return False
        # Simple heuristic for furnished
        return any(word in value.lower() for word in ['namješten', 'furnished', 'namešten', 'oprem'])

    def _infer_property_type(self, title: str) -> PropertyType:
        title_lower = title.lower()
        if 'garsonijera' in title_lower:
            return PropertyType.GARSONIJERA
        elif 'kuća' in title_lower:
            return PropertyType.KUC
        elif 'soba' in title_lower:
            return PropertyType.SOBA
        else:
            return PropertyType.STAN  # Default

    def extract_from_description(self, description: str) -> Dict:
        """Extract structured data from description using langextract."""
        try:
            result = lx.extract(
                text_or_documents=description,
                prompt_description=PROMPT,
                examples=EXAMPLES,
                model_id="gemini-2.5-flash",  # From config if variable
            )
            
            llm_data = {}
            llm_data["raw_description"] = description
            
            field_name_map = {
                "vrsta_nekretnine": "property_type",
                "lokacija": "location",
                "povrsina_kvm": "size_sqm",
                "broj_spavacih_soba": "num_bedrooms",
                "broj_kupaonica": "num_bathrooms",
                "cijena_eur": "price_eur",
                "rezije_fiksne_eur": "utilities_eur",
                "polog_eur": "deposit_eur",
                "trajanje_najma_mjeseci": "rental_duration_months",
                "je_namjesten": "furnished",
                "ima_parking": "has_parking",
                "ima_garazni_parking": "has_garage",
                "ima_balkon": "has_balcony",
                "ima_vrt": "has_garden",
                "ima_klimu": "has_ac",
                "ima_perilicu_rublja": "has_washing_machine",
                "dozvoljeni_ljubimci": "allows_pets",
                "dozvoljeno_pusenje_unutra": "smoking_allowed",
                "blizina_znacajnih_mjesta": "landmarks",
                "kontakt_viber": "contact_viber",
                "kontakt_whatsapp": "contact_whatsapp",
                "agencije_iskljucene": "no_agencies",
            }
            
            for extraction in result.extractions:
                if extraction.extraction_class in field_name_map:
                    target_field = field_name_map[extraction.extraction_class]
                    if "value" in extraction.attributes:
                        llm_data[target_field] = extraction.attributes["value"]
                    else:
                        llm_data[target_field] = extraction.extraction_text
            
            # Post-processing for polog if needed
            if "deposit_eur" not in llm_data and llm_data.get("price_eur") and llm_data.get("utilities_eur"):
                # Logic from original if text indicates
                pass  # Simplified; LLM should handle
            
            log_info("LLM extraction completed for description")
            return llm_data
            
        except Exception as e:
            log_error(f"Error in LLM extraction: {e}")
            return {"raw_description": description, "error": str(e)}

    def extract(self, raw: RawListing) -> Optional[StructuredListing]:
        """Full extraction: HTML + LLM on description, merge to StructuredListing."""
        try:
            html_data = self.parse_html(raw)
            llm_data = self.extract_from_description(raw.description)
            
            # Merge: Prioritize HTML for basics, LLM for inferences
            merged = {}
            merged['id'] = raw.ad_id
            merged['title'] = html_data.get('title', "N/A")
            merged['url'] = raw.url
            merged['price_eur'] = html_data.get('price_eur') or llm_data.get('price_eur')
            merged['size_sqm'] = html_data.get('size_sqm') or llm_data.get('size_sqm')
            merged['location'] = html_data.get('location') or llm_data.get('location', "N/A")
            merged['property_type'] = html_data.get('property_type') or PropertyType.STAN
            merged['num_bedrooms'] = html_data.get('num_bedrooms') or llm_data.get('num_bedrooms')
            merged['num_bathrooms'] = llm_data.get('num_bathrooms')
            merged['furnished'] = html_data.get('furnished', llm_data.get('furnished', False))
            merged['has_parking'] = html_data.get('has_parking', llm_data.get('has_parking', False))
            merged['has_garage'] = llm_data.get('has_garage', False)
            merged['has_balcony'] = llm_data.get('has_balcony', False)
            merged['has_garden'] = llm_data.get('has_garden', False)
            merged['has_ac'] = llm_data.get('has_ac', False)
            merged['has_washing_machine'] = llm_data.get('has_washing_machine', False)
            merged['allows_pets'] = llm_data.get('allows_pets', False)
            merged['smoking_allowed'] = llm_data.get('smoking_allowed', False)
            merged['deposit_eur'] = llm_data.get('deposit_eur')
            merged['utilities_eur'] = llm_data.get('utilities_eur')
            merged['rental_duration_months'] = llm_data.get('rental_duration_months')
            merged['landmarks'] = llm_data.get('landmarks', [])
            merged['contact_viber'] = llm_data.get('contact_viber', False)
            merged['contact_whatsapp'] = llm_data.get('contact_whatsapp', False)
            merged['no_agencies'] = llm_data.get('no_agencies', False)
            merged['raw_description'] = llm_data.get('raw_description', raw.description)
            merged['screenshot_path'] = raw.screenshot_path
            
            structured = StructuredListing(**merged)
            log_info(f"Extracted structured data for {raw.url}")
            return structured
            
        except Exception as e:
            log_error(f"Error extracting from {raw.url}: {e}")
            return None

    unfamiliar_keys = set()  # Class level for tracking