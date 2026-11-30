# OAZĂ — darovane mrežne usluge

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · **Hrvatski** · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

**Verzija:** 2.1.3 · **Zadnje ažuriranje:** 2026-11-22

**Status:** stabilno (2.0.1). Autor je popis provjerio 16. lipnja 2026. i može biti zastario; ovaj pregled nije ponovno provjeravao usluge.

**Izvanmrežno:** djelomično. Stranica i Fokus rade izvan mreže; navedene usluge su vanjske i trebaju mrežnu vezu (kontaktiraju se samo kada kliknete).

Jezici sučelja: **Română, English, Français, Italiano, Español, Português (PT), Deutsch, Magyar**

Katalog od 340 besplatnih mrežnih usluga u 54 kategorije, odabranih jer se mogu koristiti bez računa (u osnovnom obliku), u jednoj HTML datoteci.

**Uživo:** https://chiuta.github.io/OAZA/

![Snimka zaslona](screenshot.en.png)

## Što je to

OAZĂ je „početna stranica” u duhu pokreta trade-free: popis vanjskih alata i usluga (pretraživanje, umjetna inteligencija, karte, kôd, čitanje, glazba, znanost, slobodni softver, rumunjski izvori i drugo), grupiranih po kategorijama, s trakom za pretraživanje koja otvara tražilicu po vašem izboru. Autor je popis provjerio **16. lipnja 2026.**; **može biti zastario** (vidi „Ograničenja i upozorenja”).

Datoteka je uređivi „quine”: može se mijenjati unutar stranice, a gumb „preuzmi” generira novu, također samodostatnu datoteku s vašim izmjenama.

## Mogućnosti

- **Fokus (2.0)**: gumb „🌿 fokus” otvara kratak, potpuno izvanmrežan tijek: vođeno disanje (udah/zadržavanje/izdah uz animirani krug koji poštuje `prefers-reduced-motion`), stanke s porukom i **ambijentalni zvuk generiran u pregledniku** (kiša, smeđi šum, valovi; WebAudio, bez audio datoteka). 3 gotova programa, **prilagođeni programi** (koraci disanja/stanke koji se mogu preslagati; najviše 60 min) i **lokalni dnevnik** (trajanje, raspoloženje 1–5, bilješka; pohranjeno samo na uređaju, briše se jednim klikom). Nije medicinski alat.
- 340 usluga u 54 kategorije; kartice s kratkim opisom, domenom i oznakama (`TROM`, `local`, `instabil`, `temp`, ★ preporučeno); neke kategorije imaju napomenu o oprezu.
- Trenutačno filtriranje popisa (neosjetljivo na dijakritike: „cautare” pronalazi „Căutare”), s porukom kada nema rezultata; tipka `/` premješta kursor u polje filtra.
- Automatska svijetla tema (`prefers-color-scheme: light`) i stil za ispis (kartice u 3 stupca, s punom adresom; trake i gumbi skriveni).
- Traka za pretraživanje sa 7 tražilica (DuckDuckGo, SearXNG, Brave, Startpage, Mojeek, Marginalia, Wikipedia); pretraga se otvara u novoj kartici.
- Način uređivanja: dodajete, mijenjate, premještate ili brišete usluge; dodajete, preimenujete ili brišete kategorije; uređujete naslov i podnaslov; pregledavate i uređujete sirove JSON podatke; uvozite/izvozite JSON; vraćate na zadani popis.
- Dijeljenje putem poveznice s fragmentom `#d=` (vaš je popis kodiran u adresi); pri otvaranju prikazuje se upozorenje da popis nije autorov, a adrese se sanitiziraju (samo `http`/`https`).
- „Preuzmi ovu datoteku” i „izvor (quine)”: datoteka se sama ponovno gradi, uključujući vaše izmjene.
- Upozorenje pri napuštanju stranice ako imate nespremljenih izmjena.
- Skripta za povremenu provjeru usluga: `tools/verifica-servicii.mjs` (pokreće se lokalno; na telefonu, u Termuxu: `curl -sL https://raw.githubusercontent.com/chiuta/OAZA/main/tools/verifica-termux.sh | bash`; vidi `servicii-de-verificat.md`).

## Upute za korisnika

1. Otvorite stranicu i pregledajte kategorije ili upišite u polje „filtriraj popis” kako biste suzili kartice.
2. Za pretraživanje weba odaberite tražilicu lijevo od trake, upišite pojam i pritisnite „traži” ili Enter; odabrana tražilica otvara se u novoj kartici.
3. Kliknite karticu da otvorite uslugu u novoj kartici. Prvo pročitajte opis i napomenu kategorije (oglasi, ograničenja, licencije).
4. Za prilagodbu popisa pritisnite „✎ uredi ovu stranicu”; zatim koristite gumbe na karticama i gornju traku.
5. Za čuvanje izmjena pritisnite „↧ preuzmi ovu datoteku” i spremite datoteku; za slanje drugoj osobi pritisnite „⇗ poveznica” (vrlo veliki popisi daju vrlo duge poveznice).
6. „↺ vrati” vraća na zadani popis; „vrati se na izvorni katalog” (iz upozorenja pri vrhu) uklanja popis učitan iz poveznice.

## Privatnost i mreža

- Lokalna pohrana: ne koristi `localStorage`, `sessionStorage`, IndexedDB ni kolačiće; izmjene postoje samo u otvorenoj stranici dok ih ne preuzmete.
- Mreža: stranica ne učitava skripte, fontove, slike ni druge vanjske resurse. Jedini mrežni poziv stranice je zahtjev prema vlastitoj datoteci (isto podrijetlo), koji se šalje samo pri učitavanju kada se stranica poslužuje preko `http(s)`, za pokazatelj „quine provjeren” na značci u zaglavlju; ima ograničenje od 6 sekundi. `Content-Security-Policy` u stranici ograničava veze na isto podrijetlo.
- Vanjski poslužitelji: oni 340 navedenih usluga (318 različitih domena) i 7 tražilica. Kontaktiraju se **samo kada kliknete** karticu ili „traži”; stranica ne šalje referrer (`no-referrer`). Pojam pretraživanja stiže do odabrane tražilice, a ono što radite na navedenim uslugama uređuju one, a ne OAZĂ.
- Dopuštenja preglednika: ne traži nikakvo dopuštenje (lokacija, kamera, mikrofon).
- Tvrdnja „bez telemetrije” odnosi se na datoteku OAZĂ, a ne na vanjske usluge.

## Što točno sadrži

OAZĂ je popis poveznica, a ne usluga: „darovano” znači ponuđeno besplatno, u duhu trade-free. Ništa ne hostira; grupira i opisuje usluge koje vode drugi. Izbrojeno iz koda: **340 usluga u 54 kategorije**, 318 različitih domena, 44 označene ★, oznake `trom` (6), `local` (8), `instabil` (7), `temp` (1).

Kategorije (usluga po kategoriji): Căutare (8), Inteligență artificială (7), Hărți, vreme & navigare (8), Traducere & limbă (7), Fișiere & transfer (5), Documente, notițe & pastebin (6), Cod & dezvoltare (8), Date & diagrame (6), Imagine, PDF & design (8), Imagini libere & media CC (6), Comunicare (4), Video liber (3), Audio & unelte (5), Muzică & radio liber (7), Jocuri libere (6), Știință, matematică & cer (6), Cărți & lectură liberă (6), Știință & academic deschis (6), Învățare & referință (5), Confidențialitate & securitate (6), Frontend-uri private (4), Scriere & cuvinte (7), Cultură, artă & domeniu public (6), Date deschise & statistici (6), Playground-uri de cod (6), Focus & timp (6), Educație deschisă (OER) (6), România: instituții & date publice (6), România: biblioteci digitale (6), România: presă liberă (6), Cer, sateliți & UAP (8), Software liber & Linux (7), Scriitori RO: limbă & dicționare (5), Hărți meteo & seismologie RO (6), Radio & TV publice RO (6), Muzee & patrimoniu RO (6), Hărți istorice (6), Benzi desenate & SF (6), Radiouri tematice (7), Muzică clasică liberă (6), Film în domeniu public (6), Hărți meteo marine (6), Jocuri de logică (6), Fonturi libere (6), Programe libere esențiale (10), Distribuții Linux (8), Libertate digitală & licențe (8), Cloud personal & self-hosting (8), Căutare liberă & metacăutare (7), Android liber & degooglizat (6), Unelte pentru muzicieni (6), Hărți stelare & atlas ceresc (6), Sănătate & prim-ajutor (6), Utilitare & viteză (6).

Za koga: svakoga tko želi mrežne alate bez računa i, koliko je moguće, bez oglasa i praćenja; naglasak je na korisnicima rumunjskog jezika (rumunjske institucije, digitalne knjižnice, tisak, javni radio i televizija, muzeji, vremenska prognoza). Navođenje nije preporuka (vidi niže). Isti je opis u aplikaciji, pod „Što je OAZĂ i što sadrži?”.

## Ograničenja i upozorenja

- **Usluge trećih strana.** Navedene usluge ne pripadaju autoru i nemaju nikakve veze s njim (osim onih označenih TROM). Navođenje nije preporuka. Mogu zahtijevati račun, prikazivati oglase, uvesti plaćene planove, promijeniti uvjete ili nestati u bilo kojem trenutku.
- **Tvrdnje koje se ne provjeravaju automatski.** Oznake poput „bez računa”, „besplatno”, „otvoreni kôd”, „bez praćenja” odražavaju autorovo znanje ili vlastite izjave usluga, na datum provjere (16. lipnja 2026.); nisu jamstva. `servicii-de-verificat.md` sadrži popis usluga koje treba ručno ponovno provjeriti i postupak povremene provjere.
- **Privatnost.** Ne šaljite osjetljive podatke javnim uslugama (prijenos datoteka, bilješke, pozivi, skeniranje). Front-endovi preko Farsidea preusmjeravaju na javne instance koje vode treće strane i često su nedostupni.
- **Autorska prava.** Status „javno dobro” razlikuje se od zemlje do zemlje; licencije slika, glazbe i fontova razlikuju se od usluge do usluge. Provjerite licenciju prije ponovne uporabe.
- **Zdravlje i sigurnost.** Medicinski izvori su opće informacije i ne zamjenjuju liječnički pregled; u hitnom slučaju nazovite 112. Vremenske/pomorske karte nisu jedini izvor za navigaciju ili sigurnost.
- **Dijeljeni popisi.** Poveznica `#d=` može prikazati popis koji je napravila druga osoba; adrese se filtriraju na `http`/`https`, ali provjerite odredište prije otvaranja nepoznate usluge.

## Pokretanje lokalno / izvan mreže

Preuzmite `index.html` i otvorite ga u pregledniku. Katalog, filtriranje i uređivanje rade bez interneta; navedene usluge i tražilice trebaju vezu. Pokazatelj „quine provjeren” pojavljuje se samo kada se datoteka poslužuje preko `http(s)`.

## Licencija

MIT — vidi datoteku LICENSE.

## Autor

Alexio — Alexandru-Ionuț Chiuță, kontakt: alexio@trom.tf

## Sažetak na engleskom

OAZĂ je jednodatotečni katalog na rumunjskom jeziku s 340 besplatnih mrežnih usluga u 54 kategorije, odabranih jer njihova osnovna uporaba ne treba račun, uz traku za pretraživanje koja otvara tražilicu po vašem izboru. Uređiv je i samoreproducirajući („quine”): preuzimanje daje novu samostalnu datoteku s vašim izmjenama. Sama stranica nema telemetriju, ne koristi pohranu preglednika i ne učitava vanjske resurse; vanjske stranice kontaktiraju se samo kada kliknete. Opise usluga trećih strana autor je provjerio 16. lipnja 2026. i mogu biti zastarjeli; vidi `servicii-de-verificat.md` i `tools/verifica-servicii.mjs`.

## Povijest / Dnevnik promjena


### 2.0.1 — 2026-10-27

Samo tekst: jasan opis onoga što OAZĂ sadrži i za koga (u aplikaciji i u ovom README-u), retci Status / Izvanmrežno. Vidi CHANGELOG.md.
### 1.2.6 — 2026-10-22

fff-kit 1.1.4: ciljevi dodira i najmanja veličina teksta.

- 1.2.5 — 2026-10-22: Izvanmrežno: pravi service worker, web manifest i ikone (može se instalirati, ponovno se pokreće izvan mreže); deskriptor transparentnosti sada navodi service worker.
- 1.2.4 — 2026-10-22: fff-kit 1.1.2: PBKDF2 600 000 iteracija, zaštita od clickjackinga
- 1.2.3 — 2026-10-22: Svih 13 izvornih poziva alert()/confirm()/prompt() (brisanje, preimenovanje i dodavanje kategorije, rezervni način kopiranja poveznice, nevažeći uvoz) zamijenjeno je dijalozima i obavijestima unutar stranice (već prevedenima); tekst ≥ 12 px na mobitelu; veća ciljna površina podnožja.

- 1.1.0 — 2026-10-14: Sigurnosna kopija i označavanje podataka (fff-kit).

- 1.0.0 — 2026-10-12: verzija i datum zadnjeg ažuriranja prikazuju se u aplikaciji
- **11. listopada 2026.** (krug 7) — CSP sa `script-src` pomoću SHA-256 hasha, bez `'unsafe-inline'`. Krug „hash skripte nalazi se u samoj skripti” je prekinut: ljuska kodirana u quineu sadrži oznaku umjesto CSP meta oznake, a `buildSource` je pri izvođenju popunjava meta oznakom otvorene stranice (tako hash živi samo u datoteci na disku, a ne u `Q`). Provjereno: otvorena datoteka bajt po bajt je identična s `SELF_SOURCE`, a datoteka generirana nakon izmjene (druga generacija) učitava se bez povreda CSP-a i sama je vjeran quine; axe 0 povreda pri 1280×800 i 360×740. Ako ručno uređujete skriptu, ponovno izračunajte hash u CSP meta oznaci.
- **11. listopada 2026.** — ispravljen quine: ljuska kodirana u stranici nije uključivala orijentir `main`, pa su „preuzmi” i „izvor” davali datoteku različitu od otvorene; sada je preuzeta datoteka bajt po bajt identična otvorenoj (provjereno). Dodani svijetla tema, stil za ispis i prečac `/`. Napomena: pravilo CSP-a s hashom skripte nije moguće jer skripta sadrži vlastiti kodirani izvor (samoreferenca); `'unsafe-inline'` ostaje.
- **11. listopada 2026.** — sadržaj stranice (pretraživanje, napomene, filtar, kategorije) umotan je u jedan orijentir `main`, pa axe-core daje 0 povreda pri 1280×800 i 360×740; provjereno je da filtar i „izvor (quine)” rade bez JS pogrešaka.
- Popis od 340 usluga **nije ponovno provjeren** u ovom krugu: tvrdnje „bez računa / besplatno / bez praćenja” pripadaju autoru i datumu prikazanom na stranici („provjerio autor · 16. lipnja 2026. · može biti zastarjelo”), koji je ostao nepromijenjen; ponovna provjera obavlja se lokalno pomoću `tools/verifica-servicii.mjs` (vidi `servicii-de-verificat.md`). Aplikacija nema broj verzije.

### 1.2.2 — 2026-10-22
- Nazivi oko 15 stavki kataloga na rumunjskom jeziku (TROM Maps, Wiktionary, portal sudova i druge) sada su prevedeni na svim jezicima.

