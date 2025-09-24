# **Sveobuhvatni vodič za ekstrakciju strukturiranih podataka o oglasima za stanove s Njuškalo.hr pomoću LangExtracta**

**Sažetak**

Ovo izvješće pruža iscrpan i nijansiran vodič za ekstrakciju strukturiranih podataka o oglasima za stanove s njuskalo.hr, istaknute hrvatske online platforme za oglase, koristeći napredne mogućnosti Googleove biblioteke langextract. Detaljno se razmatraju složenosti akvizicije podataka iz dinamičkih web izvora, predlažući robusne strategije web scrapinga, uključujući potencijal za obrnuti inženjering internog JSON:API-ja Njuškalo.hr. Ključni fokus stavljen je na pedantan dizajn sheme podataka o stanovima i umijeće inženjeringa upita s langextractom, posebno se baveći zamršenostima hrvatske terminologije nekretnina i snagom učenja iz nekoliko primjera (few-shot learning) za ekstrakciju vođenu velikim jezičnim modelima (LLM). Izvješće nadalje pokriva kritične aspekte validacije podataka, operativne robusnosti, skalabilnosti i etičkih razmatranja, nudeći holistički okvir za transformaciju nestrukturiranih narativa o nekretninama u djelotvorne, strukturirane skupove podataka.

## **1\. Uvod: Vrijednost strukturiranih podataka o nekretninama**

Digitalno doba transformiralo je tržište nekretnina, pri čemu online platforme poput njuskalo.hr služe kao primarna središta za oglase nekretnina. Međutim, velika većina vrijednih informacija unutar tih oglasa često se nalazi u nestrukturiranim opisima prirodnim jezikom. Transformacija ovog sirovog teksta u strukturirane, strojno čitljive podatke ključna je za naprednu analitiku, predviđanje tržišnih trendova, modele automatizirane procjene i konkurentsku inteligenciju. Ovaj će odjeljak utvrditi kritičnu potrebu za robusnim metodologijama ekstrakcije informacija u domeni nekretnina.

### **1.1 Rast potražnje za strukturiranim podacima o nekretninama**

Strukturirani podaci o nekretninama temelj su za sofisticiranu analizu tržišta, razvoj investicijskih strategija, učinkovito urbanističko planiranje i pružanje personaliziranih preporuka korisnicima. Omogućuju dublje razumijevanje dinamike tržišta, identificiranje podcijenjenih ili precijenjenih nekretnina te predviđanje budućih trendova. Bez strukturiranih podataka, takve se analize svode na površne procjene ili dugotrajne, ručne procese.

Ručno prikupljanje podataka i tradicionalne pretrage temeljene na ključnim riječima pokazuju inherentna ograničenja kada je riječ o postizanju sveobuhvatnih uvida. Ljudska intervencija u prikupljanju podataka sklona je pogreškama i izuzetno je spora, što rezultira zastarjelim tržišnim uvidima. Njuškalo.hr, kao vodeća platforma za oglase u Hrvatskoj 1, generira ogroman volumen novih oglasa svakodnevno. Povećani volumen i brzina online oglasa za nekretnine zahtijevaju automatizirana, skalabilna rješenja za ekstrakciju. Ručna obrada nije samo financijski neisplativa, već uvodi i ljudske pogreške te značajnu latenciju, čineći tržišne uvide zastarjelima. Ovaj trend potiče usvajanje naprednih tehnologija obrade prirodnog jezika (NLP) i LLM-ova za prikupljanje podataka u stvarnom vremenu s visokom preciznošću.

### **1.2 Izazovi ekstrakcije informacija iz nestrukturiranog teksta**

Ekstrakcija informacija iz opisa nekretnina na prirodnom jeziku predstavlja značajne složenosti za obradu prirodnog jezika. Opisi su često puni varijacija u formulaciji, kolokvijalizama i implicitnih informacija koje je teško uhvatiti tradicionalnim metodama. Na primjer, ista značajka može biti opisana na više načina, a ključni detalji mogu biti skriveni u dugim, deskriptivnim paragrafima. Dodatno, s obzirom na to da je hrvatski jezik s relativno manje dostupnih jezičnih resursa za NLP u usporedbi s engleskim, razvoj robusnih rješenja za ekstrakciju postaje još izazovniji.

Problem "ispuštanja podataka" (data exhaust) posebno je izražen u ovom kontekstu. Vrijedne informacije ostaju zarobljene unutar slobodnog teksta, nedostupne za automatsku analizu. Tradicionalni modeli NLP-a temeljeni na pravilima ili statistici često se muče s inherentnom varijabilnošću i semantičkom bogatstvom opisa nekretnina, posebno u kontekstu jezika s manje dostupnih resursa poput hrvatskog. Postojeći hrvatski NLP modeli, poput onih dostupnih u spaCy-u ili Stanza-i, mogu imati ograničene vrste entiteta ili niže F1 rezultate za specifične domene.3 Ova ograničenja stvaraju značajan plafon performansi za konvencionalne pristupe, naglašavajući potrebu za prilagodljivijim rješenjima svjesnim konteksta, poput LLM-ova.

### **1.3 Predstavljanje LangExtracta: Promjena paradigme u ekstrakciji informacija**

LangExtract je Python biblioteka koja koristi LLM-ove za ekstrakciju strukturiranih informacija iz nestrukturiranih tekstualnih dokumenata na temelju korisnički definiranih uputa.5 Ova biblioteka predstavlja značajnu evoluciju u odnosu na tradicionalne NLP alate, apstrahirajući složenost obuke modela i fokusirajući se na inženjering upita. To demokratizira naprednu ekstrakciju informacija, čineći je dostupnom širem krugu developera i stručnjaka za domenu koji možda nemaju duboko znanje o strojnom učenju.7

Ključne prednosti LangExtracta uključuju:

* **Prilagodljivost bez finog podešavanja modela:** LangExtract se prilagođava potrebama bez zahtjeva za finim podešavanjem modela, iskorištavajući "svjetsko znanje" LLM-a.5 To je značajna prednost u odnosu na tradicionalne NLP modele koji zahtijevaju opsežne označene skupove podataka i značajne računalne resurse za obuku.8  
* **Precizno uzemljenje izvora:** Biblioteka može mapirati svaki ekstrahirani entitet natrag na njegove točne pomake znakova u izvornom tekstu, omogućujući vizualno isticanje i provjeru.5 Ova značajka je neprocjenjiva za otklanjanje pogrešaka i osiguravanje kvalitete podataka.  
* **Izlazi usklađeni sa shemom:** LangExtract koristi "kontrolirane tehnike generiranja" i "primjere s nekoliko snimaka" kako bi vodio LLM da proizvodi izlaz koji je u skladu s unaprijed definiranom JSON shemom.10 To rješava problem nedeterminizma često povezan s izlazima sirovih LLM-ova.  
* **Obrada dugih dokumenata:** Uključuje napredne strategije poput dijeljenja teksta na segmente (chunking), paralelne obrade i višestrukih prolaza ekstrakcije kako bi se poboljšala preciznost i točnost za duge tekstove.7 Ovo je posebno relevantno za opsežne opise stanova.  
* **Fleksibilna podrška za LLM pozadinske sustave:** Podržava LLM-ove temeljene na oblaku (poput Googleove obitelji Gemini, preporučeni gemini-2.5-flash ili gemini-2.5-pro za složenije zadatke) i lokalne modele putem Ollame, s mogućnošću proširenja na druge API-je trećih strana.5

LangExtract je osmišljen za postizanje rezultata s "tek nekoliko redaka koda" 5 i nudi "jednostavnu postavku" 8, što ga čini prikladnim za zahtjev za "jednostavnom skriptom". Njegova sposobnost da automatski rukuje dijeljenjem dugačkih ulaza i konstruiranjem JSON izlaza iz entiteta i pomaka, što su uobičajene poteškoće u tradicionalnoj integraciji LLM-a, dodatno pojednostavljuje proces.8

### **1.4 Ciljevi i struktura izvješća**

Cilj ovog izvješća je pružiti sveobuhvatan okvir za ekstrakciju strukturiranih podataka o oglasima za stanove s Njuškalo.hr. Izvješće će se baviti akvizicijom sirovih podataka, detaljnim dizajnom sheme ekstrakcije, tehnikama inženjeringa upita za LangExtract, te naprednim operativnim razmatranjima. Strukturirano je kako slijedi:

* **Uvod:** Postavlja kontekst i važnost strukturiranih podataka o nekretninama.  
* **Razumijevanje Njuškalo.hr:** Analizira platformu kao izvor podataka.  
* **Akvizicija podataka s Njuškalo.hr:** Detaljno opisuje strategije web scrapinga.  
* **Ekstrakcija strukturiranih informacija s LangExtractom:** Objašnjava primjenu LangExtracta i inženjering upita.  
* **Napredna razmatranja i operativne najbolje prakse:** Pokriva validaciju, robusnost, skalabilnost i usporedbu s drugim NLP pristupima.  
* **Zaključak i budući smjerovi:** Sažima nalaze i predlaže daljnje korake.

## **2\. Razumijevanje Njuškalo.hr: Pejzaž izvora podataka**

Učinkovita ekstrakcija informacija počinje temeljitim razumijevanjem izvora. Njuškalo.hr, kao najveća online platforma za oglase u Hrvatskoj, ima jedinstvene karakteristike koje utječu na akviziciju podataka i naknadni proces ekstrakcije.

### **2.1 Njuškalo.hr kao platforma za oglase**

Njuškalo.hr je opisana kao "najveća online stranica za oglase u Hrvatskoj" 12 i "vodeća platforma za tržište u Hrvatskoj i Sloveniji".1 Bilježi "preko 500.000 dnevnih posjeta" 2, što ukazuje na visok volumen korisničkih aktivnosti i bogat izvor podataka. Platforma omogućuje korisnicima jednostavno pretraživanje, filtriranje oglasa i pronalaženje nekretnina prema preferencijama poput vrste nekretnine, cijene i lokacije.13

**Tehnološki stack:** Pozadinski sustav Njuškalo.hr "služi našim frontendovima putem API-ja koristeći JSON:API standard".1 Glavni programski jezik za backend je PHP (Symfony), s MySQL-om za perzistenciju podataka, Elasticom za pretraživanje i Redisom za keširanje.1 Python se koristi za znanost o podacima.1 Mobilne aplikacije također komuniciraju putem JSON:API-ja.1 Eksplicitno spominjanje JSON:API backenda ključan je tehnički detalj. To sugerira da bi izravna interakcija s API-jem, umjesto isključivo parsiranja HTML-a, mogla biti stabilnija i učinkovitija metoda za akviziciju podataka. API-ji su dizajnirani za programski pristup i obično su stabilniji od HTML struktura, koje se često mijenjaju zbog A/B testiranja ili redizajna korisničkog sučelja.14

**Etička i pravna razmatranja (Robots.txt):** Iako katalozi.njuskalo.hr/robots.txt prikazuje Disallow: 15,

robots.txt za glavnu domenu njuskalo.hr nije eksplicitno naveden u dostupnim informacijama. Opće najbolje prakse web scrapinga nalažu provjeru robots.txt datoteke prije bilo kakvog indeksiranja.16 Njuškalo.hr također navodi da "dopušta tražilicama prikupljanje podataka koje ste objavili" 17, što implicira opću otvorenost prema automatiziranom prikupljanju podataka. Međutim, specifična pravila za botove koji nisu tražilice mogu se razlikovati. Izjava o dopuštanju tražilicama prikupljanja podataka 17 sugerira nijansiran pristup bot prometu. Iako

robots.txt možda ne zabranjuje eksplicitno sve indeksiranje, agresivno ili neautentificirano scraping i dalje može aktivirati mjere protiv botova.18 To znači da, čak i uz dopuštenu

robots.txt datoteku, odgovorna strategija scrapinga mora uključivati tehnike za oponašanje ljudskog ponašanja i upravljanje brzinom zahtjeva kako bi se izbjegla detekcija i blokada.

### **2.2 Dekonstrukcija opisa oglasa za stanove**

Analiza dostavljenih primjera oglasa otkriva bogat skup atributa koje je potrebno ekstrahirati. Razumijevanje ovih atributa i njihove jezične varijacije ključno je za učinkovit inženjering upita za LLM.

**Ključne točke podataka:**

* **Lokacija:** Trešnjevka \- Ljubljanica, ulici Branka Perice, Sigetu, Britanskom trgu, Heinzelove i Vukovarske ulice.  
* **Vrsta nekretnine:** Implicitno "stan" (stan, dvosobni stan, trosoban stan, garsonijera).  
* **Površina:** 55 m2, 125 m2, 37.55 m2, 50 m2, 70 m2, 38 m2, 58 m2.  
* **Broj soba/spavaćih soba:** dvosobni stan (dvije spavaće sobe), trosoban stan (tri spavaće sobe), 4 spavaće sobe, garsonijera (studio apartman).  
* **Cijena i valuta:** 600 eura, 100 eura, 1200E.  
* **Režije:** fiksne režije 100 eura, U cijeni režija su uključeni svi troškovi, Najamnina \+ režije \+ polog.  
* **Polog/Kaucija:** Polog (depozit) je obavezan u visini jedne stanarine i režija, Polog u visini jednog mjesečnog najma, Polog je u visini od dvije mjesečne stanarine.  
* **Uvjeti najma:** minimalno godinu dana, dugoročno, minimalan rok od godine dana, ugovor na 12 mjeseci.  
* **Sadržaji/Značajke:** klimatiziran, veliki balkon, perilica rublja, ormar, kvalitetan ležaj na razvlačenje, parking je nenaplativ, stalak za bicikle, garažno parkirno mjesto, spremište, etažno grijanje, gradsku toplanu, terasa s pripadajućim vrtom, šuma, kućni ljubimci nisu dozvoljeni, vlastito garažno mjesto, 3 kupaonice s WC-om, 1 WC-om za goste, vrt, atrij.  
* **Blizina/Detalji lokacije:** 3 minute udaljeno od tramvajske stanice i autobusa, neposrednoj blizini Konzuma, Studenca, pošte, bankomata, kafića, 20 minuta lagane šetnje udaljen od Jaruna i jezera, Blizina Heinzelove i Vukovarske ulice, Blizina javnog gradskog prijevoza i svih potrebnih sadržaja, Pristupačnost strogog centra je u svega nekoliko minuta hoda, Do Britanskog trga je svega 800 m, Za 5-6 min hodom ste na Britancu, a za 15 min na Trgu bana Jelačića, Blizina tramvaja, busa, vrtića, škole, doma zdravlja, Avenue Malla, Blizina britanske, njemačke i francuske škole.  
* **Ostalo:** južne orijentacije, mirnom okruženju, zaštićen od buke tramvaja i prometnica, kompletno namješten, novo namješten, odmah useljiv, prizemlju zgrade, slijepoj i mirnoj ulici, nepušaće, pušenje je dozvoljeno samo u vrtu, Mogućnost priključenja na internet (bez naknade), Dostupna sam na Viber i Whatsapp, Agencije isključene, djelomično namješten, pogodno za ljude s posebnim potrebama.

Sveobuhvatni rječnik hrvatskih pojmova u nekretninama:  
Razumijevanje specifične terminologije ključno je za točnu ekstrakciju. Sljedeći pojmovi često se pojavljuju u hrvatskim oglasima za nekretnine 20:

* **Stan:** Opći pojam za stan ili apartman. Raspon veličina od malih garsonijera do velikih stanova s više soba.  
  * **Garsonijera:** Mali studio apartman, obično jedna prostorija koja služi kao spavaća i dnevna zona, s kupaonicom i malom kuhinjom.  
  * **Jednosobni Stan:** Doslovno "jednosobni stan", ali se obično podrazumijeva kao prostor s odvojenim dnevnim boravkom, kuhinjom i jednom spavaćom sobom.  
  * **Dvosobni Stan:** Slično kao gore, ali s dvije spavaće sobe.  
  * **Trosobni Stan:** Stan s tri spavaće sobe.  
  * **Četverosobni Stan:** Stan s četiri spavaće sobe.  
* **Kuća:** Samostojeća kuća.  
  * **Vikendica:** Kuća za odmor, često na obali ili u ruralnim područjima.  
  * **Dvojna kuća:** Kuća koja dijeli zid s drugom kućom.  
  * **Samostojeća kuća:** Samostalna kuća koja ne dijeli zid sa susjednim kućama.  
* **Vila:** Velika, obično luksuzna kuća, često s vrtom i bazenom.  
* **Soba:** Soba za najam unutar veće kuće ili stana.  
  * **Jednokrevetna soba:** Soba s jednim krevetom.  
  * **Dvokrevetna soba:** Soba s dva kreveta ili bračnim krevetom.  
* **Najam:** Opći pojam za najam.  
  * **Najmodavac:** Vlasnik nekretnine ili stanodavac.  
  * **Najmoprimac:** Najmoprimac (osoba koja unajmljuje nekretninu).  
  * **Mjesečna najamnina:** Mjesečna najamnina.  
* **Prodaja:** Opći pojam za prodaju.  
  * **Prodavatelj:** Prodavatelj nekretnine.  
  * **Kupac:** Kupac.  
  * **Cijena po kvadratu:** Cijena po kvadratnom metru.  
  * **Zaloga:** Polog koji kupac obično plaća kako bi osigurao nekretninu.  
* **Režije:** Mjesečni računi za režije (voda, plin, struja).  
  * **Paušal:** Fiksna naknada za režije, ponekad se koristi u kratkoročnim najmovima.  
* **Dodatni pojmovi:**  
  * **Namješten/Nenamješten:** Namješteno/Nenamješteno.  
  * **Kaucija:** Sigurnosni polog, često zamjenjiv s "Polog" u kontekstu najma.  
  * **Održavanje:** Naknade za održavanje zgrade.  
  * **Etažno vlasništvo:** Vlasništvo nad etažom.  
  * **Suvlasništvo:** Suvlasništvo.

Varijabilnost u načinu na koji je "polog" formuliran (polog, depozit, kaucija) i eksplicitno spominjanje "fiksnih režija" (fiksne režije, paušal) ključni su za točnu ekstrakciju. LLM, uz odgovarajuće upute i primjere s nekoliko snimaka, može zaključiti i normalizirati ove varijacije u dosljedno polje sheme, što bi sustavima temeljenim na pravilima bilo teško. To naglašava prednost LangExtracta u rukovanju semantičkim varijacijama i implicitnim značenjima. Na primjer, "dvosobni stan" 20 implicira dvije spavaće sobe, što LLM može zaključiti, dok bi ga sustav temeljen na pravilima mogao pogrešno protumačiti kao "dvije sobe" bez specifičnih pravila.

**Anotirani primjeri:** Svaki korisnički dostavljeni primjer opisa može se predstaviti s istaknutim anotacijama koje demonstriraju ciljane entitete za ekstrakciju. Na primjer:

* **Originalni tekst:** "Iznajmljuje se dvosobni stan na šestom katu zgrade u ulici Branka Perice. Stan ima površinu od 55 m2..."  
* **Anotacije (konceptualno):**  
  * property\_type: "stan" (iz "dvosobni stan")  
  * num\_bedrooms: 2 (inferirano iz "dvosobni stan")  
  * location: "ulici Branka Perice"  
  * area\_sqm: 55.0

Ove anotacije služe kao vizualni vodič za definiciju sheme i inženjering upita, pomažući LLM-u da razumije točno koje informacije treba izdvojiti i kako ih strukturirati.

## **3\. Akvizicija podataka s Njuškalo.hr: Strategije web scrapinga**

Akvizicija sirovih opisa oglasa za stanove s njuskalo.hr temeljni je korak. S obzirom na dinamičnu prirodu platforme, robusna i prilagodljiva strategija scrapinga je ključna.

### **3.1 Izazovi dinamičkog web sadržaja**

**Renderiranje JavaScripta:** Mnoge moderne web stranice, uključujući Njuškalo.hr, učitavaju sadržaj dinamički pomoću JavaScripta. To znači da početni HTML dohvaćen jednostavnim bibliotekama poput requests možda neće sadržavati cjelokupni opis oglasa, što zahtijeva bezglavi preglednik (headless browser) za renderiranje stranice.21 Bezglavi preglednik simulira interakciju ljudskog korisnika s web stranicom, izvršavajući JavaScript i osiguravajući da se sav sadržaj, uključujući dinamički učitane opise, pravilno prikaže prije parsiranja.

**Mehanizmi za detekciju botova:** Web stranice koriste različite tehnike za otkrivanje i blokiranje automatiziranog scrapinga. To uključuje ograničenja brzine IP adresa, analizu User-Agent zaglavlja, analizu ponašanja (npr. brzi klikovi, predvidljivi obrasci) i zastavice bezglavih preglednika.18 Ove mjere imaju za cilj zaštititi resurse web stranice i spriječiti zlouporabu. Korištenje bezglavih preglednika poput Playwrighta 22 za Njuškalo.hr skrapere izravno potvrđuje izazov dinamičkog sadržaja. Međutim, samo korištenje bezglavog preglednika nije dovoljno; sofisticirane mjere protiv botova zahtijevaju oponašanje ljudskog ponašanja, rotiranje User-Agenta i potencijalno korištenje proxyja.18 To znači da čak i "jednostavna skripta" mora uključivati složeniji sloj za detekciju botova kako bi se osigurala održiva operacija.

### **3.2 Odabir alata za web scraping**

Odabir pravih alata ključan je za učinkovito i održivo prikupljanje podataka s Njuškalo.hr.

**Komparativna analiza:**

* **requests \+ BeautifulSoup:** Ove biblioteke su jednostavne za korištenje i učinkovite za statički HTML.21 Međutim, ne mogu izvršavati JavaScript, što ih čini neučinkovitima za web stranice koje dinamički učitavaju sadržaj, poput Njuškalo.hr.  
* **Playwright / Selenium (Bezglavi preglednici):** Ovi alati su ključni za dinamički sadržaj.21 Oni automatiziraju interakcije preglednika, omogućujući izvršavanje JavaScripta i renderiranje cijele stranice. Playwright se preporučuje zbog svoje moderne API-ja, brzine i lakoće korištenja u usporedbi sa Seleniumom. Nakon što Playwright renderira stranicu,  
  BeautifulSoup se može koristiti za učinkovito parsiranje dobivenog HTML-a.22 Prisutnost projekata poput  
  xxzoltanxx/NjuskaloScraper koji koriste Playwright i BeautifulSoup 22 potvrđuje ovu optimalnu kombinaciju za Njuškalo.hr.

**Tablica: Usporedba pristupa web scrapingu za Njuškalo.hr**

| Metoda | Prednosti (za Njuškalo.hr) | Nedostaci (za Njuškalo.hr) | Prikladnost za Njuškalo.hr |
| :---- | :---- | :---- | :---- |
| requests \+ BeautifulSoup | Jednostavnost implementacije, brzina za statički sadržaj. | Ne obrađuje JavaScript, ne može vidjeti dinamički učitan sadržaj. | Niska |
| Playwright / Selenium | Obrađuje dinamički sadržaj (JavaScript), simulira ljudsku interakciju, omogućuje ekstrakciju potpunog opisa oglasa. | Zahtijeva više resursa (pokreće preglednik), podložan detekciji botova, sporiji od direktnih HTTP zahtjeva. | Srednja |
| Obrnuti inženjering API-ja | Stabilnost (API-ji se rjeđe mijenjaju od HTML-a), učinkovitost (dobiva strukturirane podatke izravno), brže, manje resursno intenzivno, lakše za skaliranje. | Zahtijeva tehničko znanje za otkrivanje API-ja, može zahtijevati rješavanje autentifikacije/kolačića, API možda ne izlaže sve podatke iz opisa slobodnog teksta. | Visoka |

Istraživanje obrnutog inženjeringa JSON:API-ja Njuškalo.hr:  
Njuškalo.hr jasno navodi da njegov backend "služi našim frontendovima putem API-ja koristeći JSON:API standard" 1 i da "Mobilne aplikacije... JSON:API je jezik kojim komuniciramo s backendom".1 To je snažna indikacija postojanja robusnog, internog API-ja.

Metodologija za obrnuti inženjering API-ja uključuje korištenje alata za razvoj preglednika (Network tab), proxy sniffera poput Fiddlera ili Burpa, te alata poput Postmana za testiranje zahtjeva.14 Ključni koraci uključuju pronalaženje izvora podataka (npr. promatranje mrežnog prometa prilikom učitavanja stranice), testiranje API zahtjeva izvan preglednika, razumijevanje strukture zahtjeva i odgovora te rukovanje autentifikacijom i kolačićima.14

Iako je korisnik zatražio "jednostavnu skriptu" koja koristi langextract na opisima, postojanje JSON:API-ja 1 implicira superiornu, stabilniju i učinkovitiju strategiju akvizicije podataka. Ovaj API bi vjerojatno pružio strukturirane podatke izravno (poput cijene, veličine, broja soba), zaobilazeći potrebu za scrapingom HTML-a za te podatke. LangExtract bi se tada primarno koristio za obradu  
*samog teksta opisa*, koji je često polje slobodnog teksta čak i u strukturiranim API-jima. To pomiče ulogu LangExtracta s primarnog ekstraktora na specijalizirani NLP alat za najizazovnije, nestrukturirane dijelove podataka. Ovakav pristup rezultirao bi robusnijom i skalabilnijom arhitekturom.

**Pregled postojećih open-source Njuškalo skrepera:** Nekoliko open-source projekata na GitHubu potvrđuje izvedivost scrapinga Njuškalo.hr i pruža praktične primjere odabira alata i formata izlaza. xxzoltanxx/NjuskaloScraper 22 koristi Playwright i BeautifulSoup za spremanje podataka u JSON formatu i podržava scraping kategorija ili cijelih kartica.

mratkovic/njuskalo-notifier 29 je skreper koji upozorava kada se pojave novi oglasi, stvarajući SQLite bazu podataka. Postoji i

mario-mestrovic/njuskalo-scraper-function.30 Prisutnost ovih projekata ukazuje na poznatu metu za scraping i potvrđuje potrebu za bezglavim preglednicima.

### **3.3 Implementacija Njuškalo.hr skrepera**

Akvizicija opisa pojedinog oglasa:  
Za akviziciju cjelovitog opisa oglasa s Njuškalo.hr, preporučuje se korištenje Playwrighta. Sljedeći pseudo-kod prikazuje osnovnu strukturu Python skripte za dohvaćanje teksta opisa:

Python

from playwright.sync\_api import sync\_playwright

def get\_listing\_description(url: str) \-\> str:  
    """  
    Dohvaća glavni tekst opisa oglasa s Njuškalo.hr koristeći Playwright.  
    """  
    with sync\_playwright() as p:  
        browser \= p.chromium.launch(headless=True) \# Pokreće preglednik u bezglavnom načinu  
        page \= browser.new\_page()  
        try:  
            page.goto(url, wait\_until="domcontentloaded", timeout=60000) \# Navigacija na URL i čekanje učitavanja DOM-a  
            \# Identifikacija HTML selektora za blok opisa.  
            \# OVO JE PRIMJER SELEKTORA I TREBA GA PROVJERITI NA AKTUALNOJ STRANICI NJUSKALO.HR.  
            \# Uobičajeni obrasci uključuju div elemente s klasama poput 'description-content', 'oglas-description',  
            \# ili slične, koje sadrže glavni tekst oglasa.  
            \# Budući da izravan pristup Njuškalo.hr putem dostavljenih poveznica nije bio moguć \[31, 32, 33\],  
            \# specifični selektor mora biti utvrđen inspekcijom žive stranice.  
            description\_element \= page.locator('div.ClassContainingDescription') \# Zamijenite s ispravnim selektorom  
            description\_text \= description\_element.inner\_text()  
            return description\_text  
        except Exception as e:  
            print(f"Greška pri dohvaćanju opisa s {url}: {e}")  
            return ""  
        finally:  
            browser.close()

\# Primjer korištenja (potrebno zamijeniti URL stvarnim URL-om oglasa)  
\# listing\_url \= "https://www.njuskalo.hr/nekretnine/primjer-oglasa-12345"  
\# description \= get\_listing\_description(listing\_url)  
\# print(description)

Skaliranje procesa scrapinga:  
Za skalabilno prikupljanje podataka, potrebno je implementirati strategije za rukovanje paginacijom na Njuškalo.hr (npr. iteriranje kroz stranice rezultata pretraživanja) i izbjegavanje blokada.

* **Upravljanje brzinom zahtjeva i izbjegavanje IP blokada:**  
  * **Uvođenje kašnjenja:** Uvođenje nasumičnih kašnjenja (time.sleep) između zahtjeva pomaže oponašati ljudsko ponašanje i smanjuje rizik od detekcije botova.  
  * **Rotacija User-Agenta:** Promjena User-Agent zaglavlja za svaki zahtjev može pomoći u izbjegavanju detekcije.18  
  * **Korištenje proxyja:** Korištenje rotirajućih rezidencijalnih proxyja preporučuje se za pouzdanost, jer preusmjeravaju zahtjeve kroz različite IP adrese, čineći da svaki zahtjev izgleda kao da dolazi od prirodnog korisnika.18  
  * **Mehanizmi ponovnog pokušaja s eksponencijalnim odmakom:** Implementacija logike ponovnog pokušaja koja povećava vrijeme čekanja nakon svakog neuspjelog zahtjeva (zbog npr. privremenih blokada) pomaže u oporavku od grešaka bez preopterećenja poslužitelja.18

    Iako se tražila "jednostavna skripta", izvješće na stručnoj razini mora se baviti skalabilnošću i robusnošću, koje su ključne za svaki zadatak scrapinga u stvarnom svijetu. Projekti poput xxzoltanxx/NjuskaloScraper 22 i spominjanje "popravljenog buga bez ograničenja stranica" 22 neizravno ukazuju na izazove skaliranja i paginacije. Strategije za zaobilaženje detekcije botova 18 izravno su relevantne za dugoročno i održivo prikupljanje podataka s Njuškalo.hr.

## **4\. Ekstrakcija strukturiranih informacija s LangExtractom**

Nakon što su sirovi, nestrukturirani opisi oglasa za stanove prikupljeni, langextract preuzima ulogu transformacije tih podataka u čist, strukturirani format. Ovaj odjeljak detaljno opisuje osnovnu mehaniku langextracta i pedantan proces definiranja sheme ekstrakcije te izrade učinkovitih LLM upita.

### **4.1 LangExtract: Okvir za ekstrakciju pokretan LLM-om**

LangExtract je Python biblioteka koja koristi LLM-ove za ekstrakciju strukturiranih informacija na temelju korisnički definiranih uputa i primjera.5 Dizajnirana je za obradu nestrukturiranog teksta u strukturirane podatke, osiguravajući da ekstrahirani podaci odgovaraju izvornom tekstu (uzemljenje izvora).5

**Ključne značajke:**

* **Nema potrebe za finim podešavanjem modela:** LangExtract se prilagođava potrebama bez zahtjeva za finim podešavanjem, koristeći "svjetsko znanje" LLM-a.5 To je značajna prednost u odnosu na tradicionalne NLP modele koji zahtijevaju opsežne označene skupove podataka i značajne računalne resurse za obuku.8 Ova sposobnost "bez finog podešavanja" 5 predstavlja prekretnicu za nišne domene i jezike poput hrvatskog tržišta nekretnina. Umjesto da se zahtijeva tisuće ručno anotiranih primjera za obuku spaCy NER modela 34, LangExtract obećava pouzdanu ekstrakciju s "nekoliko dobro odabranih primjera".6 To značajno smanjuje prepreke za ulazak i vrijeme do vrijednosti za specijalizirane zadatke ekstrakcije informacija.  
* **Precizno uzemljenje izvora:** Biblioteka mapira svaki ekstrahirani entitet natrag na njegove točne pomake znakova u izvornom tekstu, omogućujući vizualno isticanje i provjeru.5 Ova značajka je neprocjenjiva za otklanjanje pogrešaka i osiguravanje kvalitete podataka.  
* **Izlazi usklađeni sa shemom:** LangExtract koristi "kontrolirane tehnike generiranja" i "primjere s nekoliko snimaka" kako bi vodio LLM da proizvodi izlaz koji je u skladu s unaprijed definiranom JSON shemom.10 To rješava problem nedeterminizma često povezan s izlazima sirovih LLM-ova.  
* **Rukovanje dugim dokumentima:** Uključuje strategije poput dijeljenja teksta na segmente (chunking), paralelne obrade i višestrukih prolaza ekstrakcije kako bi se poboljšala preciznost i točnost za duge tekstove.7 Ovo je posebno relevantno za opsežne opise stanova.  
* **Fleksibilna podrška za LLM pozadinske sustave:** Podržava LLM-ove temeljene na oblaku (poput Googleove obitelji Gemini, preporučeni gemini-2.5-flash ili gemini-2.5-pro za složenije zadatke) i lokalne modele putem Ollame, s mogućnošću proširenja na druge API-je trećih strana.5

**Prednosti u odnosu na tradicionalni NLP:** LangExtract nudi korisnički pristupačnu alternativu alatima poput BERT-a, Prodigyja i spaCyja smanjujući potrebu za podacima i računalnim resursima, fokusirajući se na učenje iz nekoliko primjera i pojednostavljene radne tokove.8 Dok tradicionalni NLP za hrvatski NER (spaCy, Stanza) zahtijeva obuku ili unaprijed obučene modele 3, LangExtract eksplicitno navodi da izbjegava fino podešavanje.5 To je izravan kontrast i ključna prednost za specifični problem korisnika, posebno s obzirom na nedostatak lako dostupnih, visoko specijaliziranih hrvatskih NLP modela za nekretnine.

### **4.2 Definiranje sheme ekstrakcije podataka o stanovima**

Dobro definirana shema je nacrt za strukturirane podatke. Ona osigurava dosljednost, olakšava naknadnu analizu i usmjerava proces ekstrakcije LLM-a. Shema mora uzeti u obzir i eksplicitno navedene činjenice i implicitno prenesene informacije. Na primjer, "dvosobni stan" 20 implicira dvije spavaće sobe, što LLM može zaključiti, dok bi sustav temeljen na pravilima mogao pogrešno protumačiti bez specifičnih pravila. Ova sposobnost LLM-a da koristi "svjetsko znanje" 5 ključna je za rukovanje takvim jezičnim nijansama.

**Tablica: Predložena shema podataka o oglasima za stanove**

| Naziv polja (hrvatski) | Naziv polja (engleski) | Tip podataka | Opis |
| :---- | :---- | :---- | :---- |
| vrsta\_nekretnine | property\_type | string | Vrsta nekretnine, npr. "stan", "garsonijera", "kuća", "soba". |
| lokacija | location | string | Primarna lokacija spomenuta u oglasu. |
| povrsina\_kvm | area\_sqm | float | Površina u kvadratnim metrima. |
| broj\_spavacih\_soba | num\_bedrooms | integer | Broj zasebnih spavaćih soba. Zaključuje se iz "jednosobni", "dvosobni", "trosoban", "4 spavaće sobe". "Garsonijera" se prevodi u 0\. |
| broj\_kupaonica | num\_bathrooms | integer | Broj kupaonica. |
| cijena\_eur | price\_eur | float | Cijena u eurima. |
| rezije\_fiksne\_eur | utilities\_fixed\_eur | float | Fiksni mjesečni troškovi režija u eurima, ako su navedeni kao "fiksne režije" ili "paušal". |
| polog\_eur | deposit\_eur | float | Iznos sigurnosnog pologa u eurima. Prepoznaje "Polog", "depozit", "kaucija". |
| trajanje\_najma\_mjeseci | rental\_duration\_months | integer | Minimalno trajanje najma u mjesecima. Zaključuje se iz "godinu dana", "12 mjeseci". |
| je\_namjesten | is\_furnished | boolean | Označava je li stan namješten. |
| ima\_parking | has\_parking | boolean | Istina ako je parking dostupan. |
| ima\_garazni\_parking | has\_garage\_parking | boolean | Istina ako je garažni parking dostupan. |
| ima\_balkon | has\_balcony | boolean | Istina ako stan ima balkon. |
| ima\_vrt | has\_garden | boolean | Istina ako stan ima vrt. |
| ima\_klimu | has\_air\_conditioning | boolean | Istina ako stan ima klima uređaj. |
| ima\_perilicu\_rublja | has\_washing\_machine | boolean | Istina ako stan ima perilicu rublja. |
| dozvoljeni\_ljubimci | allows\_pets | boolean | Istina ako su kućni ljubimci dozvoljeni. |
| dozvoljeno\_pusenje\_unutra | is\_smoking\_allowed\_indoors | boolean | Istina ako je pušenje dozvoljeno unutra. "Pušenje dozvoljeno samo u vrtu" implicira False. |
| blizina\_znacajnih\_mjesta | proximity\_landmarks | list\<string\> | Popis obližnjih točaka interesa ili orijentira. |
| kontakt\_viber | contact\_info\_viber | boolean | Istina ako je kontakt putem Vibera spomenut. |
| kontakt\_whatsapp | contact\_info\_whatsapp | boolean | Istina ako je kontakt putem WhatsAppa spomenut. |
| agencije\_iskljucene | agency\_excluded | boolean | Istina ako su agencije izričito isključene. |
| opis\_sirov | description\_raw | string | Izvorni, neekstrahirani tekst opisa. |

### **4.3 Izrada visokokvalitetnih upita i primjera s nekoliko snimaka (few-shot examples)**

Uspjeh ekstrakcije LangExtractom uvelike ovisi o kvaliteti upita i primjera.

**Principi učinkovitog inženjeringa upita za LangExtract:**

* **Jasnoća i specifičnost:** Upute moraju biti nedvosmislene, jasno definirajući što treba ekstrahirati i u kojem formatu.5  
* **Ekstrakcija točnog teksta naspram zaključivanja:** Eksplicitno uputite LLM da "koristi točan tekst za ekstrakcije. Ne parafrazirajte niti preklapajte entitete" tamo gdje je potrebno izravno uzemljenje.5 Za zaključene vrijednosti (poput broja spavaćih soba iz "dvosobni stan"), upit bi trebao voditi LLM da izvrši transformaciju.  
* **Strukturirani izlazni format:** Precizno navedite željenu JSON strukturu.  
* **Rukovanje višejezičnim kontekstom:** Iako LangExtract koristi LLM-ove sa svjetskim znanjem, pružanje primjera na hrvatskom jeziku ključno je za osiguravanje da LLM razumije nijanse specifične za domenu i kolokvijalizme.

Razvoj sveobuhvatnog LangExtract upita:  
Sljedeći detaljni upit artikulira zadatak ekstrakcije, željenu JSON shemu i specifične upute za rukovanje različitim vrstama podataka i jezičnim konstrukcijama pronađenim u hrvatskim oglasima za stanove.

Python

prompt \= textwrap.dedent("""\\  
Ekstrahirajte strukturirane podatke o oglasu za stan iz hrvatskog teksta.  
Izlaz mora biti JSON objekt u skladu sa sljedećom shemom:  
{  
    "vrsta\_nekretnine": "string", // npr., "stan", "garsonijera", "kuća", "soba"  
    "lokacija": "string",  
    "povrsina\_kvm": "float",  
    "broj\_spavacih\_soba": "integer", // Zaključite iz 'jednosobni', 'dvosobni', 'trosoban', '4 spavaće sobe'. 'garsonijera' \-\> 0\.  
    "broj\_kupaonica": "integer",  
    "cijena\_eur": "float",  
    "rezije\_fiksne\_eur": "float", // Ako je 'fiksne režije' ili 'paušal'  
    "polog\_eur": "float", // 'Polog', 'depozit', 'kaucija'  
    "trajanje\_najma\_mjeseci": "integer", // Zaključite iz 'godinu dana', '12 mjeseci'  
    "je\_namjesten": "boolean", // 'namješten', 'kompletno namješten', 'djelomično namješten'  
    "ima\_parking": "boolean", // 'parking', 'garažno parkirno mjesto', 'nenaplativ parking'  
    "ima\_garazni\_parking": "boolean", // 'garažno parkirno mjesto', 'vlastito garažno mjesto'  
    "ima\_balkon": "boolean", // 'balkon'  
    "ima\_vrt": "boolean", // 'vrt'  
    "ima\_klimu": "boolean", // 'klimatiziran', 'klima'  
    "ima\_perilicu\_rublja": "boolean", // 'perilica rublja'  
    "dozvoljeni\_ljubimci": "boolean", // 'kućni ljubimci dozvoljeni' ili 'nisu dozvoljeni'  
    "dozvoljeno\_pusenje\_unutra": "boolean", // 'pušenje dozvoljeno samo u vrtu' \-\> False  
    "blizina\_znacajnih\_mjesta": "list\<string\>", // Popis obližnjih točaka interesa  
    "kontakt\_viber": "boolean",  
    "kontakt\_whatsapp": "boolean",  
    "agencije\_iskljucene": "boolean", // 'agencije isključene', 'agencije, da me ne kontaktiraju'  
    "opis\_sirov": "string" // Izvorni puni tekst opisa  
}  
Osigurajte da se sve numeričke vrijednosti ekstrahiraju kao brojevi.  
Za booleanska polja, zaključite True ili False na temelju prisutnosti ili odsutnosti značajke.  
Ako vrijednost nije eksplicitno spomenuta ili se ne može zaključiti, izostavite polje.  
Koristite točan tekst za ekstrakcije stringova gdje je to moguće, osim ako je potrebno zaključivanje (npr. broj\_spavacih\_soba).  
Ne parafrazirajte niti preklapajte entitete.  
""")

**Tablica: Struktura upita i primjera za langextract**

Ova tablica je ključna za demonstraciju praktične primjene učenja iz nekoliko primjera. Prikazuje kako konstruirati lx.data.ExampleData objekte koristeći korisnički dostavljene isječke, izravno vodeći LLM-ovo razumijevanje željenog izlaznog formata i semantičkih interpretacija.

| Originalni tekst isječka | lx.data.Extraction objekti (primjer) | Objašnjenje/Obrazloženje |
| :---- | :---- | :---- |
| Trešnjevka \- Ljubljanica \- odlična lokacija \- studenti, ERASMUS, mlađe osobe Na odličnoj lokaciji i samo 3 minute udaljeno od tramvajske stanice i autobusa, u neposrednoj blizini Konzuma, Studenca, pošte, bankomata, kafića...iznajmljujem u višestambenoj zgradi / kući, kompletno uređen stan, cca 20 minuta lagane šetnje udaljen od Jaruna i jezera. Stan je južne orijentacije, klimatiziran i ima veliki balkon sa pogledom na krovove trešnjevačkih kućica, u mirnom okruženju, zaštićen od buke tramvaja i prometnica, ali nadomak istih. Kompletno je namješten \- kuhinja, perilica rublja, ormar 240 x 200 , kvalitetan lezaj na razvlacenje 150 x 200, primjereno za par ili jednu osobu Parking je nenaplativ, a u dvorištu koje se zaključava, je stalak za bicikle. Preferiram nepušaće, no ako ste pušač, pušenje je dozvoljeno samo u vrtu. Cijena najma iznosi 600 eura plus fiksne režije 100 eura kroz cijelu godinu \- zimi grijanje, a preko ljeta klima. U cijeni režija su uključeni svi troškovi. Mogučnost priključenja na internet (bez naknade). Polog (depozit) je obavezan u visini jedne stanarine i režija. Stan iznajmljujem na minimalno godinu dana. Moguće je stan iznajmiti i na kraće vrijeme pod posebnim uvjetima. Dostupna sam na Viber i Whatsapp. Ljubazno molim agencije, da me ne kontaktiraju. HVALA\! | lx.data.Extraction(extraction\_class="vrsta\_nekretnine", extraction\_text="stan", attributes={}) lx.data.Extraction(extraction\_class="lokacija", extraction\_text="Trešnjevka \- Ljubljanica", attributes={}) lx.data.Extraction(extraction\_class="cijena\_eur", extraction\_text="600 eura", attributes={"value": 600.0}) lx.data.Extraction(extraction\_class="rezije\_fiksne\_eur", extraction\_text="fiksne režije 100 eura", attributes={"value": 100.0}) lx.data.Extraction(extraction\_class="polog\_eur", extraction\_text="Polog (depozit) je obavezan u visini jedne stanarine i režija", attributes={"value": 700.0}) (600+100) lx.data.Extraction(extraction\_class="trajanje\_najma\_mjeseci", extraction\_text="minimalno godinu dana", attributes={"value": 12}) lx.data.Extraction(extraction\_class="je\_namjesten", extraction\_text="Kompletno je namješten", attributes={"value": True}) lx.data.Extraction(extraction\_class="ima\_balkon", extraction\_text="veliki balkon", attributes={"value": True}) lx.data.Extraction(extraction\_class="ima\_klimu", extraction\_text="klimatiziran", attributes={"value": True}) lx.data.Extraction(extraction\_class="ima\_perilicu\_rublja", extraction\_text="perilica rublja", attributes={"value": True}) lx.data.Extraction(extraction\_class="ima\_parking", extraction\_text="Parking je nenaplativ", attributes={"value": True}) lx.data.Extraction(extraction\_class="dozvoljeno\_pusenje\_unutra", extraction\_text="Preferiram nepušaće, no ako ste pušač, pušenje je dozvoljeno samo u vrtu.", attributes={"value": False}) lx.data.Extraction(extraction\_class="kontakt\_viber", extraction\_text="Dostupna sam na Viber", attributes={"value": True}) lx.data.Extraction(extraction\_class="kontakt\_whatsapp", extraction\_text="Whatsapp", attributes={"value": True}) lx.data.Extraction(extraction\_class="agencije\_iskljucene", extraction\_text="Ljubazno molim agencije, da me ne kontaktiraju.", attributes={"value": True}) lx.data.Extraction(extraction\_class="opis\_sirov", extraction\_text="""...""", attributes={}) | Ovaj primjer demonstrira ekstrakciju različitih tipova podataka, uključujući numeričke vrijednosti (cijena, režije, polog), booleanske značajke (namještenost, parking, klima, perilica, ljubimci, pušenje, kontakt, agencije) i tekstualne (lokacija, vrsta nekretnine). Posebno je vrijedan jer pokazuje kako LLM može zaključiti booleanske vrijednosti iz konteksta (npr. pušenje samo u vrtu implicira False za pušenje unutra) i izračunati polog zbrajanjem stanarine i režija. Također, prikazuje kako se opis\_sirov uvijek bilježi kao cjelina. |

Strategije za korištenje LLM "svjetskog znanja":  
Sposobnost LLM-a da zaključi i normalizira podatke (npr. "dvosobni stan" u broj\_spavacih\_soba: 2\) bez eksplicitnih skupova pravila značajna je prednost u odnosu na tradicionalni NLP. Ovo "svjetsko znanje" 5 čini LangExtract moćnim za raznolike, prirodne jezične unose, smanjujući potrebu za opsežnom ručnom izradom pravila ili anotacijom skupova podataka.

* **Zaključivanje numeričkih i booleanskih vrijednosti:** LLM se može uputiti da zaključi numeričke vrijednosti (npr. broj\_spavacih\_soba iz "dvosobni stan") ili booleanska stanja (npr. je\_namjesten iz "kompletno namješten").  
* **Rukovanje implicitnim negacijama:** Primjeri poput "nepušaće" impliciraju dozvoljeno\_pusenje\_unutra: False, a "kućni ljubimci nisu dozvoljeni" impliciraju dozvoljeni\_ljubimci: False. LLM, uz odgovarajuće primjere, može prepoznati i obraditi ove implicitne negacije.

### **4.4 Implementacija LangExtract skripte**

Instalacija:  
Prvi korak je instalacija biblioteke langextract putem pip-a:

Bash

pip install langextract

10

Konfiguracija API ključa:  
Za korištenje Google Gemini modela, potrebno je konfigurirati Google Cloud API ključ. Obično se to radi postavljanjem varijable okruženja (GOOGLE\_API\_KEY) ili prosljeđivanjem ključa izravno u konfiguraciju modela.  
Struktura Python skripte:  
Sljedeća Python skripta demonstrira kako integrirati LangExtract za ekstrakciju podataka o stanovima.

Python

import langextract as lx  
import textwrap  
import json  
import os

\# Postavite svoj Google API ključ. Preporučuje se korištenje varijable okruženja.  
\# os.environ \= "VAŠ\_API\_KLJUČ\_OVDJE"

\# 1\. Definirajte upit za ekstrakciju  
\# (Detaljan upit iz odjeljka 4.3 ide ovdje)  
prompt\_description \= textwrap.dedent("""\\  
Ekstrahirajte strukturirane podatke o oglasu za stan iz hrvatskog teksta.  
Izlaz mora biti JSON objekt u skladu sa sljedećom shemom:  
{  
    "vrsta\_nekretnine": "string",  
    "lokacija": "string",  
    "povrsina\_kvm": "float",  
    "broj\_spavacih\_soba": "integer",  
    "broj\_kupaonica": "integer",  
    "cijena\_eur": "float",  
    "rezije\_fiksne\_eur": "float",  
    "polog\_eur": "float",  
    "trajanje\_najma\_mjeseci": "integer",  
    "je\_namjesten": "boolean",  
    "ima\_parking": "boolean",  
    "ima\_garazni\_parking": "boolean",  
    "ima\_balkon": "boolean",  
    "ima\_vrt": "boolean",  
    "ima\_klimu": "boolean",  
    "ima\_perilicu\_rublja": "boolean",  
    "dozvoljeni\_ljubimci": "boolean",  
    "dozvoljeno\_pusenje\_unutra": "boolean",  
    "blizina\_znacajnih\_mjesta": "list\<string\>",  
    "kontakt\_viber": "boolean",  
    "kontakt\_whatsapp": "boolean",  
    "agencije\_iskljucene": "boolean",  
    "opis\_sirov": "string"  
}  
Osigurajte da se sve numeričke vrijednosti ekstrahiraju kao brojevi.  
Za booleanska polja, zaključite True ili False na temelju prisutnosti ili odsutnosti značajke.  
Ako vrijednost nije eksplicitno spomenuta ili se ne može zaključiti, izostavite polje.  
Koristite točan tekst za ekstrakcije stringova gdje je to moguće, osim ako je potrebno zaključivanje (npr. broj\_spavacih\_soba).  
Ne parafrazirajte niti preklapajte entitete.  
""")

\# 2\. Definirajte visokokvalitetne primjere s nekoliko snimaka  
examples \=  
    ),  
    lx.data.ExampleData(  
        text="""Iznajmljuje se dvosobni stan na šestom katu zgrade u ulici Branka Perice. Stan ima pripadajuće GARAŽNO PARKIRNO MJESTO na etaži \-1 koje je uključeno u cijenu najma. Stan ima površinu od 55 m2, sastoji se od ulaznog hodnika, kupaonice, spavaće sobe, velikog balkona te kuhinje koja je spojena s dnevnim boravkom. Stan ima pripadajuće spremište na istom katu. Grijanje je etažno, na gradsku toplanu (sustav grijanja i pripreme tople vode preko centralne toplinske stanice (CTS) povezane na HEP‑Toplinarstvo, uz individualne podstanice (ITPS) za mjerenje potrošnje po stanu). Tražena lokacija u gradu, u blizini Heinzelove i Vukovarske ulice. Blizina javnog gradskog prijevoza i svih potrebnih sadržaja. UVJETI NAJMA: Stan se iznajmljuje dugoročno, uz ovjeravanje Ugovora o najmu, a idealan je za par ili za jednu osobu. Polog u visini jednog mjesečnog najma.""",  
        extractions=}),  
            lx.data.Extraction(extraction\_class="opis\_sirov", extraction\_text="""Iznajmljuje se dvosobni stan na šestom katu zgrade u ulici Branka Perice. Stan ima pripadajuće GARAŽNO PARKIRNO MJESTO na etaži \-1 koje je uključeno u cijenu najma. Stan ima površinu od 55 m2, sastoji se od ulaznog hodnika, kupaonice, spavaće sobe, velikog balkona te kuhinje koja je spojena s dnevnim boravkom. Stan ima pripadajuće spremište na istom katu. Grijanje je etažno, na gradsku toplanu (sustav grijanja i pripreme tople vode preko centralne toplinske stanice (CTS) povezane na HEP‑Toplinarstvo, uz individualne podstanice (ITPS) za mjerenje potrošnje po stanu). Tražena lokacija u gradu, u blizini Heinzelove i Vukovarske ulice. Blizina javnog gradskog prijevoza i svih potrebnih sadržaja. UVJETI NAJMA: Stan se iznajmljuje dugoročno, uz ovjeravanje Ugovora o najmu, a idealan je za par ili za jednu osobu. Polog u visini jednog mjesečnog najma.""", attributes={})  
        \]  
    ),  
    lx.data.ExampleData(  
        text="""Iznajmljujemo u potpunosti nov stan u novijoj zgradi\! Stan je u potpunosti novo namješten, te je odmah useljiv, pozicioniran je u prizemlju zgrade. Stan se sastoji od velike dnevne sobe, spavaće sobe, kuhinje, kupaonice i hodnika. Stanu pripada i velika terasa s pripadajućim vrtom. Prednost ovog stana je prije svega izvrsna mikrolokacija. Pristupačnost strogog centra je u svega nekoliko minuta hoda. Do Britanskog trga je svega 800 m. Za 5-6 min hodom ste na Britancu, a za 15 min na Trgu bana Jelačića. Lokacija je izuzetno mirna, te se preko puta zgrade nalazi šuma koja ima svoje šetnice. Zgrada se nalazi u slijepoj i mirnoj ulici, te se u istoj ne plaća parking. Polog je u visini od dvije mjesečne stanarine. Kućni ljubimci nisu dozvoljeni\! Ugovor se potpisuje na minimalan rok od godine dana.""",  
        extractions=}),  
            lx.data.Extraction(extraction\_class="opis\_sirov", extraction\_text="""Iznajmljujemo u potpunosti nov stan u novijoj zgradi\! Stan je u potpunosti novo namješten, te je odmah useljiv, pozicioniran je u prizemlju zgrade. Stan se sastoji od velike dnevne sobe, spavaće sobe, kuhinje, kupaonice i hodnika. Stanu pripada i velika terasa s pripadajućim vrtom. Prednost ovog stana je prije svega izvrsna mikrolokacija. Pristupačnost strogog centra je u svega nekoliko minuta hoda. Do Britanskog trga je svega 800 m. Za 5-6 min hodom ste na Britancu, a za 15 min na Trgu bana Jelačića. Lokacija je izuzetno mirna, te se preko puta zgrade nalazi šuma koja ima svoje šetnice. Zgrada se nalazi u slijepoj i mirnoj ulici, te se u istoj ne plaća parking. Polog je u visini od dvije mjesečne stanarine. Kućni ljubimci nisu dozvoljeni\! Ugovor se potpisuje na minimalan rok od godine dana.""", attributes={})  
        \]  
    ),  
    lx.data.ExampleData(  
        text="""Iznajmljuje se trosoban stan u Sigetu, stan se nalazi na odličnoj lokaciji u stambenoj zgradi (1 kat). Sastoji se od hodnika, dnevnog boravka, veće spavaće sobe u kojoj se krevet može koristiti kao bračni, ali i kao dva odvojena ležaja (trenutno je bračni krevet) i manje spavaće sobe, kuhinje, blagavaone, manjeg wc-a, kupaonice s wc-om i balkona. Stan je namješten, trosjed i dvosjed mogu se razvući u ležaje(160x180 i 120x180).Nova perilica rublja.Moguć priključak na internet i sl. Parking je vlastito garažno mjesto. Blizina tramvaja, busa, vrtića, škole, doma zdravlja, Avenue Malla. Stan se iznajmljuje na ugovor na 12 mjeseci. Najamnina \+ režije \+ polog. Agencije isključene""",  
        extractions=}),  
            lx.data.Extraction(extraction\_class="opis\_sirov", extraction\_text="""Iznajmljuje se trosoban stan u Sigetu, stan se nalazi na odličnoj lokaciji u stambenoj zgradi (1 kat). Sastoji se od hodnika, dnevnog boravka, veće spavaće sobe u kojoj se krevet može koristiti kao bračni, ali i kao dva odvojena ležaja (trenutno je bračni krevet) i manje spavaće sobe, kuhinje, blagavaone, manjeg wc-a, kupaonice s wc-om i balkona. Stan je namješten, trosjed i dvosjed mogu se razvući u ležaje(160x180 i 120x180).Nova perilica rublja.Moguć priključak na internet i sl. Parking je vlastito garažno mjesto. Blizina tramvaja, busa, vrtića, škole, doma zdravlja, Avenue Malla. Stan se iznajmljuje na ugovor na 12 mjeseci. Najamnina \+ režije \+ polog. Agencije isključene""", attributes={})  
        \]  
    ),  
    lx.data.ExampleData(  
        text="""Moderan, djelomično namješten stan s 4 spavaće sobe, 3 kupaonice s WC-om, 1 WC-om za goste, dnevnim boravkom, kuhinjom (opremljenom) i blagovaonicom, izlaskom u vrt s balkonom te atrijem, 125 m2 ukupne površine, pozicioniran SJ, za ljubitelje prirode i planiranja te pogodno za ljude s posebnim potrebama. Blizina britanske, njemačke i francuske škole. 2 autobusa i tramvaj""",  
        extractions=}),  
            lx.data.Extraction(extraction\_class="opis\_sirov", extraction\_text="""Moderan, djelomično namješten stan s 4 spavaće sobe, 3 kupaonice s WC-om, 1 WC-om za goste, dnevnim boravkom, kuhinjom (opremljenom) i blagovaonicom, izlaskom u vrt s balkonom te atrijem, 125 m2 ukupne površine, pozicioniran SJ, za ljubitelje prirode i planiranja te pogodno za ljude s posebnim potrebama. Blizina britanske, njemačke i francuske škole. 2 autobusa i tramvaj""", attributes={})  
        \]  
    )  
\]

def extract\_apartment\_data(description\_text: str) \-\> dict:  
    """  
    Ekstrahira strukturirane podatke o stanu iz teksta opisa koristeći LangExtract.  
    """  
    try:  
        result \= lx.extract(  
            text\_or\_documents=description\_text,  
            prompt\_description=prompt\_description,  
            examples=examples,  
            model\_id="gemini-2.5-flash", \# Preporučeni zadani model za ravnotežu brzine, cijene i kvalitete \[5\]  
            \# Za vrlo složene zadatke koji zahtijevaju dublje zaključivanje, gemini-2.5-pro može pružiti superiorne rezultate \[5\]  
        )

        extracted\_data \= {}  
        \# Osigurajte da je sirovi opis uvijek prisutan  
        extracted\_data\["opis\_sirov"\] \= description\_text

        for extraction in result.extractions:  
            \# Mapiranje LangExtractovog extraction\_class i atributa na shemu  
            \# Ova dio zahtijeva pažljivo mapiranje na temelju sheme definirane u 4.2  
            \# Za jednostavna polja, koristite izravno extraction\_class.  
            \# Za složene atribute, koristite rječnik 'attributes'.  
            field\_name\_map \= {  
                "vrsta\_nekretnine": "vrsta\_nekretnine",  
                "lokacija": "lokacija",  
                "povrsina\_kvm": "povrsina\_kvm",  
                "broj\_spavacih\_soba": "broj\_spavacih\_soba",  
                "broj\_kupaonica": "broj\_kupaonica",  
                "cijena\_eur": "cijena\_eur",  
                "rezije\_fiksne\_eur": "rezije\_fiksne\_eur",  
                "polog\_eur": "polog\_eur",  
                "trajanje\_najma\_mjeseci": "trajanje\_najma\_mjeseci",  
                "je\_namjesten": "je\_namjesten",  
                "ima\_parking": "ima\_parking",  
                "ima\_garazni\_parking": "ima\_garazni\_parking",  
                "ima\_balkon": "ima\_balkon",  
                "ima\_vrt": "ima\_vrt",  
                "ima\_klimu": "ima\_klimu",  
                "ima\_perilicu\_rublja": "ima\_perilicu\_rublja",  
                "dozvoljeni\_ljubimci": "dozvoljeni\_ljubimci",  
                "dozvoljeno\_pusenje\_unutra": "dozvoljeno\_pusenje\_unutra",  
                "blizina\_znacajnih\_mjesta": "blizina\_znacajnih\_mjesta",  
                "kontakt\_viber": "kontakt\_viber",  
                "kontakt\_whatsapp": "kontakt\_whatsapp",  
                "agencije\_iskljucene": "agencije\_iskljucene",  
                \# "opis\_sirov" se obrađuje zasebno  
            }

            if extraction.extraction\_class in field\_name\_map:  
                target\_field \= field\_name\_map\[extraction.extraction\_class\]  
                if "value" in extraction.attributes:  
                    extracted\_data\[target\_field\] \= extraction.attributes\["value"\]  
                elif extraction.extraction\_class \== "blizina\_znacajnih\_mjesta" and "value" in extraction.attributes:  
                    extracted\_data\[target\_field\] \= extraction.attributes\["value"\]  
                else:  
                    extracted\_data\[target\_field\] \= extraction.extraction\_text \# Za stringove bez specifičnih atributa  
            \# Posebna obrada za slučajeve gdje se vrijednost mora izračunati ili zaključiti bez eksplicitnog atributa 'value'  
            if extraction.extraction\_class \== "polog\_eur" and extracted\_data.get("cijena\_eur") is not None and extracted\_data.get("rezije\_fiksne\_eur") is not None:  
                if "jedne stanarine i režija" in extraction.extraction\_text:  
                    extracted\_data\["polog\_eur"\] \= extracted\_data\["cijena\_eur"\] \+ extracted\_data\["rezije\_fiksne\_eur"\]  
                elif "dvije mjesečne stanarine" in extraction.extraction\_text and extracted\_data.get("cijena\_eur") is not None:  
                    extracted\_data\["polog\_eur"\] \= extracted\_data\["cijena\_eur"\] \* 2

        return extracted\_data  
    except Exception as e:  
        print(f"Greška pri ekstrakciji podataka: {e}")  
        return {"opis\_sirov": description\_text, "error": str(e)}

\# Primjer korištenja s korisnički dostavljenim opisima  
listing\_descriptions \=

all\_extracted\_data \=  
for i, desc in enumerate(listing\_descriptions):  
    print(f"Obrada opisa {i+1}...")  
    extracted \= extract\_apartment\_data(desc)  
    all\_extracted\_data.append(extracted)  
    print(json.dumps(extracted, indent=2, ensure\_ascii=False))  
    print("-" \* 50)

\# Opcionalno: Generiranje interaktivne HTML vizualizacije za pregled  
\# Za generiranje vizualizacije, 'result' objekt iz lx.extract mora biti spremljen.  
\# lx.io.save\_html(result, "apartment\_extraction\_visualization.html")

Odabir modela:  
Preporučuje se korištenje gemini-2.5-flash kao zadanog modela, jer nudi izvrsnu ravnotežu brzine, cijene i kvalitete.5 Za vrlo složene zadatke koji zahtijevaju dublje zaključivanje,  
gemini-2.5-pro može pružiti superiorne rezultate.5 Odabir modela trebao bi ovisiti o specifičnim zahtjevima za preciznost i budžetu.

Obrada LangExtract izlaza:  
Objekt result iz lx.extract sadrži ekstrahirane entitete, kojima se pristupa putem result.extractions. Svaki entitet ima extraction\_class, extraction\_text i attributes. Ovi podaci se zatim mogu obraditi i spremiti u željeni strukturirani format, poput JSONL datoteke.6 LangExtract također nudi mogućnost generiranja interaktivne HTML vizualizacije.6 Ova značajka nije samo demonstracijski alat; ona je ključna komponenta za iterativno usavršavanje upita i osiguranje kvalitete. Vizualnim pregledom gdje i kako su entiteti ekstrahirani, developeri mogu brzo identificirati pogreške u svom upitu ili primjerima i poboljšati točnost ekstrakcije, posebno za složene višejezične podatke. To zatvara petlju povratnih informacija za inženjering upita.

## **5\. Napredna razmatranja i operativne najbolje prakse**

Izgradnja robusnog i skalabilnog cjevovoda za ekstrakciju informacija proteže se izvan osnovnog scrapinga i ekstrakcije temeljene na LLM-u. Ovaj odjeljak bavi se ključnim aspektima za spremnost za proizvodnju i dugoročnu održivost.

### **5.1 Validacija i naknadna obrada podataka**

Iako LangExtract teži izlazima usklađenim sa shemom 10, LLM-ovi i dalje mogu proizvesti neočekivane ili netočne rezultate, posebno s varijabilnošću prirodnog jezika. Naknadna obrada i validacija bitni su slojevi za osiguravanje kvalitete podataka, transformirajući sirovi LLM izlaz u istinski "čiste" strukturirane podatke prikladne za analitičke baze podataka.

Programska validacija:  
Implementacija provjera za tipove podataka (npr. povrsina\_kvm je float, broj\_spavacih\_soba je integer), ograničenja raspona (npr. cijena \> 0, površina \> 0\) i dosljednost (npr. ako je ima\_garazni\_parking True, onda bi ima\_parking također trebao biti True ili se tretirati kao specifična vrsta parkinga).  
**Normalizacija i standardizacija podataka:**

* **Konverzija jedinica:** Osiguravanje da su sva mjerenja površine u kvadratnim metrima, čak i ako tekst implicira druge jedinice (iako nije eksplicitno viđeno u dostavljenim hrvatskim primjerima, to je opća najbolja praksa).  
* **Razrješavanje lokacije:** Korištenje vanjskih geokodirnih usluga za pretvaranje tekstualnih lokacija (npr. "Trešnjevka \- Ljubljanica") u standardizirane koordinate ili administrativne granice za bolju analizu.  
* **Kategorizacija sadržaja:** Standardiziranje naziva sadržaja (npr. "klimatiziran" \-\> "air\_conditioning").

Rukovanje nedostajućim, dvosmislenim ili pogrešnim ekstrakcijama:  
Strategije za rješavanje polja koja se nisu mogla ekstrahirati (npr. None vrijednosti, zadane vrijednosti) i označavanje potencijalno dvosmislenih ekstrakcija za ručni pregled. To može uključivati implementaciju pragova pouzdanosti ili pravila za automatsko odbacivanje ekstrakcija koje ne zadovoljavaju određene kriterije.

### **5.2 Robusnost, nadzor i održavanje**

"Jednostavna skripta" može brzo postati skupa i krhka ako se njome ne upravlja. Proaktivno praćenje promjena strukture web stranice i korištenja LLM API-ja ključno je za dugoročnu operativnu učinkovitost i kontrolu troškova.

Rukovanje pogreškama i bilježenje:  
Implementacija try-except blokova za mrežne zahtjeve, parsiranje i pozive LLM-a. Sveobuhvatno bilježenje (logging) za uspješne ekstrakcije, pogreške i upozorenja. Biblioteka spacy-llm (konceptualno slična LangExtractu) ima ugrađeni logger 41 koji može bilježiti poslane upite i sirove odgovore LLM-a, što je neprocjenjivo za otklanjanje pogrešaka i optimizaciju.  
Prilagodba promjenama web stranice:  
Strategije za otkrivanje promjena u HTML strukturi Njuškalo.hr (ako se scraping vrši iz HTML-a) ili API krajnjim točkama (ako se radi obrnuti inženjering API-ja) i automatsko upozoravanje na potrebne ažuriranja skripte. To može uključivati periodične provjere ključnih HTML elemenata ili API odgovora.  
Upravljanje korištenjem LLM API-ja i troškovima:  
Praćenje API poziva Googleovim Gemini modelima kako bi se ostalo unutar kvota i upravljalo troškovima.5 Implementacija keširanja za LLM odgovore kako bi se izbjegli redundantni pozivi za iste ulazne tekstove.41 To značajno smanjuje operativne troškove i ubrzava obradu ponovljenih zahtjeva.

### **5.3 Skalabilnost i implementacija**

Paralelna obrada i asinkrone operacije:  
Korištenje Pythonovog asyncio s Playwrightom za asinkrono dohvaćanje podataka s više oglasa ili stranica. LangExtract sam podržava paralelnu obradu 7, što omogućuje učinkovitu obradu velikih količina teksta.  
Opcije implementacije:  
Za automatizirano, zakazano izvršavanje cjevovoda za scraping i ekstrakciju, preporučuju se rješenja temeljena na oblaku. To uključuje Google Cloud Functions, AWS Lambda, ili Docker kontejnere na Kubernetesu. Ove platforme pružaju infrastrukturu za skalabilno i pouzdano izvršavanje, s mogućnostima za automatsko skaliranje i upravljanje resursima.

### **5.4 Alternativni i komplementarni NLP pristupi**

Usporedba s tradicionalnim hrvatskim NLP knjižnicama:  
Dok LangExtract pojednostavljuje integraciju LLM-a, tradicionalne NLP biblioteke poput spaCyja ili Stanze mogle bi biti učinkovitije ili točnije za vrlo specifične, dobro definirane vrste entiteta ako su dostupni dovoljni anotirani hrvatski podaci za obuku. Međutim, za vrlo raznolike i nijansirane opise nekretnina, LangExtractova fleksibilnost temeljena na LLM-u i učenju iz nekoliko primjera vjerojatno je superiorna za početnu implementaciju i prilagodljivost.

* **spaCy:** Brza i učinkovita NLP biblioteka.36 Podržava prepoznavanje imenovanih entiteta (NER), označavanje vrsta riječi (POS tagging), lematizaciju itd..36 Iako ima jezičnu podršku za hrvatski 37, obično zahtijeva obuku prilagođenih modela za entitete specifične za domenu ili korištenje  
  spacy-llm za integraciju LLM-a.36  
* **Stanza (StanfordNLP):** Nudi unaprijed obučene modele za hrvatski, uključujući klasifikaciju tokena (NER).38 Pruža najsuvremenije NLP modele.38 Performanse NER modela za hrvatski u Stanza-i su dokumentirane.4  
* **StanfordNER:** Stariji NER modeli za hrvatski dostupni su s prijavljenim F1 rezultatima (npr. 0.899 za 3-klasni model).3

Hibridni pristupi:  
Razmatranja za kombiniranje LangExtracta sa sustavima temeljenim na pravilima (npr. za jednostavne, vrlo dosljedne ekstrakcije) ili tradicionalnim NER modelima (za vrlo uobičajene entitete) mogu optimizirati performanse i troškove. Na primjer, jednostavne, fiksne vrijednosti poput valute ili određenih ključnih riječi mogu se ekstrahirati pravilima, dok se složeniji, kontekstualni podaci prepuštaju LLM-u.

## **6\. Zaključak i budući smjerovi**

Ovo izvješće pružilo je sveobuhvatan okvir za ekstrakciju strukturiranih podataka o oglasima za stanove s njuskalo.hr koristeći langextract, baveći se višestrukim izazovima web scrapinga dinamičkog sadržaja, rukovanja višejezičnim prirodnim jezikom i iskorištavanja naprednih mogućnosti LLM-a.

### **6.1 Sažetak uspješne implementacije**

LangExtract značajno pojednostavljuje složene zadatke ekstrakcije informacija, posebno u domenski specifičnim i višejezičnim kontekstima. To postiže apstrahiranjem složenosti LLM-a kroz inženjering upita i učenje iz nekoliko primjera. Time se omogućuje developerima i analitičarima da se usredotoče na definiranje željenih podataka, umjesto na složenu obuku modela ili ručno kodiranje pravila. Istaknuta je i važnost robusne strategije web scrapinga, uključujući potencijal za obrnuti inženjering API-ja, za pouzdanu akviziciju podataka s dinamičkih platformi poput Njuškalo.hr.

### **6.2 Ključni zaključci**

* **Moć LLM-ova:** LLM-ovi, uz pomoć LangExtracta, pokazuju iznimnu sposobnost rukovanja semantičkom varijabilnošću i zaključivanja implicitnih informacija u nestrukturiranom tekstu. To je ključno za domene poput nekretnina, gdje su opisi često neformalni i bogati kontekstualnim značenjem.  
* **Uloga inženjeringa upita:** Kvalitetan inženjering upita i pružanje relevantnih primjera s nekoliko snimaka ključni su za usmjeravanje performansi LLM-a i osiguravanje točne i dosljedne ekstrakcije.  
* **Višeslojni pristup web scrapingu:** Za dinamične web stranice poput Njuškalo.hr, nužan je višeslojni pristup scrapingu. To uključuje kombiniranje bezglavih preglednika (poput Playwrighta) s mjerama protiv botova (npr. rotacija User-Agenta, proxyji) i, gdje je to moguće, razmatranje izravne interakcije s API-jem za veću stabilnost i učinkovitost.  
* **Važnost validacije i naknadne obrade:** Unatoč napretku LLM-ova, validacija i naknadna obrada ekstrahiranih podataka ostaju ključni za osiguravanje njihove kvalitete, dosljednosti i prikladnosti za daljnju analizu i integraciju u baze podataka.

### **6.3 Potencijalna buduća poboljšanja**

* **Integracija analize slika:** Proširenje sustava za ekstrakciju informacija iz slika oglasa (npr. tlocrta za brojanje soba, fotografija za procjenu stanja, virtualnih tura za raspored) radi dopune tekstualnih podataka.  
* **Analiza sentimenta:** Analiza tona opisa oglasa kako bi se procijenila motivacija prodavatelja ili privlačnost nekretnine.  
* **Praćenje u stvarnom vremenu:** Izgradnja sustava za kontinuirano praćenje novih oglasa i promjena cijena na Njuškalo.hr, pružajući pravovremene uvide.  
* **Izravna integracija baze podataka:** Automatizacija pohrane ekstrahiranih strukturiranih podataka izravno u bazu podataka za trenutnu upotrebu u analitici ili aplikacijama.

### **6.4 Šire implikacije za znanost o podacima u nekretninama**

Sposobnost stvaranja bogatih, strukturiranih skupova podataka iz prethodno nedostupnog nestrukturiranog teksta otvara nove putove za prediktivno modeliranje (npr. predviđanje cijena, prognoziranje potražnje), analizu tržišnih trendova i automatizirano podudaranje nekretnina. Ova metodologija može se generalizirati na druge platforme za oglase i domene, demonstrirajući široku primjenjivost LangExtracta i ekstrakcije informacija vođene LLM-om. To omogućuje poduzećima i istraživačima da otključaju dublje uvide iz ogromnih količina tekstualnih podataka, potičući inovacije i informirane odluke u različitim industrijama.

#### **Citirani radovi**

1. Njuškalo technology stack \- Njuskalo, pristupljeno kolovoza 10, 2025, [https://about.njuskalo.hr/cases/njuskalo-technology-stack/](https://about.njuskalo.hr/cases/njuskalo-technology-stack/)  
2. WIPO Domain Name Decision: DME2021-0003, pristupljeno kolovoza 10, 2025, [https://www.wipo.int/amc/en/domains/decisions/text/2021/dme2021-0003.html](https://www.wipo.int/amc/en/domains/decisions/text/2021/dme2021-0003.html)  
3. NER | Natural Language Processing group, pristupljeno kolovoza 10, 2025, [http://nlp.ffzg.hr/resources/models/ner/](http://nlp.ffzg.hr/resources/models/ner/)  
4. NER Models \- Stanza \- Stanford NLP Group, pristupljeno kolovoza 10, 2025, [https://stanfordnlp.github.io/stanza/ner\_models.html](https://stanfordnlp.github.io/stanza/ner_models.html)  
5. google/langextract: A Python library for extracting structured information from unstructured text using LLMs with precise source grounding and interactive visualization. \- GitHub, pristupljeno kolovoza 10, 2025, [https://github.com/google/langextract](https://github.com/google/langextract)  
6. Introducing LangExtract: A Gemini powered information extraction library, pristupljeno kolovoza 10, 2025, [https://developers.googleblog.com/en/introducing-langextract-a-gemini-powered-information-extraction-library/](https://developers.googleblog.com/en/introducing-langextract-a-gemini-powered-information-extraction-library/)  
7. Google Launched LangExtract, a Python Library for Structured Data Extraction from Unstructured Text \- InfoQ, pristupljeno kolovoza 10, 2025, [https://www.infoq.com/news/2025/08/google-langextract-python/](https://www.infoq.com/news/2025/08/google-langextract-python/)  
8. LangExtract : Google's New Library for Simplifying Language Processing Tasks (NLP), pristupljeno kolovoza 10, 2025, [https://www.geeky-gadgets.com/google-langextract-nlp-tool/](https://www.geeky-gadgets.com/google-langextract-nlp-tool/)  
9. LangExtract | Health AI Developer Foundations, pristupljeno kolovoza 10, 2025, [https://developers.google.com/health-ai-developer-foundations/libraries/langextract](https://developers.google.com/health-ai-developer-foundations/libraries/langextract)  
10. Information Extraction through Google's LangExtract \- ADaSci, pristupljeno kolovoza 10, 2025, [https://adasci.org/information-extraction-through-googles-langextract/](https://adasci.org/information-extraction-through-googles-langextract/)  
11. Andreas Wagner: "\[LangExtract\](https://develope…" \- hcommons.social, pristupljeno kolovoza 10, 2025, [https://hcommons.social/@anwagnerdreas/114975835594166475](https://hcommons.social/@anwagnerdreas/114975835594166475)  
12. Njuškalo \- Apps on Google Play, pristupljeno kolovoza 10, 2025, [https://play.google.com/store/apps/details?id=com.undabot.android.njuskalo](https://play.google.com/store/apps/details?id=com.undabot.android.njuskalo)  
13. 5 Places to Advertise Houses by the Sea in Croatia \- Premium nekretnine, pristupljeno kolovoza 10, 2025, [https://premium-nekretnine.com/blog-en/places-to-advertise-houses-by-the-sea-in-croatia](https://premium-nekretnine.com/blog-en/places-to-advertise-houses-by-the-sea-in-croatia)  
14. How to reverse engineer website APIs \- Apify Blog, pristupljeno kolovoza 10, 2025, [https://blog.apify.com/reverse-engineer-apis/](https://blog.apify.com/reverse-engineer-apis/)  
15. robots.txt, pristupljeno kolovoza 10, 2025, [https://katalozi.njuskalo.hr/robots.txt](https://katalozi.njuskalo.hr/robots.txt)  
16. Fix Page indexing Blocked by robots txt Google search Console \- YouTube, pristupljeno kolovoza 10, 2025, [https://www.youtube.com/watch?v=aX14-DxJR-w\&pp=0gcJCfwAo7VqN5tD](https://www.youtube.com/watch?v=aX14-DxJR-w&pp=0gcJCfwAo7VqN5tD)  
17. Njuskalo.hr \- Privacy policy, pristupljeno kolovoza 10, 2025, [https://www.njuskalo.hr/index.php?ctl=show\_static\_page\&alias=pp\_turizam\_eng](https://www.njuskalo.hr/index.php?ctl=show_static_page&alias=pp_turizam_eng)  
18. Bypass Bot Detection (2025): 5 Best Methods \- ZenRows, pristupljeno kolovoza 10, 2025, [https://www.zenrows.com/blog/bypass-bot-detection](https://www.zenrows.com/blog/bypass-bot-detection)  
19. Bypassing Sophisticated Anti-Bot Systems \- YouTube, pristupljeno kolovoza 10, 2025, [https://www.youtube.com/watch?v=97gDm-z7DUU](https://www.youtube.com/watch?v=97gDm-z7DUU)  
20. Understanding real estate terminology in Croatia \- Flatio, pristupljeno kolovoza 10, 2025, [https://www.flatio.com/blog/understanding-real-estate-terminology-in-croatia](https://www.flatio.com/blog/understanding-real-estate-terminology-in-croatia)  
21. Python Web Scraping Tutorial \- GeeksforGeeks, pristupljeno kolovoza 10, 2025, [https://www.geeksforgeeks.org/python/python-web-scraping-tutorial/](https://www.geeksforgeeks.org/python/python-web-scraping-tutorial/)  
22. xxzoltanxx/NjuskaloScraper: ⛏️ A fully working (ATM) listings-to-json-file scraper for the website njuskalo.hr \- GitHub, pristupljeno kolovoza 10, 2025, [https://github.com/xxzoltanxx/NjuskaloScraper](https://github.com/xxzoltanxx/NjuskaloScraper)  
23. Scraping dynamic content using python-Scrapy \- Stack Overflow, pristupljeno kolovoza 10, 2025, [https://stackoverflow.com/questions/30345623/scraping-dynamic-content-using-python-scrapy](https://stackoverflow.com/questions/30345623/scraping-dynamic-content-using-python-scrapy)  
24. dennisgl/mcp-playwright-scraper \- GitHub, pristupljeno kolovoza 10, 2025, [https://github.com/dennisgl/mcp-playwright-scraper](https://github.com/dennisgl/mcp-playwright-scraper)  
25. Web Scraping Python Tutorial – How to Scrape Data From A Website \- freeCodeCamp, pristupljeno kolovoza 10, 2025, [https://www.freecodecamp.org/news/web-scraping-python-tutorial-how-to-scrape-data-from-a-website/](https://www.freecodecamp.org/news/web-scraping-python-tutorial-how-to-scrape-data-from-a-website/)  
26. Python Web Scraping: Full Tutorial With Examples (2025) \- ScrapingBee, pristupljeno kolovoza 10, 2025, [https://www.scrapingbee.com/blog/web-scraping-101-with-python/](https://www.scrapingbee.com/blog/web-scraping-101-with-python/)  
27. Reverse engineer an API using a web proxy \- DEV Community, pristupljeno kolovoza 10, 2025, [https://dev.to/joycejetson/reverse-engineer-an-api-using-a-web-proxy-50k5](https://dev.to/joycejetson/reverse-engineer-an-api-using-a-web-proxy-50k5)  
28. xxzoltanxx \- GitHub, pristupljeno kolovoza 10, 2025, [https://github.com/xxzoltanxx](https://github.com/xxzoltanxx)  
29. mratkovic/njuskalo-notifier: njuskalo.hr scrapper that alerts when new ads matching given filters appear \- GitHub, pristupljeno kolovoza 10, 2025, [https://github.com/mratkovic/njuskalo-notifier](https://github.com/mratkovic/njuskalo-notifier)  
30. mario-mestrovic/njuskalo-scraper-function \- GitHub, pristupljeno kolovoza 10, 2025, [https://github.com/mario-mestrovic/njuskalo-scraper-function](https://github.com/mario-mestrovic/njuskalo-scraper-function)  
31. pristupljeno siječnja 1, 1970, [https://www.njuskalo.hr/nekretnine/prekrasan-stan-za-najam-cijele-godine-oglas-49666838](https://www.njuskalo.hr/nekretnine/prekrasan-stan-za-najam-cijele-godine-oglas-49666838)  
32. pristupljeno siječnja 1, 1970, [https://www.njuskalo.hr/iznajmljivanje-stanova/iznajmljujem-stan-precko-oglas-49852277](https://www.njuskalo.hr/iznajmljivanje-stanova/iznajmljujem-stan-precko-oglas-49852277)  
33. pristupljeno siječnja 1, 1970, [https://www.njuskalo.hr/nekretnine/stan-zagreb-lovinciceva-37-55-m2-novogradnja-oglas-50346369](https://www.njuskalo.hr/nekretnine/stan-zagreb-lovinciceva-37-55-m2-novogradnja-oglas-50346369)  
34. Training Pipelines & Models · spaCy Usage Documentation, pristupljeno kolovoza 10, 2025, [https://spacy.io/usage/training](https://spacy.io/usage/training)  
35. Tech News – 8/4 \- Innovative Teams, pristupljeno kolovoza 10, 2025, [https://innovativeteams.net/tech-news-8-4/](https://innovativeteams.net/tech-news-8-4/)  
36. spaCy · Industrial-strength Natural Language Processing in Python, pristupljeno kolovoza 10, 2025, [https://spacy.io/](https://spacy.io/)  
37. Models & Languages · spaCy Usage Documentation, pristupljeno kolovoza 10, 2025, [https://spacy.io/usage/models](https://spacy.io/usage/models)  
38. stanfordnlp/stanza-hr \- Hugging Face, pristupljeno kolovoza 10, 2025, [https://huggingface.co/stanfordnlp/stanza-hr](https://huggingface.co/stanfordnlp/stanza-hr)  
39. stanfordnlp/stanza-hr at main \- Hugging Face, pristupljeno kolovoza 10, 2025, [https://huggingface.co/stanfordnlp/stanza-hr/tree/main](https://huggingface.co/stanfordnlp/stanza-hr/tree/main)  
40. Google LangExtract: Watch AI Make Sense of 25,000 Words Instantly\! \- YouTube, pristupljeno kolovoza 10, 2025, [https://www.youtube.com/watch?v=rLWIA5T9Ogg](https://www.youtube.com/watch?v=rLWIA5T9Ogg)  
41. Large Language Models · spaCy Usage Documentation, pristupljeno kolovoza 10, 2025, [https://spacy.io/usage/large-language-models](https://spacy.io/usage/large-language-models)  
42. Large Language Models · spaCy API Documentation, pristupljeno kolovoza 10, 2025, [https://spacy.io/api/large-language-models](https://spacy.io/api/large-language-models)