# OAZĂ — gifted online services

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · **Romani čhib** · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

**Versiya:** 2.1.3 · **Ultima data kana si nevipisimo:** 22 noemvri 2026

**Statuso:** stabilo (2.0.1). O lista sas dikhli katar o autoro pe 16 iunia 2026 thaj efsi te avel purani; kadava dikhipen na dikhla pale e servicia.

**Offline:** nesavo-nesavo. I patrin thaj o Focus kerên buti bi internetosko; e servicia save si ande lista si avrutne thaj trubun rjeta (kontaktuinen avri numa kana kliknis pe lende).

Chiba e interfaceske: **Română, English, Français, Italiano, Español, Português (PT), Deutsch, Magyar**

Jekh katalogo katar 340 bilovorne web-servicia ande 54 kategorie, alosarde ke efsi te xasnaren len bi konto (ande lengi bazno forma), ande jekh HTML-fisha.

**Anda dzivo:** https://chiuta.github.io/OAZA/

![Fotografia e ekraneski](screenshot.en.png)

## So si

OAZĂ si jekh "startpage" ando duxo e trade-free mishkimaske: jekh lista katar avrutne instrumentura thaj servicia (rodipen, AI, harti, kodo, genipen, muzika, nauka, slobodno softveri, rumunikane resursura thaj avera), grupuime pe kategorie, le jekha rodipneski linia save putrel e rodipneski mashina save alosares tu. O autoro dikhlas i lista pe **16 iunia 2026**; **efsi te avel purani** (dikh "Limiti thaj kheldipena").

I fisha si jekh "quine" save efsi te kerel pes: efsi te ciradel pes ande i patrin, thaj o buton "ladin" kerel jekh nevi fisha, ek-pe-peste, le tire ciradipnenca.

## Funkcie

- **Focus (2.0)**: o buton "🌿 focus" putrel jekh cikno, sa offline bahtalipen: vodimo bashalo ladino (ande/ruko/avri le animime kruguha save dikhel pe `prefers-reduced-motion`), pauze le mesajoha thaj **ambientalo zuralipen kerdo ando browseri** (brishind, kafeno shum, valuri; WebAudio, bi audio-fishe). 3 gata programe, **programe pe tiri dai** (stepuri e vodimaske/pauzake save efsi te phirav len; maxim 60 min) thaj **lokalno jurnalo** (lungimos, dukh/baxt 1–5, nota; zachuime numa ando aparato, ciradel pes ande jekh klik). Na si medicinako instrumento.
- 340 servicia ande 54 kategorie; kartele le cikno ramomos, domeno thaj etiketi (`TROM`, `local`, `instabil`, `temp`, ★ rekomandimo); nesave kategorie si len jekh nota kaj te dikhes.
- Lokalno filtrimos e listako (bi diakritike: "cautare" arakhel "Căutare"), le mesajoha kana nai rezultate; i tasta `/` bichavel o kursori ando filtro.
- Automatikani sviitli tema (`prefers-color-scheme: light`) thaj stilo printimaske (kartele pe 3 kolone, le sasti adresa; e linie thaj e butone garude).
- Rodipneski linia le 7 mashinenca (DuckDuckGo, SearXNG, Brave, Startpage, Mojeek, Marginalia, Wikipedia); o rodipen putrel pes ande nevo tab.
- Modo editimaske: tu thodes, ciradeas, mishkes vaj kames te mekes servicia; thodes, nevo-nav des vaj mekes kategorie; editis o titlo thaj o podtitlo; dikhes thaj editis e JSON-datenca; importis/exportis JSON; boldes pale ki lista e bazno.
- Bichavipen prekal jekh link le fragmento `#d=` (ti lista si kodimi ande i adresa); kana putres, avel jekh dikhipen kaj i lista na si e autoreski, thaj e adrese si curate (numa `http`/`https`).
- "Ladin kadja fisha" thaj "sursa (quine)": i fisha pale kerel pe, le ciradimata tire.
- Dikhipen kana mekes i patrin te si ciradimata save na si zachuime.
- Jekh skripto vash periodikano dikhipen e serviciango: `tools/verifica-servicii.mjs` (kerdo lokalno; ando telefono, ando Termux: `curl -sL https://raw.githubusercontent.com/chiuta/OAZA/main/tools/verifica-termux.sh | bash`; dikh `servicii-de-verificat.md`).

## Ghid le xasnitoreske

1. Putr i patrin thaj dikh e kategorie vaj ramo ando ververo "filtriste i lista" te cikneres e kartele.
2. Vash web-rodipen, ale i mashina ando livo kotor e linijako, ramo o termino thaj thav "rodipen" vaj Enter; i alosardi mashina putrel pes ande nevo tab.
3. Kliknis pe jekh kartela te putres o servicio ande nevo tab. Genes angleder o ramomos thaj i nota e kategoriake (reklame, limiti, licence).
4. Te kames te kerel tiri lista, thav "✎ editisar kadja patrin"; pale xasnisar e butone pe e kartele thaj i linia opral.
5. Te zachuis e ciradimata, thav "↧ ladin kadja fisha" thaj zachui i fisha; te bichaves len avere manushenge, thav "⇗ link" (e bare listi kerén bare linkuri).
6. "↺ reset" boldel ki lista e bazno; "bold ki original katalogo" (katar o dikhipen opral) lelel avri i lista ladini katar jekh link.

## Privatnost thaj rjeta

- Lokalno zachuipen: na xasnil `localStorage`, `sessionStorage`, IndexedDB vaj cookie; e ciradimata si numa ande i putrdi patrin dzi kana ladines len.
- Rjeta: i patrin na ladinel skripte, fonturi, fotografie vaj avre avrutne resursura. O jekhto rjetako kontakto e patrinako si jekh rodipen ki peski fisha (o ides origin), kerdo ladimaste numa kana i patrin si dini prekal `http(s)`, vash o indikatori "quine verified" pe bedjo e headerosko; si les jekh timeout katar 6 sekunde. Jekh `Content-Security-Policy` ande i patrin limitil e kontakte ko ides origin.
- Avrutne hosturi: kala e 340 listime serviciango (318 alag domenuri) thaj e 7 rodipneske mashinengo. Kontaktuin pe **numa kana kliknis** pe jekh kartela vaj "rodipen"; i patrin na bichavel referreri (`no-referrer`). O rodipneskero termino ashel ki alosardi mashina, thaj so keres pe e listime servicia rodel pes lendar, na katar OAZĂ.
- Permisie e browserosko: na manglel khonik permisia (lokacia, kamera, mikrofono).
- O phenipen "bi telemetria" dikhel pe i fisha OAZĂ, na pe e avrutne servicia.

## So si ande late sasto

OAZĂ si jekh lista e linkurenge, na jekh servicio: "gifted" kerel te phenel bilovorno, ando duxo e trade-free. Na kerel khanchi kaj peste; grupuil thaj ramol e servicia save si le avrende manushenge. Phengli katar o kodo: **340 servicia ande 54 kategorie**, 318 alag domenuri, 44 markime ★, etiketi `trom` (6), `local` (8), `instabil` (7), `temp` (1).

Kategorie (servicia pe kategoria): Căutare (8), Inteligență artificială (7), Hărți, vreme & navigare (8), Traducere & limbă (7), Fișiere & transfer (5), Documente, notițe & pastebin (6), Cod & dezvoltare (8), Date & diagrame (6), Imagine, PDF & design (8), Imagini libere & media CC (6), Comunicare (4), Video liber (3), Audio & unelte (5), Muzică & radio liber (7), Jocuri libere (6), Știință, matematică & cer (6), Cărți & lectură liberă (6), Știință & academic deschis (6), Învățare & referință (5), Confidențialitate & securitate (6), Frontend-uri private (4), Scriere & cuvinte (7), Cultură, artă & domeniu public (6), Date deschise & statistici (6), Playground-uri de cod (6), Focus & timp (6), Educație deschisă (OER) (6), România: instituții & date publice (6), România: biblioteci digitale (6), România: presă liberă (6), Cer, sateliți & UAP (8), Software liber & Linux (7), Scriitori RO: limbă & dicționare (5), Hărți meteo & seismologie RO (6), Radio & TV publice RO (6), Muzee & patrimoniu RO (6), Hărți istorice (6), Benzi desenate & SF (6), Radiouri tematice (7), Muzică clasică liberă (6), Film în domeniu public (6), Hărți meteo marine (6), Jocuri de logică (6), Fonturi libere (6), Programe libere esențiale (10), Distribuții Linux (8), Libertate digitală & licențe (8), Cloud personal & self-hosting (8), Căutare liberă & metacăutare (7), Android liber & degooglizat (6), Unelte pentru muzicieni (6), Hărți stelare & atlas ceresc (6), Sănătate & prim-ajutor (6), Utilitare & viteză (6).

Vash ko: vash sako save kamel web-instrumentura bi konto thaj, sar but efsi, bi reklame vaj bi dikhipen pala leste; o zuralipen si pe manusha save vorbin rumunikanes (rumunikane institucie, digitale biblioteke, presa, publikane radio thaj TV, muzee, vremea). I lista na si rekomandimos (dikh tele). O ides ramomos si ande i aplikacia, tele "So si OAZĂ thaj so si ande late?".

## Limiti thaj kheldipena

- **Servicia katar trito.** E listime servicia na si le autoreske thaj na si les khanchi lendar (avri katar kala markime TROM). I lista na si rekomandimos. Efsi te manglen konto, te sikaven reklame, te thon pe plato planuri, te ciraden pe lengre kondicie vaj te xasaren kana bilo.
- **Phenipena na dikhle automatikanes.** Etiketi sar "bi konto", "bilovorno", "open-source", "bi dikhipen pala tute" lan o gindo e autoresko vaj e phenipena e serviciango, dzi ki data e dikhipnaski (16 iunia 2026); na si garancie. `servicii-de-verificat.md` si les i lista e serviciango save si te dikhen pale le vastenca thaj jekh periodikani procedura.
- **Privatnost.** Na bichav senzitivo datenca ke publikane servicia (bichavipen fishengo, note, vikipena, skanimos). E frontendura prekal Farside bichan pe publikane instance save kerel len trito thaj but data na si durcha.
- **Autorsko jikaripen.** O statuso "publikano domeno" si ververo katar jekh them ko aver; e licence e fotografienge, muzikake thaj fontenge si ververa katar jekh servicio ko aver. Dikh i licenca angleder te xasnis pale.
- **Sastipen thaj sigurnost.** E medicinake resursura si generalo informacie thaj na ladin i konsultacia le doktoreha; ande jekh urgentsa vikin 112. E vremeski/morsko harti na si i jekhto sursa vash navigacia vaj sigurnost.
- **Bichade listi.** Jekh link `#d=` efsi te sikavel jekh lista kerdi katar aver; e adrese si curate pe `http`/`https`, ake dikh i destinacia angleder te putres jekh na-pindzardo servicio.

## Te kerel pes lokalno / offline

Ladin `index.html` thaj putr les ande jekh browseri. O katalogo, o filtrimos thaj o editimos kerên buti bi internetosko; e listime servicia thaj e rodipneske mashine trubun jekh kontakto. O indikatori "quine verified" avel numa kana i fisha si dini prekal `http(s)`.

## Licenca

MIT — dikh i fisha LICENSE.

## Autoro

Alexio — Alexandru-Ionuț Chiuță, kontakto: alexio@trom.tf

## Englezikano rezumato

OAZĂ si jekh rumunikano katalogo ande jekh fisha katar 340 bilovorne web-servicia ande 54 kategorie, alosarde ke o bazno xasnaipen nai trubul konto, thaj jekh rodipneski linia save putrel i mashina save alosares. Si editimo thaj pale-kerdo pe peste ("quine"): o ladinipen kerel jekh nevi fisha ek-pe-peste le ciradimatenca. I patrin korkori na si la telemetria, na si zachuipen ando browseri thaj na ladinel avrutne resursura; e avrutne siti kontaktuin pe numa kana kliknis. E ramomata e serviciango katar trito sas dikhle katar o autoro pe 16 iunia 2026 thaj efsi te aven purane; dikh `servicii-de-verificat.md` thaj `tools/verifica-servicii.mjs`.

## Istoria / Lista e ciradimatenghi


### 2.0.1 — 2026-10-27

Numa tekstos: svetlo ramomos so si ande OAZĂ thaj vash ko (ande i aplikacia thaj ande kadava README), rindi Statuso / Offline. Dikh CHANGELOG.md.
### 1.2.6 — 2026-10-22

fff-kit 1.1.4: tintile e tuchipnaske thaj minimalo baripe e tekstoske.

- 1.2.5 — 2026-10-22: Offline: chacho service worker, web manifesto thaj ikone (efsi te instalil pes, fertil pale offline); o deskriptori e transparentsako akana phenel e service worker.
- 1.2.4 — 2026-10-22: fff-kit 1.1.2: PBKDF2 600.000 iteracie, apariba kontra clickjacking
- 1.2.3 — 2026-10-22: Sa e 13 nativne alert()/confirm()/prompt() vikipena (but-lipe, nevo-nav thaj thodipen kategoriake, fallback e linkoske kopiakoro, nechacho importo) si ladine le dialogurenca thaj mesajurenca ande i patrin (dzi akana tradusime); teksto ≥ 12 px pe mobilo; po-baro tinta ando talpa.

- 1.1.0 — 2026-10-14: Zachuipen thaj etiketisaripen e datengo (fff-kit).

- 1.0.0 — 2026-10-12: i versiya thaj i data e ultimone ciradimaski si sikavde ande i aplikacia
- **11 oktomvri 2026** (raundo 7) — CSP le `script-src` pala SHA-256 hash, bi `'unsafe-inline'`. O kruguo "o hash e skriptoski si ande o skripto korkoro" sas phagardo: i obolka kodimi ando quine ashel jekh marker ando than e CSP-metaske, thaj `buildSource` pherel les ando ladimos le meta e putrde patrinake (kadja o hash trajil numa ande i fisha pe disko, na ando `Q`). Dikhlo: i putrdi fisha si bajt-pe-bajt ekhi le `SELF_SOURCE`, thaj jekh fisha kerdi palal jekh ciradimos (dujto generacia) ladinel pe bi CSP-violacie thaj si, pe peski rig, jekh chachuno quine; axe 0 violacie pe 1280×800 thaj 360×740. Te editis o skripto le vastenca, kalkulis pale o hash ando CSP-meta.
- **11 oktomvri 2026** — thodo o quine: i obolka kodimi ande i patrin na sas la i orientaciaki marka `main`, kadja "ladin" thaj "sursa" kerenas jekh fisha ververo katar i putrdi; akana i ladini fisha si bajt-pe-bajt ekhi le putrdea (dikhlo). Thodi i sviitli tema, o stilo printimaske thaj o shortcut `/`. Nota: jekh CSP-politika pala o hash e skriptoski na efsi, ke o skripto si les peski kodimi sursa (korkoro-referenca); `'unsafe-inline'` ashel.
- **11 oktomvri 2026** — o kontentos e patrinako (rodipen, note, filtro, kategorie) si pakime ande jekh korkoro orientacia `main`, kadja axe-core del 0 violacie pe 1280×800 thaj 360×740; dikhlo ke o filtro thaj "sursa (quine)" kerên buti bi JS-greshe.
- I lista le 340 serviciango **na sas dikhli pale** ande kadja runda: e phenipena "bi konto / bilovorno / bi dikhipen pala tute" si le autoreske thaj e datake sikavdi ande i patrin ("dikhlo katar o autoro · 16 iunia 2026 · efsi te avel purano"), save ashile bi ciradipen; o pale-dikhipen kerel pes lokalno le `tools/verifica-servicii.mjs` (dikh `servicii-de-verificat.md`). I aplikacia na sas la numero e versiyaki.

### 1.2.2 — 2026-10-22
- E nava katar 15 rumunikane thodimata ando katalogo (TROM Maps, Wiktionary, portali e tribunalengo thaj avera) si akana tradusime ande sa e chiba.

