import langextract as lx
import textwrap
import json
import os

# Postavite svoj Google API ključ. Preporučuje se korištenje varijable okruženja.
# os.environ = "VAŠ_API_KLJUČ_OVDJE"

# 1. Definirajte upit za ekstrakciju
# (Detaljan upit iz odjeljka 4.3 ide ovdje)
prompt_1 = textwrap.dedent("""\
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
""")
prompt_2 = textwrap.dedent("""\
Extract apartment information from online listing text description. Extract any mention of size, rooms, quality, or extra features.
Use exact text for extractions. Do not paraphrase or overlap entities.
Provide meaningful attributes for each entity to add context.
""")

# 2. Definirajte visokokvalitetne primjere s nekoliko snimaka
examples = [
    lx.data.ExampleData(
        text="""
            Trešnjevka - Ljubljanica - odlična lokacija - studenti, ERASMUS, mlađe osobe
            
            Na odličnoj lokaciji i samo 3 minute udaljeno od tramvajske stanice i autobusa, u neposrednoj blizini Konzuma, Studenca, pošte, bankomata, kafića...iznajmljujem u višestambenoj zgradi / kući, kompletno uređen stan, cca 20 minuta lagane šetnje udaljen od Jaruna i jezera.
            Stan je južne orijentacije, klimatiziran i ima veliki balkon sa pogledom na krovove trešnjevačkih kućica, u mirnom okruženju, zaštićen od buke tramvaja i prometnica, ali nadomak istih.
            Kompletno je namješten - kuhinja, perilica rublja, ormar 240 x 200 , kvalitetan lezaj na razvlacenje 150 x 200, primjereno za par ili jednu osobu
            Parking je nenaplativ, a u dvorištu koje se zaključava, je stalak za bicikle.
            Preferiram nepušaće, no ako ste pušač, pušenje je dozvoljeno samo u vrtu.
            Cijena najma iznosi 600 eura plus fiksne režije 100 eura kroz cijelu godinu - zimi grijanje, a preko ljeta klima. U cijeni režija su uključeni svi troškovi.
            Mogučnost priključenja na internet (bez naknade).
            Polog (depozit) je obavezan u visini jedne stanarine i režija.
            Stan iznajmljujem na minimalno godinu dana. Moguće je stan iznajmiti i na kraće vrijeme pod posebnim uvjetima.
            Dostupna sam na Viber i Whatsapp.
            Ljubazno molim agencije, da me ne kontaktiraju. HVALA!
            """,
        extractions=[
            lx.data.Extraction(
                extraction_class="vrsta_nekretnine", 
                extraction_text="stan", attributes={}
            ),
            lx.data.Extraction(
                extraction_class="lokacija",
                extraction_text="Trešnjevka - Ljubljanica",
                attributes={}
            ),
            lx.data.Extraction(
                extraction_class="cijena_eur",
                extraction_text="600 eura",
                attributes={"value": 600.0}
            ),
            lx.data.Extraction(
                extraction_class="rezije_fiksne_eur",
                extraction_text="fiksne režije 100 eura",
                attributes={"value": 100.0}
            ),
            lx.data.Extraction(
                extraction_class="polog_eur",
                extraction_text="Polog (depozit) je obavezan u visini jedne stanarine i režija",
                attributes={"value": 700.0}
            ),
            lx.data.Extraction(
                extraction_class="trajanje_najma_mjeseci",
                extraction_text="minimalno godinu dana",
                attributes={"value": 12}
            ),
            lx.data.Extraction(
                extraction_class="je_namjesten",
                extraction_text="Kompletno je namješten",
                attributes={"value": True}
            ),
            lx.data.Extraction(
                extraction_class="ima_balkon",
                extraction_text="veliki balkon",
                attributes={"value": True}
            ),
            lx.data.Extraction(
                extraction_class="ima_klimu",
                extraction_text="klimatiziran",
                attributes={"value": True}
            ),
            lx.data.Extraction(
                extraction_class="ima_perilicu_rublja",
                extraction_text="perilica rublja",
                attributes={"value": True}
            ),
            lx.data.Extraction(
                extraction_class="ima_parking",
                extraction_text="Parking je nenaplativ",
                attributes={"value": True}
            ),
            lx.data.Extraction(
                extraction_class="dozvoljeno_pusenje_unutra",
                extraction_text="Preferiram nepušaće, no ako ste pušač, pušenje je dozvoljeno samo u vrtu.",
                attributes={"value": False}
            ),
            lx.data.Extraction(
                extraction_class="kontakt_viber",
                extraction_text="Dostupna sam na Viber",
                attributes={"value": True}
            ),
            lx.data.Extraction(
                extraction_class="kontakt_whatsapp",
                extraction_text="Whatsapp",
                attributes={"value": True}
            ),
            lx.data.Extraction(
                extraction_class="agencije_iskljucene",
                extraction_text="Ljubazno molim agencije, da me ne kontaktiraju.",
                attributes={"value": True}
            ),
            lx.data.Extraction(
                extraction_class="opis_sirov",
                extraction_text="""...""",
                attributes={}
            )
        ]
    ),
    lx.data.ExampleData(
        text="""
        Iznajmljuje se dvosobni stan na šestom katu zgrade u ulici Branka Perice.

        Stan ima pripadajuće GARAŽNO PARKIRNO MJESTO na etaži -1 koje je uključeno u cijenu najma.

        Stan ima površinu od 55 m2, sastoji se od ulaznog hodnika, kupaonice, spavaće sobe, velikog balkona te kuhinje koja je spojena s dnevnim boravkom.
        Stan ima pripadajuće spremište na istom katu.

        Grijanje je etažno, na gradsku toplanu (sustav grijanja i pripreme tople vode preko centralne toplinske stanice (CTS) povezane na HEP‑Toplinarstvo, uz individualne podstanice (ITPS) za mjerenje potrošnje po stanu).

        Tražena lokacija u gradu, u blizini Heinzelove i Vukovarske ulice. Blizina javnog gradskog prijevoza i svih potrebnih sadržaja.

        UVJETI NAJMA: Stan se iznajmljuje dugoročno, uz ovjeravanje Ugovora o najmu, a idealan je za par ili za jednu osobu. Polog u visini jednog mjesečnog najma.
        """,
        extractions=[
            lx.data.Extraction(
                extraction_class="vrsta_nekretnine", 
                extraction_text="stan", attributes={}
            ),
        ]
    ),
    lx.data.ExampleData(
        text="""LUCKO- 9 KM OD HIPODROMA/PARKING
        Prekrasan prostrani stan na zadnjoj etazi poslovne zgrade u Luckom.
        Stan se sastoji od 2 velike spavace sobe, kuhinje open space i dnevnog boravka s lezajem
        Iz jedne spavace sobe se ide na balkon. Balkon je natkriven po cijeloj duzini.""",
        extractions=[
            lx.data.Extraction(
                extraction_class="location",
                extraction_text="Prekrasan prostrani stan na zadnjoj etazi poslovne zgrade u Luckom",
                attributes={
                    "neighborhood": "Lucko"
                }
            ),
            lx.data.Extraction(
                extraction_class="rooms",
                extraction_text="Stan se sastoji od 2 velike spavace sobe, kuhinje open space i dnevnog boravka s lezajem",
                attributes={
                    "bedrooms": "2",
                    "living_room": "1",
                    "kitchen": "1"
                }
            ),
            lx.data.Extraction(
                extraction_class="balcony",
                extraction_text="ide na balkon. Balkon je natkriven",
                attributes={
                    "balcony": "true"
                }
            ),
        ]
    ),
    lx.data.ExampleData(
        text="""Trešnjevka - Ljubljanica - odlična lokacija - studenti, ERASMUS, mlađe osobe
            Na odličnoj lokaciji i samo 3 minute udaljeno od tramvajske stanice i autobusa, u neposrednoj blizini Konzuma, Studenca, pošte, bankomata, kafića ...iznajmljujem u višestambenoj zgradi / kući, kompletno uređen stan, cca 20 minuta lagane šetnje udaljen od Jaruna i jezera.
            Stan je južne orijentacije, klimatiziran i ima veliki balkon sa pogledom na krovove trešnjevačkih kućica, u mirnom okruženju, zaštićen od buke tramvaja i prometnica, ali nadomak istih.
            Kompletno je namješten - kuhinja, perilica rublja, ormar 240 x 200 , kvalitetan lezaj na razvlacenje 150 x 200, primjereno za par ili jednu osobu
            Parking je nenaplativ, a u dvorištu koje se zaključava, je stalak za bicikle.
            Preferiram nepušaće, no ako ste pušač, pušenje je dozvoljeno samo u vrtu.

            Cijena najma iznosi 600 eura plus fiksne režije 100 eura kroz cijelu godinu - zimi grijanje, a preko ljeta klima . U cijeni režija su uključeni svi troškovi.

            Mogučnost priključenja na internet (bez naknade).
            Polog (depozit) je obavezan u visini jedne stanarine i režija.
            Stan iznajmljujem na minimalno godinu dana. Moguće je stan iznajmiti i na kraće vrijeme pod posebnim uvjetima.
            Dostupna sam na Viber i Whatsapp.
            Ljubazno molim agencije, da me ne kontaktiraju.
            HVALA!""",

        extractions=[
            lx.data.Extraction(
                extraction_class="location",
                extraction_text="Trešnjevka - Ljubljanica",
                attributes={
                    "neighborhood": "Tršnjevka",
                    "street": "Ljubljanica"
                }
            ),
            lx.data.Extraction(
                extraction_class="rooms",
                extraction_text="Stan se sastoji od 2 velike spavace sobe, kuhinje open space i dnevnog boravka s lezajem",
                attributes={
                    "kitchen": "1"
                }
            ),
            lx.data.Extraction(
                extraction_class="balcony",
                extraction_text="ima veliki balkon",
                attributes={
                    "balcony": "true",
                }
            ),
            lx.data.Extraction(
                extraction_class="parking",
                extraction_text="Parking je nenaplativ",
                attributes={
                    "parking": "true",
                }
            ),
            lx.data.Extraction(
                extraction_class="price",
                extraction_text="Cijena najma iznosi 600 eura plus fiksne režije 100 eura kroz cijelu godinu",
                attributes={
                    "price_raw": "700"
                }
            )
        ]
    ),
    lx.data.ExampleData(
        text="""NAZOVITE NA 0915948193

            NAPOMENA:
            PROSTOR SE IZNAJMLJUJE ISKLJUČIVO TVRTKAMA ZA RADNIKE

            MOGUĆNOST UZIMANJA CIJELOG PROSTORA U PUNOM KAPACITETU ILI POJEDINAČNO PO SOBAMA.

            Novouređeni smještaj za radnike površine 495 m2 sa ukupno 12 soba, kapaciteta 64 osobe.
            Sobe su kapaciteta 4 osobe (9 soba) i 6 osoba (3 sobe)
            Samostalna zgrada bez stanara na frenkventnoj lokaciji na Aveniji Dubarava.
            Prostor se nalazi na Aveniji Dubrava, 70 metara od tramvajske i busne stanice.
            Svi sadržaji (drogerijama,samoposluga,caffe bar...) su na 50 metara od prostora
            U prostoru se nalazi prostrani dnevni boravak površine 60 m2 sa 4 kuhinjska bloka.
            Sanitarnih čvorova u prostoru :
            9 tuš kabina
            9 wc-a
            10 umivaonika
            Prostor je pod video nadzorom 24/7
            U prostoru se nalazi veseraj sa 6 perilica i 6 sušilica koje može biti I veseraj i spremište.

            U cijenu najma su uključeni režijski troškovi.

            Cijena najma iznosi 200,00 eura/po osobi + polog. Potpis ugovora obavezan.
            Mogućnost izdavanja R1 računa (200,00 eura/po osobi/mjesečno + PDV)
            """,
        extractions=[
            lx.data.Extraction(
                extraction_class="location",
                extraction_text="na frenkventnoj lokaciji na Aveniji Dubarava.",
                attributes={
                    "street": "Avenija Dubrava"
                }
            ),
            lx.data.Extraction(
                extraction_class="size",
                extraction_text="površine 495 m2",
                attributes={
                    "size": "495"
                }
            ),
            lx.data.Extraction(
                extraction_class="rooms",
                extraction_text="sa ukupno 12 soba",
                attributes={
                    "room_num": "12"
                }
            ),
            lx.data.Extraction(
                extraction_class="price",
                extraction_text="Cijena najma iznosi 200,00 eura/po osobi",
                attributes={
                    "price_raw": "200"
                }
            ),
        ]
    )
]

def extract_apartment_data(description_text: str) -> dict:
    """
    Ekstrahira strukturirane podatke o stanu iz teksta opisa koristeći LangExtract.
    """
    try:
        result = lx.extract(
            text_or_documents=description_text,
            prompt_description=prompt_1,
            examples=examples,
            model_id="gemini-2.5-flash",
        )

        extracted_data = {}
        # Make sure to always save the raw description
        extracted_data["raw_description"] = description_text

        for extraction in result.extractions:
            # Mapiranje LangExtractovog extraction_class i atributa na shemu
            # Ova dio zahtijeva pažljivo mapiranje na temelju sheme definirane u 4.2
            # Za jednostavna polja, koristite izravno extraction_class.
            # Za složene atribute, koristite rječnik 'attributes'.
            field_name_map = {
                "vrsta_nekretnine": "vrsta_nekretnine",
                "lokacija": "lokacija",
                "povrsina_kvm": "povrsina_kvm",
                "broj_spavacih_soba": "broj_spavacih_soba",
                "broj_kupaonica": "broj_kupaonica",
                "cijena_eur": "cijena_eur",
                "rezije_fiksne_eur": "rezije_fiksne_eur",
                "polog_eur": "polog_eur",
                "trajanje_najma_mjeseci": "trajanje_najma_mjeseci",
                "je_namjesten": "je_namjesten",
                "ima_parking": "ima_parking",
                "ima_garazni_parking": "ima_garazni_parking",
                "ima_balkon": "ima_balkon",
                "ima_vrt": "ima_vrt",
                "ima_klimu": "ima_klimu",
                "ima_perilicu_rublja": "ima_perilicu_rublja",
                "dozvoljeni_ljubimci": "dozvoljeni_ljubimci",
                "dozvoljeno_pusenje_unutra": "dozvoljeno_pusenje_unutra",
                "blizina_znacajnih_mjesta": "blizina_znacajnih_mjesta",
                "kontakt_viber": "kontakt_viber",
                "kontakt_whatsapp": "kontakt_whatsapp",
                "agencije_iskljucene": "agencije_iskljucene",
                # "opis_sirov" se obrađuje zasebno
            }

            if extraction.extraction_class in field_name_map:
                target_field = field_name_map[extraction.extraction_class]
                if "value" in extraction.attributes:
                    extracted_data[target_field] = extraction.attributes["value"]
                elif extraction.extraction_class == "blizina_znacajnih_mjesta" and "value" in extraction.attributes:
                    extracted_data[target_field] = extraction.attributes["value"]
                else:
                    extracted_data[target_field] = extraction.extraction_text # Za stringove bez specifičnih atributa
            # Posebna obrada za slučajeve gdje se vrijednost mora izračunati ili zaključiti bez eksplicitnog atributa 'value'
            if extraction.extraction_class == "polog_eur" and extracted_data.get("cijena_eur") is not None and extracted_data.get("rezije_fiksne_eur") is not None:
                if "jedne stanarine i režija" in extraction.extraction_text:
                    extracted_data["polog_eur"] = extracted_data["cijena_eur"] + extracted_data["rezije_fiksne_eur"]
                elif "dvije mjesečne stanarine" in extraction.extraction_text and extracted_data.get("cijena_eur") is not None:
                    extracted_data["polog_eur"] = extracted_data["cijena_eur"] * 2

        return extracted_data
    except Exception as e:
        print(f"Greška pri ekstrakciji podataka: {e}")
        return {"opis_sirov": description_text, "error": str(e)}

# Primjer korištenja s korisnički dostavljenim opisima
listing_descriptions =

all_extracted_data = []
for i, desc in enumerate(listing_descriptions):
    print(f"Obrada opisa {i+1}...")
    extracted = extract_apartment_data(desc)
    all_extracted_data.append(extracted)
    print(json.dumps(extracted, indent=2, ensure_ascii=False))
    print("-" * 50)

# Opcionalno: Generiranje interaktivne HTML vizualizacije za pregled
# Za generiranje vizualizacije, 'result' objekt iz lx.extract mora biti spremljen.
# lx.io.save_html(result, "apartment_extraction_visualization.html")