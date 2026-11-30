# OAZĂ — darované online služby

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · **Čeština** · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

**Verze:** 2.1.3 · **Naposledy aktualizováno:** 2026-11-22

**Stav:** stabilní (2.0.1). Seznam autor zkontroloval 16. června 2026 a může být zastaralý; tato revize služby znovu nekontrolovala.

**Offline:** částečně. Stránka a Fokus fungují offline; uvedené služby jsou externí a vyžadují připojení k síti (kontaktují se pouze po kliknutí).

Jazyky rozhraní: **Română, English, Français, Italiano, Español, Português (PT), Deutsch, Magyar**

Katalog 340 bezplatných webových služeb v 54 kategoriích, vybraných proto, že je lze používat bez účtu (v základní podobě), v jediném souboru HTML.

**Živě:** https://chiuta.github.io/OAZA/

![Snímek obrazovky](screenshot.en.png)

## Co to je

OAZĂ je „úvodní stránka“ v duchu hnutí trade-free: seznam externích nástrojů a služeb (vyhledávání, umělá inteligence, mapy, kód, čtení, hudba, věda, svobodný software, rumunské zdroje a další), seskupených podle kategorií, s vyhledávacím řádkem, který otevře vyhledávač dle vaší volby. Autor seznam zkontroloval **16. června 2026**; **může být zastaralý** (viz „Omezení a upozornění“).

Soubor je upravitelný „quine“: lze jej měnit přímo na stránce a tlačítko „stáhnout“ vytvoří nový, rovněž samostatný soubor s vašimi změnami.

## Funkce

- **Fokus (2.0)**: tlačítko „🌿 fokus“ otevře krátký, zcela offline průběh: vedené dýchání (nádech/zadržení/výdech s animovaným kruhem, který respektuje `prefers-reduced-motion`), pauzy se zprávou a **okolní zvuk generovaný v prohlížeči** (déšť, hnědý šum, vlny; WebAudio, bez zvukových souborů). 3 hotové programy, **vlastní programy** (přeskupitelné kroky dýchání/pauzy; max. 60 min) a **místní deník** (délka, nálada 1–5, poznámka; uloženo pouze v zařízení, smazatelné jedním kliknutím). Není to lékařský nástroj.
- 340 služeb v 54 kategoriích; karty s krátkým popisem, doménou a štítky (`TROM`, `local`, `instabil`, `temp`, ★ doporučeno); některé kategorie mají upozornění na opatrnost.
- Okamžité filtrování seznamu (bez ohledu na diakritiku: „cautare“ najde „Căutare“), se zprávou, když nejsou žádné výsledky; klávesa `/` přesune kurzor do pole filtru.
- Automatický světlý motiv (`prefers-color-scheme: light`) a styl pro tisk (karty ve 3 sloupcích, s úplnou adresou; lišty a tlačítka skryté).
- Vyhledávací řádek se 7 vyhledávači (DuckDuckGo, SearXNG, Brave, Startpage, Mojeek, Marginalia, Wikipedia); hledání se otevře na nové kartě.
- Režim úprav: služby přidáváte, měníte, přesouváte nebo mažete; kategorie přidáváte, přejmenováváte nebo mažete; upravujete název a podtitul; zobrazujete a upravujete surová data JSON; importujete/exportujete JSON; obnovíte výchozí seznam.
- Sdílení odkazem s fragmentem `#d=` (váš seznam je zakódován v adrese); při otevření se zobrazí upozornění, že seznam není autorův, a adresy se sanitizují (pouze `http`/`https`).
- „Stáhnout tento soubor“ a „zdroj (quine)“: soubor se sám znovu sestaví, včetně vašich změn.
- Upozornění při opuštění stránky, pokud máte neuložené změny.
- Skript pro pravidelné ověřování služeb: `tools/verifica-servicii.mjs` (spouští se lokálně; v telefonu v Termuxu: `curl -sL https://raw.githubusercontent.com/chiuta/OAZA/main/tools/verifica-termux.sh | bash`; viz `servicii-de-verificat.md`).

## Uživatelská příručka

1. Otevřete stránku a procházejte kategorie, nebo zadejte text do pole „filtrovat seznam“ a zúžit tak karty.
2. Pro vyhledávání na webu zvolte vyhledávač vlevo od řádku, zadejte výraz a stiskněte „hledat“ nebo Enter; zvolený vyhledávač se otevře na nové kartě.
3. Kliknutím na kartu otevřete službu na nové kartě. Nejprve si přečtěte popis a poznámku kategorie (reklamy, omezení, licence).
4. Chcete-li seznam přizpůsobit, stiskněte „✎ upravit tuto stránku“; pak použijte tlačítka na kartách a horní lištu.
5. Chcete-li změny zachovat, stiskněte „↧ stáhnout tento soubor“ a soubor uložte; chcete-li je poslat někomu jinému, stiskněte „⇗ odkaz“ (velmi velké seznamy vytvářejí velmi dlouhé odkazy).
6. „↺ obnovit“ vrátí výchozí seznam; „vrátit se k původnímu katalogu“ (z upozornění nahoře) odstraní seznam načtený z odkazu.

## Soukromí a síť

- Místní úložiště: nepoužívá `localStorage`, `sessionStorage`, IndexedDB ani cookies; změny existují pouze v otevřené stránce, dokud je nestáhnete.
- Síť: stránka nenačítá žádné skripty, písma, obrázky ani jiné externí zdroje. Jediné síťové volání stránky je požadavek na její vlastní soubor (stejný původ), který se provádí pouze při načtení, když je stránka poskytována přes `http(s)`, kvůli indikátoru „quine ověřen“ na odznaku v záhlaví; má časový limit 6 sekund. `Content-Security-Policy` na stránce omezuje spojení na stejný původ.
- Externí hostitelé: hostitelé 340 uvedených služeb (318 různých domén) a 7 vyhledávačů. Kontaktují se **pouze po kliknutí** na kartu nebo „hledat“; stránka neodesílá referrer (`no-referrer`). Hledaný výraz se dostane k zvolenému vyhledávači a to, co děláte na uvedených službách, se řídí jimi, nikoli OAZĂ.
- Oprávnění prohlížeče: nežádá žádné oprávnění (poloha, kamera, mikrofon).
- Tvrzení „bez telemetrie“ se vztahuje na soubor OAZĂ, nikoli na externí služby.

## Co přesně obsahuje

OAZĂ je seznam odkazů, nikoli služba: „darované“ znamená nabízené zdarma v duchu trade-free. Nic nehostuje; seskupuje a popisuje služby provozované jinými. Spočteno z kódu: **340 služeb v 54 kategoriích**, 318 různých domén, 44 označených ★, štítky `trom` (6), `local` (8), `instabil` (7), `temp` (1).

Kategorie (služeb v kategorii): Căutare (8), Inteligență artificială (7), Hărți, vreme & navigare (8), Traducere & limbă (7), Fișiere & transfer (5), Documente, notițe & pastebin (6), Cod & dezvoltare (8), Date & diagrame (6), Imagine, PDF & design (8), Imagini libere & media CC (6), Comunicare (4), Video liber (3), Audio & unelte (5), Muzică & radio liber (7), Jocuri libere (6), Știință, matematică & cer (6), Cărți & lectură liberă (6), Știință & academic deschis (6), Învățare & referință (5), Confidențialitate & securitate (6), Frontend-uri private (4), Scriere & cuvinte (7), Cultură, artă & domeniu public (6), Date deschise & statistici (6), Playground-uri de cod (6), Focus & timp (6), Educație deschisă (OER) (6), România: instituții & date publice (6), România: biblioteci digitale (6), România: presă liberă (6), Cer, sateliți & UAP (8), Software liber & Linux (7), Scriitori RO: limbă & dicționare (5), Hărți meteo & seismologie RO (6), Radio & TV publice RO (6), Muzee & patrimoniu RO (6), Hărți istorice (6), Benzi desenate & SF (6), Radiouri tematice (7), Muzică clasică liberă (6), Film în domeniu public (6), Hărți meteo marine (6), Jocuri de logică (6), Fonturi libere (6), Programe libere esențiale (10), Distribuții Linux (8), Libertate digitală & licențe (8), Cloud personal & self-hosting (8), Căutare liberă & metacăutare (7), Android liber & degooglizat (6), Unelte pentru muzicieni (6), Hărți stelare & atlas ceresc (6), Sănătate & prim-ajutor (6), Utilitare & viteză (6).

Pro koho: pro každého, kdo chce webové nástroje bez účtu a pokud možno bez reklam a sledování; důraz je na uživatele hovořící rumunsky (rumunské instituce, digitální knihovny, tisk, veřejnoprávní rozhlas a televize, muzea, počasí). Uvedení v seznamu není doporučením (viz níže). Stejný popis je v aplikaci pod „Co je OAZĂ a co obsahuje?“.

## Omezení a upozornění

- **Služby třetích stran.** Uvedené služby nepatří autorovi a nemají s ním žádnou souvislost (kromě těch označených TROM). Uvedení v seznamu není doporučením. Mohou vyžadovat účet, zobrazovat reklamy, zavést placené tarify, změnit své podmínky nebo kdykoli zaniknout.
- **Tvrzení, která se automaticky neověřují.** Štítky jako „bez účtu“, „zdarma“, „open-source“, „bez sledování“ vycházejí ze znalostí autora nebo z vlastních prohlášení služeb k datu ověření (16. června 2026); nejsou zárukou. `servicii-de-verificat.md` obsahuje seznam služeb, které je třeba znovu ručně zkontrolovat, a postup pravidelné kontroly.
- **Soukromí.** Neodesílejte citlivá data veřejným službám (přenos souborů, poznámky, hovory, skenování). Front-endy přes Farside přesměrovávají na veřejné instance provozované třetími stranami a často jsou nedostupné.
- **Autorské právo.** Status „volné dílo“ se v jednotlivých zemích liší; licence obrázků, hudby a písem se liší službu od služby. Před opětovným použitím licenci zkontrolujte.
- **Zdraví a bezpečnost.** Lékařské zdroje jsou obecné informace a nenahrazují lékařské vyšetření; v naléhavém případě volejte 112. Meteorologické/námořní mapy nejsou jediným zdrojem pro navigaci nebo bezpečnost.
- **Sdílené seznamy.** Odkaz `#d=` může zobrazit seznam vytvořený někým jiným; adresy jsou filtrovány na `http`/`https`, ale před otevřením neznámé služby zkontrolujte cíl.

## Spuštění lokálně / offline

Stáhněte `index.html` a otevřete jej v prohlížeči. Katalog, filtrování a úpravy fungují bez internetu; uvedené služby a vyhledávače vyžadují připojení. Indikátor „quine ověřen“ se objeví, pouze když je soubor poskytován přes `http(s)`.

## Licence

MIT — viz soubor LICENSE.

## Autor

Alexio — Alexandru-Ionuț Chiuță, kontakt: alexio@trom.tf

## Anglické shrnutí

OAZĂ je jednosouborový katalog v rumunštině se 340 bezplatnými webovými službami v 54 kategoriích, vybranými proto, že jejich základní použití nevyžaduje účet, plus vyhledávací řádek, který otevře vámi zvolený vyhledávač. Je upravitelný a samoreprodukující („quine“): stažení vytvoří nový samostatný soubor s vašimi změnami. Samotná stránka nemá telemetrii, nepoužívá úložiště prohlížeče a nenačítá externí zdroje; externí weby se kontaktují pouze po kliknutí. Popisy služeb třetích stran autor zkontroloval 16. června 2026 a mohou být zastaralé; viz `servicii-de-verificat.md` a `tools/verifica-servicii.mjs`.

## Historie / Seznam změn


### 2.0.1 — 2026-10-27

Pouze text: jasný popis toho, co OAZĂ obsahuje a pro koho (v aplikaci i v tomto README), řádky Stav / Offline. Viz CHANGELOG.md.
### 1.2.6 — 2026-10-22

fff-kit 1.1.4: dotykové cíle a minimální velikost textu.

- 1.2.5 — 2026-10-22: Offline: skutečný service worker, webový manifest a ikony (instalovatelné, restartuje se offline); deskriptor transparentnosti nyní deklaruje service worker.
- 1.2.4 — 2026-10-22: fff-kit 1.1.2: PBKDF2 600 000 iterací, ochrana proti clickjackingu
- 1.2.3 — 2026-10-22: Všech 13 nativních volání alert()/confirm()/prompt() (mazání, přejmenování a přidání kategorie, záložní způsob kopírování odkazu, neplatný import) je nahrazeno dialogy a oznámeními na stránce (již přeloženými); text ≥ 12 px na mobilu; větší cíl v patičce.

- 1.1.0 — 2026-10-14: Záloha a označování dat (fff-kit).

- 1.0.0 — 2026-10-12: verze a datum poslední aktualizace se zobrazují v aplikaci
- **11. října 2026** (kolo 7) — CSP se `script-src` pomocí hashe SHA-256, bez `'unsafe-inline'`. Kruh „hash skriptu je ve skriptu samotném“ byl přerušen: shell zakódovaný v quine obsahuje místo meta značky CSP zástupnou značku a `buildSource` ji za běhu doplní meta značkou otevřené stránky (hash tedy žije pouze v souboru na disku, nikoli v `Q`). Ověřeno: otevřený soubor je bajt po bajtu totožný s `SELF_SOURCE` a soubor vygenerovaný po úpravě (druhá generace) se načte bez porušení CSP a je sám věrným quine; axe 0 porušení při 1280×800 a 360×740. Pokud skript upravujete ručně, přepočítejte hash v meta značce CSP.
- **11. října 2026** — opraven quine: shell zakódovaný na stránce neobsahoval landmark `main`, takže „stáhnout“ a „zdroj“ vytvářely soubor odlišný od otevřeného; nyní je stažený soubor bajt po bajtu totožný s otevřeným (ověřeno). Přidán světlý motiv, styl pro tisk a zkratka `/`. Poznámka: politika CSP s hashem skriptu není možná, protože skript obsahuje vlastní zakódovaný zdroj (sebereference); `'unsafe-inline'` zůstává.
- **11. října 2026** — obsah stránky (hledání, poznámky, filtr, kategorie) je zabalen do jediného landmarku `main`, takže axe-core hlásí 0 porušení při 1280×800 a 360×740; ověřeno, že filtr a „zdroj (quine)“ fungují bez chyb JS.
- Seznam 340 služeb v tomto kole **nebyl znovu ověřen**: tvrzení „bez účtu / zdarma / bez sledování“ patří autorovi a datu uvedenému na stránce („ověřil autor · 16. června 2026 · může být zastaralé“), které zůstalo beze změny; opětovné ověření se provádí lokálně pomocí `tools/verifica-servicii.mjs` (viz `servicii-de-verificat.md`). Aplikace nemá číslo verze.

### 1.2.2 — 2026-10-22
- Názvy asi 15 rumunsky psaných položek katalogu (TROM Maps, Wiktionary, portál soudů a další) jsou nyní přeloženy do všech jazyků.

