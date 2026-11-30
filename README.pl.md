# OAZĂ — podarowane usługi internetowe

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · **Polski** · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

**Wersja:** 2.1.3 · **Ostatnia aktualizacja:** 2026-11-22

**Status:** stabilna (2.0.1). Listę sprawdził autor 16 czerwca 2026 r. i może być nieaktualna; ten przegląd nie sprawdzał usług ponownie.

**Offline:** częściowo. Strona i Skupienie działają offline; wymienione usługi są zewnętrzne i wymagają połączenia z siecią (kontaktuje się z nimi tylko po kliknięciu).

Języki interfejsu: **Română, English, Français, Italiano, Español, Português (PT), Deutsch, Magyar**

Katalog 340 bezpłatnych usług internetowych w 54 kategoriach, wybranych dlatego, że można z nich korzystać bez konta (w podstawowej formie), w jednym pliku HTML.

**Na żywo:** https://chiuta.github.io/OAZA/

![Zrzut ekranu](screenshot.en.png)

## Czym to jest

OAZĂ to „strona startowa” w duchu ruchu trade-free: lista zewnętrznych narzędzi i usług (wyszukiwanie, AI, mapy, kod, czytanie, muzyka, nauka, wolne oprogramowanie, zasoby rumuńskie i inne), pogrupowanych według kategorii, z paskiem wyszukiwania, który otwiera wybraną przez ciebie wyszukiwarkę. Autor sprawdził listę **16 czerwca 2026 r.**; **może być nieaktualna** (zob. „Ograniczenia i ostrzeżenia”).

Plik jest edytowalnym „quine”: można go zmieniać na stronie, a przycisk „pobierz” generuje nowy, również samodzielny plik z twoimi zmianami.

## Funkcje

- **Skupienie (2.0)**: przycisk „🌿 skupienie” otwiera krótki, w pełni offline przebieg: prowadzone oddychanie (wdech/zatrzymanie/wydech z animowanym kołem, które respektuje `prefers-reduced-motion`), pauzy z komunikatem i **dźwięk otoczenia generowany w przeglądarce** (deszcz, szum brązowy, fale; WebAudio, bez plików audio). 3 gotowe programy, **własne programy** (kroki oddychania/pauzy z możliwością zmiany kolejności; maks. 60 min) i **lokalny dziennik** (czas trwania, nastrój 1–5, notatka; przechowywany tylko na urządzeniu, do wyczyszczenia jednym kliknięciem). To nie jest narzędzie medyczne.
- 340 usług w 54 kategoriach; karty z krótkim opisem, domeną i znacznikami (`TROM`, `local`, `instabil`, `temp`, ★ polecane); niektóre kategorie mają uwagę ostrzegawczą.
- Natychmiastowe filtrowanie listy (bez względu na znaki diakrytyczne: „cautare” znajdzie „Căutare”), z komunikatem, gdy nie ma wyników; klawisz `/` przenosi kursor do pola filtra.
- Automatyczny jasny motyw (`prefers-color-scheme: light`) i styl do druku (karty w 3 kolumnach, z pełnym adresem; paski i przyciski ukryte).
- Pasek wyszukiwania z 7 wyszukiwarkami (DuckDuckGo, SearXNG, Brave, Startpage, Mojeek, Marginalia, Wikipedia); wyszukiwanie otwiera się w nowej karcie.
- Tryb edycji: dodajesz, zmieniasz, przenosisz lub usuwasz usługi; dodajesz, zmieniasz nazwę lub usuwasz kategorie; edytujesz tytuł i podtytuł; przeglądasz i edytujesz surowe dane JSON; importujesz/eksportujesz JSON; przywracasz listę domyślną.
- Udostępnianie przez link z fragmentem `#d=` (twoja lista jest zakodowana w adresie); przy otwarciu pojawia się ostrzeżenie, że lista nie pochodzi od autora, a adresy są oczyszczane (tylko `http`/`https`).
- „Pobierz ten plik” i „źródło (quine)”: plik odbudowuje się sam, wraz z twoimi zmianami.
- Ostrzeżenie przy opuszczaniu strony, jeśli masz niezapisane zmiany.
- Skrypt do okresowej weryfikacji usług: `tools/verifica-servicii.mjs` (uruchamiany lokalnie; na telefonie, w Termuksie: `curl -sL https://raw.githubusercontent.com/chiuta/OAZA/main/tools/verifica-termux.sh | bash`; zob. `servicii-de-verificat.md`).

## Instrukcja użytkownika

1. Otwórz stronę i przeglądaj kategorie lub wpisz tekst w polu „filtruj listę”, aby zawęzić karty.
2. Aby wyszukać w sieci, wybierz wyszukiwarkę po lewej stronie paska, wpisz hasło i naciśnij „szukaj” lub Enter; wybrana wyszukiwarka otworzy się w nowej karcie.
3. Kliknij kartę, aby otworzyć usługę w nowej karcie. Najpierw przeczytaj opis i uwagę do kategorii (reklamy, ograniczenia, licencje).
4. Aby dostosować listę, naciśnij „✎ edytuj tę stronę”; następnie używaj przycisków na kartach i górnego paska.
5. Aby zachować zmiany, naciśnij „↧ pobierz ten plik” i zapisz plik; aby wysłać je komuś innemu, naciśnij „⇗ link” (bardzo duże listy dają bardzo długie linki).
6. „↺ resetuj” przywraca listę domyślną; „wróć do oryginalnego katalogu” (z ostrzeżenia u góry) usuwa listę wczytaną z linku.

## Prywatność i sieć

- Pamięć lokalna: nie używa `localStorage`, `sessionStorage`, IndexedDB ani ciasteczek; zmiany istnieją tylko w otwartej stronie, dopóki ich nie pobierzesz.
- Sieć: strona nie ładuje skryptów, czcionek, obrazów ani innych zasobów zewnętrznych. Jedyne wywołanie sieciowe strony to żądanie do jej własnego pliku (to samo źródło), wykonywane tylko przy ładowaniu, gdy strona jest serwowana przez `http(s)`, dla wskaźnika „quine zweryfikowany” na odznace w nagłówku; ma limit czasu 6 sekund. `Content-Security-Policy` na stronie ogranicza połączenia do tego samego źródła.
- Hosty zewnętrzne: hosty 340 wymienionych usług (318 różnych domen) oraz 7 wyszukiwarek. Kontaktuje się z nimi **tylko po kliknięciu** karty lub „szukaj”; strona nie wysyła referrera (`no-referrer`). Wyszukiwane hasło trafia do wybranej wyszukiwarki, a to, co robisz w wymienionych usługach, podlega im, a nie OAZĂ.
- Uprawnienia przeglądarki: nie żąda żadnych uprawnień (lokalizacja, kamera, mikrofon).
- Twierdzenie „brak telemetrii” dotyczy pliku OAZĂ, a nie usług zewnętrznych.

## Co dokładnie zawiera

OAZĂ to lista linków, a nie usługa: „podarowane” oznacza oferowane za darmo, w duchu trade-free. Niczego nie hostuje; grupuje i opisuje usługi prowadzone przez innych. Policzone z kodu: **340 usług w 54 kategoriach**, 318 różnych domen, 44 oznaczone ★, znaczniki `trom` (6), `local` (8), `instabil` (7), `temp` (1).

Kategorie (usług w kategorii): Căutare (8), Inteligență artificială (7), Hărți, vreme & navigare (8), Traducere & limbă (7), Fișiere & transfer (5), Documente, notițe & pastebin (6), Cod & dezvoltare (8), Date & diagrame (6), Imagine, PDF & design (8), Imagini libere & media CC (6), Comunicare (4), Video liber (3), Audio & unelte (5), Muzică & radio liber (7), Jocuri libere (6), Știință, matematică & cer (6), Cărți & lectură liberă (6), Știință & academic deschis (6), Învățare & referință (5), Confidențialitate & securitate (6), Frontend-uri private (4), Scriere & cuvinte (7), Cultură, artă & domeniu public (6), Date deschise & statistici (6), Playground-uri de cod (6), Focus & timp (6), Educație deschisă (OER) (6), România: instituții & date publice (6), România: biblioteci digitale (6), România: presă liberă (6), Cer, sateliți & UAP (8), Software liber & Linux (7), Scriitori RO: limbă & dicționare (5), Hărți meteo & seismologie RO (6), Radio & TV publice RO (6), Muzee & patrimoniu RO (6), Hărți istorice (6), Benzi desenate & SF (6), Radiouri tematice (7), Muzică clasică liberă (6), Film în domeniu public (6), Hărți meteo marine (6), Jocuri de logică (6), Fonturi libere (6), Programe libere esențiale (10), Distribuții Linux (8), Libertate digitală & licențe (8), Cloud personal & self-hosting (8), Căutare liberă & metacăutare (7), Android liber & degooglizat (6), Unelte pentru muzicieni (6), Hărți stelare & atlas ceresc (6), Sănătate & prim-ajutor (6), Utilitare & viteză (6).

Dla kogo: dla każdego, kto chce narzędzi internetowych bez konta i, w miarę możliwości, bez reklam i śledzenia; nacisk położono na użytkowników języka rumuńskiego (instytucje rumuńskie, biblioteki cyfrowe, prasa, radio i telewizja publiczna, muzea, pogoda). Umieszczenie na liście nie jest rekomendacją (zob. niżej). Ten sam opis znajduje się w aplikacji, w sekcji „Czym jest OAZĂ i co zawiera?”.

## Ograniczenia i ostrzeżenia

- **Usługi stron trzecich.** Wymienione usługi nie należą do autora i nie mają z nim żadnego związku (poza oznaczonymi TROM). Umieszczenie na liście nie jest rekomendacją. Mogą wymagać konta, wyświetlać reklamy, wprowadzać płatne plany, zmieniać regulaminy lub zniknąć w dowolnej chwili.
- **Twierdzenia niesprawdzane automatycznie.** Etykiety takie jak „bez konta”, „bezpłatne”, „open-source”, „bez śledzenia” odtwarzają wiedzę autora lub własne oświadczenia usług, według daty weryfikacji (16 czerwca 2026 r.); nie są gwarancjami. `servicii-de-verificat.md` zawiera listę usług, które trzeba ponownie sprawdzić ręcznie, oraz procedurę okresową.
- **Prywatność.** Nie wysyłaj danych wrażliwych do usług publicznych (przesyłanie plików, notatki, rozmowy, skanowanie). Frontendy przez Farside przekierowują do publicznych instancji prowadzonych przez osoby trzecie i często są niedostępne.
- **Prawa autorskie.** Status „domena publiczna” różni się w zależności od kraju; licencje obrazów, muzyki i czcionek różnią się w zależności od usługi. Sprawdź licencję przed ponownym użyciem.
- **Zdrowie i bezpieczeństwo.** Zasoby medyczne to informacje ogólne i nie zastępują konsultacji lekarskiej; w nagłym wypadku zadzwoń pod 112. Mapy pogodowe/morskie nie są jedynym źródłem do nawigacji ani dla bezpieczeństwa.
- **Listy udostępnione.** Link `#d=` może wyświetlić listę stworzoną przez kogoś innego; adresy są filtrowane do `http`/`https`, ale sprawdź miejsce docelowe, zanim otworzysz nieznaną usługę.

## Uruchamianie lokalnie / offline

Pobierz `index.html` i otwórz go w przeglądarce. Katalog, filtrowanie i edycja działają bez internetu; wymienione usługi i wyszukiwarki wymagają połączenia. Wskaźnik „quine zweryfikowany” pojawia się tylko wtedy, gdy plik jest serwowany przez `http(s)`.

## Licencja

MIT — zob. plik LICENSE.

## Autor

Alexio — Alexandru-Ionuț Chiuță, kontakt: alexio@trom.tf

## Streszczenie angielskie

OAZĂ to jednoplikowy katalog w języku rumuńskim zawierający 340 bezpłatnych usług internetowych w 54 kategoriach, wybranych dlatego, że ich podstawowe użycie nie wymaga konta, oraz pasek wyszukiwania otwierający wybraną przez ciebie wyszukiwarkę. Jest edytowalny i samoreprodukujący się („quine”): pobranie tworzy nowy samodzielny plik z twoimi zmianami. Sama strona nie ma telemetrii, nie używa pamięci przeglądarki i nie ładuje zasobów zewnętrznych; strony zewnętrzne są kontaktowane tylko po kliknięciu. Opisy usług stron trzecich autor sprawdził 16 czerwca 2026 r. i mogą być nieaktualne; zob. `servicii-de-verificat.md` i `tools/verifica-servicii.mjs`.

## Historia / Dziennik zmian


### 2.0.1 — 2026-10-27

Tylko tekst: jasny opis tego, co zawiera OAZĂ i dla kogo (w aplikacji i w tym README), wiersze Status / Offline. Zob. CHANGELOG.md.
### 1.2.6 — 2026-10-22

fff-kit 1.1.4: cele dotykowe i minimalny rozmiar tekstu.

- 1.2.5 — 2026-10-22: Offline: prawdziwy service worker, manifest webowy i ikony (możliwa instalacja, ponowne uruchomienie offline); deskryptor przejrzystości deklaruje teraz service worker.
- 1.2.4 — 2026-10-22: fff-kit 1.1.2: PBKDF2 600 000 iteracji, ochrona przed clickjackingiem
- 1.2.3 — 2026-10-22: Wszystkie 13 natywnych wywołań alert()/confirm()/prompt() (usuwanie, zmiana nazwy i dodawanie kategorii, zapasowy sposób kopiowania linku, nieprawidłowy import) zastąpiono oknami dialogowymi i komunikatami na stronie (już przetłumaczonymi); tekst ≥ 12 px na telefonie; większy cel w stopce.

- 1.1.0 — 2026-10-14: Kopia zapasowa i oznaczanie danych (fff-kit).

- 1.0.0 — 2026-10-12: wersja i data ostatniej aktualizacji są wyświetlane w aplikacji
- **11 października 2026** (runda 7) — CSP z `script-src` według skrótu SHA-256, bez `'unsafe-inline'`. Koło „skrót skryptu jest w samym skrypcie” zostało przerwane: powłoka zakodowana w quine zawiera znacznik zamiast meta CSP, a `buildSource` uzupełnia go w czasie działania meta otwartej strony (więc skrót żyje tylko w pliku na dysku, a nie w `Q`). Zweryfikowano: otwarty plik jest bajt w bajt identyczny z `SELF_SOURCE`, a plik wygenerowany po modyfikacji (druga generacja) ładuje się bez naruszeń CSP i sam jest wiernym quine; axe 0 naruszeń przy 1280×800 i 360×740. Jeśli edytujesz skrypt ręcznie, przelicz skrót w meta CSP.
- **11 października 2026** — naprawiono quine: powłoka zakodowana na stronie nie zawierała punktu orientacyjnego `main`, więc „pobierz” i „źródło” tworzyły plik inny niż otwarty; teraz pobrany plik jest bajt w bajt identyczny z otwartym (zweryfikowano). Dodano jasny motyw, styl do druku i skrót `/`. Uwaga: polityka CSP ze skrótem skryptu nie jest możliwa, ponieważ skrypt zawiera własne zakodowane źródło (samoodniesienie); `'unsafe-inline'` pozostaje.
- **11 października 2026** — zawartość strony (wyszukiwanie, uwagi, filtr, kategorie) jest ujęta w jeden punkt orientacyjny `main`, dzięki czemu axe-core zgłasza 0 naruszeń przy 1280×800 i 360×740; sprawdzono, że filtr i „źródło (quine)” działają bez błędów JS.
- Lista 340 usług **nie została ponownie zweryfikowana** w tej rundzie: twierdzenia „bez konta / bezpłatne / bez śledzenia” należą do autora i do daty widocznej na stronie („zweryfikowane przez autora · 16 czerwca 2026 · może być nieaktualne”), która pozostała bez zmian; ponowna weryfikacja odbywa się lokalnie za pomocą `tools/verifica-servicii.mjs` (zob. `servicii-de-verificat.md`). Aplikacja nie ma numeru wersji.

### 1.2.2 — 2026-10-22
- Nazwy około 15 pozycji katalogu w języku rumuńskim (TROM Maps, Wiktionary, portal sądów i inne) są teraz przetłumaczone na wszystkie języki.

