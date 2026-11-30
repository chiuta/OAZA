# OAZĂ — bezplatné online služby

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · **Slovenčina** · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

**Verzia:** 2.1.3 · **Posledná aktualizácia:** 22. novembra 2026

**Stav:** stabilná (2.0.1). Zoznam autor skontroloval 16. júna 2026 a môže byť zastaraný; pri tejto revízii sa služby znovu nekontrolovali.

**Offline:** čiastočne. Stránka a Sústredenie fungujú offline; uvedené služby sú externé a vyžadujú sieťové pripojenie (kontaktujú sa až po kliknutí).

Jazyky rozhrania: **Română, English, Français, Italiano, Español, Português (PT), Deutsch, Magyar**

Katalóg 340 bezplatných webových služieb v 54 kategóriách, vybraných preto, že sa dajú používať bez účtu (v základnej podobe), v jedinom súbore HTML.

**Naživo:** https://chiuta.github.io/OAZA/

![Snímka obrazovky](screenshot.en.png)

## Čo to je

OAZĂ je „štartovacia stránka“ v duchu hnutia trade-free: zoznam externých nástrojov a služieb (vyhľadávanie, umelá inteligencia, mapy, kód, čítanie, hudba, veda, slobodný softvér, rumunské zdroje a ďalšie) zoradených podľa kategórií, s vyhľadávacím poľom, ktoré otvorí vami zvolený vyhľadávač. Autor zoznam skontroloval **16. júna 2026**; **môže byť zastaraný** (pozri „Obmedzenia a upozornenia“).

Súbor je upraviteľný „quine“: dá sa meniť priamo na stránke a tlačidlo „stiahnuť“ vytvorí nový, tiež samostatný súbor s vašimi zmenami.

## Funkcie

- **Sústredenie (2.0)**: tlačidlo „🌿 sústredenie“ otvorí krátky, úplne offline priebeh: vedené dýchanie (nádych/zadržanie/výdych s animovaným kruhom, ktorý rešpektuje `prefers-reduced-motion`), pauzy so správou a **zvuk prostredia generovaný v prehliadači** (dážď, hnedý šum, vlny; WebAudio, bez zvukových súborov). 3 hotové programy, **vlastné programy** (kroky dýchania/pauzy s meniteľným poradím; max. 60 min) a **lokálny denník** (trvanie, nálada 1–5, poznámka; uložený len v zariadení, vymazateľný jedným kliknutím). Nie je to lekársky nástroj.
- 340 služieb v 54 kategóriách; karty s krátkym popisom, doménou a štítkami (`TROM`, `local`, `instabil`, `temp`, ★ odporúčané); niektoré kategórie majú upozornenie.
- Okamžité filtrovanie zoznamu (bez ohľadu na diakritiku: „cautare“ nájde „Căutare“), so správou, keď nie sú výsledky; klávesom `/` presuniete kurzor do poľa filtra.
- Automatická svetlá téma (`prefers-color-scheme: light`) a štýl pre tlač (karty v 3 stĺpcoch, s úplnou adresou; panely a tlačidlá skryté).
- Vyhľadávacie pole so 7 vyhľadávačmi (DuckDuckGo, SearXNG, Brave, Startpage, Mojeek, Marginalia, Wikipedia); vyhľadávanie sa otvorí na novej karte.
- Režim úprav: pridávate, upravujete, presúvate alebo mažete služby; pridávate, premenúvate alebo mažete kategórie; upravujete nadpis a podnadpis; zobrazujete a upravujete surové dáta JSON; importujete/exportujete JSON; vraciate sa na predvolený zoznam.
- Zdieľanie odkazom s fragmentom `#d=` (váš zoznam je zakódovaný v adrese); pri otvorení sa zobrazí upozornenie, že zoznam nie je autorov, a adresy sa očistia (iba `http`/`https`).
- „Stiahnuť tento súbor“ a „zdroj (quine)“: súbor sa znovu zostaví sám vrátane vašich zmien.
- Upozornenie pri opúšťaní stránky, ak máte neuložené zmeny.
- Skript na pravidelné overovanie služieb: `tools/verifica-servicii.mjs` (spúšťa sa lokálne; na telefóne, v Termuxe: `curl -sL https://raw.githubusercontent.com/chiuta/OAZA/main/tools/verifica-termux.sh | bash`; pozri `servicii-de-verificat.md`).

## Používateľská príručka

1. Otvorte stránku a prechádzajte kategórie alebo zadajte text do poľa „filtrovať zoznam“, aby ste zúžili karty.
2. Pri vyhľadávaní na webe vyberte vyhľadávač naľavo od poľa, zadajte výraz a stlačte „hľadať“ alebo Enter; zvolený vyhľadávač sa otvorí na novej karte.
3. Kliknutím na kartu otvoríte službu na novej karte. Najprv si prečítajte popis a poznámku ku kategórii (reklamy, obmedzenia, licencie).
4. Ak si chcete zoznam prispôsobiť, stlačte „✎ upraviť túto stránku“; potom používajte tlačidlá na kartách a v hornom paneli.
5. Ak chcete zmeny zachovať, stlačte „↧ stiahnuť tento súbor“ a súbor uložte; ak ich chcete poslať niekomu inému, stlačte „⇗ odkaz“ (veľmi veľké zoznamy vytvoria veľmi dlhé odkazy).
6. „↺ obnoviť“ sa vráti na predvolený zoznam; „vrátiť sa k pôvodnému katalógu“ (z upozornenia hore) odstráni zoznam načítaný z odkazu.

## Súkromie a sieť

- Lokálne úložisko: nepoužíva `localStorage`, `sessionStorage`, IndexedDB ani cookies; zmeny existujú iba v otvorenej stránke, kým ich nestiahnete.
- Sieť: stránka nenačítava externé skripty, písma, obrázky ani iné zdroje. Jediné sieťové volanie stránky je požiadavka na jej vlastný súbor (rovnaký pôvod), vykonaná pri načítaní len vtedy, keď sa stránka poskytuje cez `http(s)`, pre indikátor „quine overený“ na odznaku v hlavičke; má časový limit 6 sekúnd. `Content-Security-Policy` na stránke obmedzuje pripojenia na rovnaký pôvod.
- Externé servery: servery 340 uvedených služieb (318 rôznych domén) a 7 vyhľadávačov. Kontaktujú sa **iba po kliknutí** na kartu alebo na „hľadať“; stránka neposiela referrer (`no-referrer`). Hľadaný výraz sa dostane k zvolenému vyhľadávaču a to, čo robíte v uvedených službách, sa riadi nimi, nie OAZĂ.
- Povolenia prehliadača: nevyžaduje žiadne povolenie (poloha, kamera, mikrofón).
- Tvrdenie „bez telemetrie“ sa vzťahuje na súbor OAZĂ, nie na externé služby.

## Čo presne obsahuje

OAZĂ je zoznam odkazov, nie služba: „gifted“ znamená ponúkané zadarmo, v duchu trade-free. Nič nehostuje; zoskupuje a opisuje služby, ktoré prevádzkujú iní. Spočítané z kódu: **340 služieb v 54 kategóriách**, 318 rôznych domén, 44 označených ★, štítky `trom` (6), `local` (8), `instabil` (7), `temp` (1).

Kategórie (služieb v kategórii): Căutare (8), Inteligență artificială (7), Hărți, vreme & navigare (8), Traducere & limbă (7), Fișiere & transfer (5), Documente, notițe & pastebin (6), Cod & dezvoltare (8), Date & diagrame (6), Imagine, PDF & design (8), Imagini libere & media CC (6), Comunicare (4), Video liber (3), Audio & unelte (5), Muzică & radio liber (7), Jocuri libere (6), Știință, matematică & cer (6), Cărți & lectură liberă (6), Știință & academic deschis (6), Învățare & referință (5), Confidențialitate & securitate (6), Frontend-uri private (4), Scriere & cuvinte (7), Cultură, artă & domeniu public (6), Date deschise & statistici (6), Playground-uri de cod (6), Focus & timp (6), Educație deschisă (OER) (6), România: instituții & date publice (6), România: biblioteci digitale (6), România: presă liberă (6), Cer, sateliți & UAP (8), Software liber & Linux (7), Scriitori RO: limbă & dicționare (5), Hărți meteo & seismologie RO (6), Radio & TV publice RO (6), Muzee & patrimoniu RO (6), Hărți istorice (6), Benzi desenate & SF (6), Radiouri tematice (7), Muzică clasică liberă (6), Film în domeniu public (6), Hărți meteo marine (6), Jocuri de logică (6), Fonturi libere (6), Programe libere esențiale (10), Distribuții Linux (8), Libertate digitală & licențe (8), Cloud personal & self-hosting (8), Căutare liberă & metacăutare (7), Android liber & degooglizat (6), Unelte pentru muzicieni (6), Hărți stelare & atlas ceresc (6), Sănătate & prim-ajutor (6), Utilitare & viteză (6).

Pre koho: pre každého, kto chce webové nástroje bez účtu a, pokiaľ možno, bez reklám a sledovania; dôraz je na rumunsky hovoriacich používateľoch (rumunské inštitúcie, digitálne knižnice, tlač, verejnoprávne rozhlasové a televízne vysielanie, múzeá, počasie). Uvedenie v zozname nie je odporúčaním (pozri nižšie). Rovnaký popis je v aplikácii, v časti „Čo je OAZĂ a čo obsahuje?“.

## Obmedzenia a upozornenia

- **Služby tretích strán.** Uvedené služby nepatria autorovi a nemajú s ním súvislosť (okrem tých označených TROM). Uvedenie v zozname nie je odporúčaním. Môžu vyžadovať účet, zobrazovať reklamy, pridať platené plány, zmeniť svoje podmienky alebo kedykoľvek zaniknúť.
- **Tvrdenia, ktoré sa automaticky nekontrolujú.** Štítky ako „bez účtu“, „zadarmo“, „open-source“, „bez sledovania“ reprodukujú znalosti autora alebo vlastné vyhlásenia služieb k dátumu overenia (16. jún 2026); nie sú zárukou. `servicii-de-verificat.md` obsahuje zoznam služieb, ktoré treba znovu skontrolovať ručne, a pravidelný postup.
- **Súkromie.** Neposielajte citlivé údaje verejným službám (prenos súborov, poznámky, hovory, skenovanie). Frontendy cez Farside presmerúvajú na verejné inštancie prevádzkované tretími stranami a často sú nedostupné.
- **Autorské právo.** Štatút „verejná doména“ sa líši od krajiny ku krajine; licencie obrázkov, hudby a písem sa líšia od služby k službe. Pred opätovným použitím skontrolujte licenciu.
- **Zdravie a bezpečnosť.** Zdravotnícke zdroje sú všeobecné informácie a nenahrádzajú lekárske vyšetrenie; v naliehavom prípade volajte 112. Mapy počasia/námorné mapy nie sú jediným zdrojom pre navigáciu ani bezpečnosť.
- **Zdieľané zoznamy.** Odkaz s `#d=` môže zobraziť zoznam vytvorený niekým iným; adresy sa filtrujú na `http`/`https`, ale pred otvorením neznámej služby skontrolujte cieľ.

## Spustenie lokálne / offline

Stiahnite `index.html` a otvorte ho v prehliadači. Katalóg, filtrovanie a úpravy fungujú bez internetu; uvedené služby a vyhľadávače potrebujú pripojenie. Indikátor „quine overený“ sa zobrazí iba vtedy, keď sa súbor poskytuje cez `http(s)`.

## Licencia

MIT — pozri súbor LICENSE.

## Autor

Alexio — Alexandru-Ionuț Chiuță, kontakt: alexio@trom.tf

## Zhrnutie v angličtine

OAZĂ je jednosúborový katalóg v rumunčine so 340 bezplatnými webovými službami v 54 kategóriách, vybranými preto, že ich základné používanie nevyžaduje účet, plus vyhľadávacie pole, ktoré otvorí vami zvolený vyhľadávač. Je upraviteľný a sám sa reprodukuje („quine“): stiahnutie vytvorí nový samostatný súbor s vašimi zmenami. Samotná stránka nemá telemetriu, nepoužíva úložisko prehliadača a nenačítava externé zdroje; externé stránky sa kontaktujú iba po kliknutí. Popisy služieb tretích strán autor skontroloval 16. júna 2026 a môžu byť zastarané; pozri `servicii-de-verificat.md` a `tools/verifica-servicii.mjs`.

## História / Zoznam zmien


### 2.0.1 — 2026-10-27

Iba text: jasný popis toho, čo OAZĂ obsahuje a pre koho je (v aplikácii aj v tomto README), riadky Stav / Offline. Pozri CHANGELOG.md.
### 1.2.6 — 2026-10-22

fff-kit 1.1.4: dotykové plochy a minimálna veľkosť textu.

- 1.2.5 — 2026-10-22: Offline: skutočný service worker, webový manifest a ikony (inštalovateľné, po reštarte funguje offline); deskriptor transparentnosti teraz deklaruje service worker.
- 1.2.4 — 2026-10-22: fff-kit 1.1.2: PBKDF2 600 000 iterácií, ochrana proti clickjackingu
- 1.2.3 — 2026-10-22: Všetkých 13 natívnych volaní alert()/confirm()/prompt() (mazanie, premenovanie a pridanie kategórie, obnovenie, záložné kopírovanie odkazu, neplatný import) je nahradených dialógmi a oznámeniami priamo na stránke (už preloženými); text ≥ 12 px na mobile; väčšia plocha v päte.

- 1.1.0 — 2026-10-14: Záloha a označovanie údajov (fff-kit).

- 1.0.0 — 2026-10-12: verzia a dátum poslednej aktualizácie sa zobrazujú v aplikácii
- **11. októbra 2026** (7. kolo) — CSP so `script-src` podľa hashu SHA-256, bez `'unsafe-inline'`. Kruh „hash skriptu je v samotnom skripte“ bol prerušený: shell zakódovaný v quine obsahuje značku namiesto meta CSP a `buildSource` ju za behu vyplní meta otvorenej stránky (hash teda žije iba v súbore na disku, nie v `Q`). Overené: otvorený súbor je bajt po bajte identický so `SELF_SOURCE` a súbor vygenerovaný po zmene (druhá generácia) sa načíta bez porušení CSP a je zasa verným quine; axe 0 porušení pri 1280×800 a 360×740. Ak skript upravujete ručne, prepočítajte hash v meta CSP.
- **11. októbra 2026** — opravený quine: shell zakódovaný na stránke neobsahoval landmark `main`, takže „stiahnuť“ a „zdroj“ vytvárali súbor odlišný od otvoreného; teraz je stiahnutý súbor bajt po bajte identický s otvoreným (overené). Pridaná svetlá téma, štýl pre tlač a skratka `/`. Poznámka: politika CSP s hashom skriptu nie je možná, pretože skript obsahuje vlastný zakódovaný zdroj (sebareferencia); `'unsafe-inline'` zostáva.
- **11. októbra 2026** — obsah stránky (vyhľadávanie, poznámky, filter, kategórie) je zabalený do jediného landmarku `main`, takže axe-core udáva 0 porušení pri 1280×800 a 360×740; overené, že filter a „zdroj (quine)“ fungujú bez chýb JS.
- Zoznam 340 služieb sa v tomto kole **znovu neoveroval**: tvrdenia „bez účtu / zadarmo / bez sledovania“ patria autorovi a dátumu zobrazenému na stránke („overil autor · 16. jún 2026 · môže byť zastarané“), ktorý zostal nezmenený; opätovné overenie sa robí lokálne pomocou `tools/verifica-servicii.mjs` (pozri `servicii-de-verificat.md`). Aplikácia nemá číslo verzie.

### 1.2.2 — 2026-10-22
- Názvy približne 15 položiek rumunského katalógu (TROM Maps, Wiktionary, Portál súdov a ďalšie) sú teraz preložené do všetkých jazykov.

