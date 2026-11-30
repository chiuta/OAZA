# OAZĂ — shërbime në linjë për të talentuarit

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · **Shqip** · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

**Versioni:** 2.1.3 · **Përditësuar së fundi:** 2026-11-22

**Statusi:** i qëndrueshëm (2.0.1). Lista u kontrollua nga autori më 16 qershor 2026 dhe mund të jetë e vjetruar; ky rishikim nuk i ka rikontrolluar shërbimet.

**Jashtë linje:** pjesërisht. Faqja dhe Focus funksionojnë jashtë linje; shërbimet e listuara janë të jashtme dhe kërkojnë lidhje me rrjetin (kontaktohen vetëm kur klikoni).

Gjuhët e ndërfaqes: **Română, English, Français, Italiano, Español, Português (PT), Deutsch, Magyar**

Një katalog me 340 shërbime ueb falas në 54 kategori, të zgjedhura sepse mund të përdoren pa llogari (në formën e tyre bazë), në një skedar të vetëm HTML.

**Drejtpërdrejt:** https://chiuta.github.io/OAZA/

![Pamje ekrani](screenshot.en.png)

## Çfarë është

OAZĂ është një "faqe nisjeje" në frymën e lëvizjes trade-free: një listë mjetesh dhe shërbimesh të jashtme (kërkim, IA, harta, kod, leximi, muzikë, shkencë, softuer i lirë, burime rumune e të tjera), të grupuara sipas kategorive, me një shirit kërkimi që hap motorin e kërkimit që zgjidhni ju. Autori e kontrolloi listën më **16 qershor 2026**; ajo **mund të jetë e vjetruar** (shihni "Kufizimet dhe paralajmërimet").

Skedari është një "quine" i redaktueshëm: mund të ndryshohet brenda faqes, dhe butoni "shkarko" prodhon një skedar të ri, gjithashtu të vetëmjaftueshëm, me ndryshimet tuaja.

## Veçoritë

- **Focus (2.0)**: butoni "🌿 focus" hap një rrjedhë të shkurtër, plotësisht jashtë linje: frymëmarrje e udhëhequr (thith/mbaj/lësho me një rreth të animuar që respekton `prefers-reduced-motion`), pauza me një mesazh dhe **tinguj ambienti të prodhuar në shfletues** (shi, zhurmë kafe, dallgë; WebAudio, pa skedarë audio). 3 programe të gatshme, **programe të personalizuara** (hapa frymëmarrjeje/pauze që riorganizohen; maks. 60 min) dhe një **ditar lokal** (kohëzgjatja, humori 1–5, shënim; ruhet vetëm në pajisje, fshihet me një klikim). Nuk është mjet mjekësor.
- 340 shërbime në 54 kategori; karta me përshkrim të shkurtër, domen dhe etiketa (`TROM`, `local`, `instabil`, `temp`, ★ e rekomanduar); disa kategori kanë një shënim kujdesi.
- Filtrim i çastit i listës (pa dallim shenjash diakritike: "cautare" gjen "Căutare"), me një mesazh kur nuk ka rezultate; tasti `/` e çon kursorin te fusha e filtrit.
- Temë e çelët automatike (`prefers-color-scheme: light`) dhe stil shtypjeje (karta në 3 kolona, me adresën e plotë; shiritat dhe butonat fshihen).
- Shirit kërkimi me 7 motorë (DuckDuckGo, SearXNG, Brave, Startpage, Mojeek, Marginalia, Wikipedia); kërkimi hapet në një skedë të re.
- Mënyra e redaktimit: shtoni, ndryshoni, zhvendosni ose fshini shërbime; shtoni, riemërtoni ose fshini kategori; redaktoni titullin dhe nëntitullin; shihni e redaktoni të dhënat JSON të papërpunuara; importoni/eksportoni JSON; riktheni listën e parazgjedhur.
- Ndarje përmes një lidhjeje me fragment `#d=` (lista juaj kodohet në adresë); kur hapet, shfaqet një paralajmërim se lista nuk është e autorit, dhe adresat pastrohen (vetëm `http`/`https`).
- "Shkarko këtë skedar" dhe "burimi (quine)": skedari rindërtohet vetë, përfshirë ndryshimet tuaja.
- Paralajmërim kur largoheni nga faqja nëse keni ndryshime të paruajtura.
- Një skript për verifikimin periodik të shërbimeve: `tools/verifica-servicii.mjs` (ekzekutohet lokalisht; në telefon, në Termux: `curl -sL https://raw.githubusercontent.com/chiuta/OAZA/main/tools/verifica-termux.sh | bash`; shihni `servicii-de-verificat.md`).

## Udhëzues përdorimi

1. Hapni faqen dhe shfletoni kategoritë ose shkruani në fushën "filtro listën" për të ngushtuar kartat.
2. Për një kërkim në ueb, zgjidhni motorin në të majtë të shiritit, shkruani termin dhe shtypni "search" ose Enter; motori i zgjedhur hapet në një skedë të re.
3. Klikoni një kartë për të hapur shërbimin në një skedë të re. Lexoni më parë përshkrimin dhe shënimin e kategorisë (reklama, kufizime, licenca).
4. Për të personalizuar listën tuaj, shtypni "✎ edit this page"; pastaj përdorni butonat në karta dhe shiritin e sipërm.
5. Për të ruajtur ndryshimet, shtypni "↧ download this file" dhe ruani skedarin; për t'ua dërguar dikujt tjetër, shtypni "⇗ link" (listat shumë të mëdha japin lidhje shumë të gjata).
6. "↺ reset" kthen te lista e parazgjedhur; "return to the original catalogue" (nga paralajmërimi në krye) heq një listë të ngarkuar nga një lidhje.

## Privatësia dhe rrjeti

- Ruajtja lokale: nuk përdor `localStorage`, `sessionStorage`, IndexedDB apo cookie; ndryshimet ekzistojnë vetëm në faqen e hapur deri sa t'i shkarkoni.
- Rrjeti: faqja nuk ngarkon skripte, shkronja, imazhe apo burime të tjera të jashtme. Thirrja e vetme në rrjet e faqes është një kërkesë te skedari i vet (i njëjti origjinë), e bërë vetëm gjatë ngarkimit kur faqja shërbehet përmes `http(s)`, për treguesin "quine verified" në distinktivin e kreut; ka një afat prej 6 sekondash. Një `Content-Security-Policy` në faqe i kufizon lidhjet në të njëjtën origjinë.
- Hostet e jashtëm: ata të 340 shërbimeve të listuara (318 domene të ndryshme) dhe të 7 motorëve të kërkimit. Kontaktohen **vetëm kur klikoni** një kartë ose "search"; faqja nuk dërgon referues (`no-referrer`). Termi i kërkimit arrin te motori i zgjedhur, dhe ç'bëni në shërbimet e listuara rregullohet nga ato, jo nga OAZĂ.
- Lejet e shfletuesit: nuk kërkon asnjë leje (vendndodhje, kamerë, mikrofon).
- Pohimi "pa telemetri" i referohet skedarit OAZĂ, jo shërbimeve të jashtme.

## Çfarë përmban saktësisht

OAZĂ është një listë lidhjesh, jo një shërbim: "gifted" do të thotë i ofruar falas, në frymën trade-free. Nuk strehon asgjë; grupon dhe përshkruan shërbime të drejtuara nga të tjerë. Numëruar nga kodi: **340 shërbime në 54 kategori**, 318 domene të ndryshme, 44 të shënuara me ★, etiketat `trom` (6), `local` (8), `instabil` (7), `temp` (1).

Kategoritë (shërbime për kategori): Căutare (8), Inteligență artificială (7), Hărți, vreme & navigare (8), Traducere & limbă (7), Fișiere & transfer (5), Documente, notițe & pastebin (6), Cod & dezvoltare (8), Date & diagrame (6), Imagine, PDF & design (8), Imagini libere & media CC (6), Comunicare (4), Video liber (3), Audio & unelte (5), Muzică & radio liber (7), Jocuri libere (6), Știință, matematică & cer (6), Cărți & lectură liberă (6), Știință & academic deschis (6), Învățare & referință (5), Confidențialitate & securitate (6), Frontend-uri private (4), Scriere & cuvinte (7), Cultură, artă & domeniu public (6), Date deschise & statistici (6), Playground-uri de cod (6), Focus & timp (6), Educație deschisă (OER) (6), România: instituții & date publice (6), România: biblioteci digitale (6), România: presă liberă (6), Cer, sateliți & UAP (8), Software liber & Linux (7), Scriitori RO: limbă & dicționare (5), Hărți meteo & seismologie RO (6), Radio & TV publice RO (6), Muzee & patrimoniu RO (6), Hărți istorice (6), Benzi desenate & SF (6), Radiouri tematice (7), Muzică clasică liberă (6), Film în domeniu public (6), Hărți meteo marine (6), Jocuri de logică (6), Fonturi libere (6), Programe libere esențiale (10), Distribuții Linux (8), Libertate digitală & licențe (8), Cloud personal & self-hosting (8), Căutare liberă & metacăutare (7), Android liber & degooglizat (6), Unelte pentru muzicieni (6), Hărți stelare & atlas ceresc (6), Sănătate & prim-ajutor (6), Utilitare & viteză (6).

Për kë: këdo që dëshiron mjete ueb pa llogari dhe, sa më shumë që është e mundur, pa reklama apo gjurmim; theksi është te përdoruesit rumunishtfolës (institucionet rumune, bibliotekat dixhitale, shtypi, radioja dhe televizioni publik, muzetë, moti). Listimi nuk është rekomandim (shihni më poshtë). I njëjti përshkrim është në aplikacion, te "What is OAZĂ and what does it contain?".

## Kufizimet dhe paralajmërimet

- **Shërbime të palëve të treta.** Shërbimet e listuara nuk i përkasin autorit dhe nuk kanë lidhje me të (përveç atyre të etiketuara TROM). Listimi nuk është rekomandim. Ato mund të kërkojnë llogari, të shfaqin reklama, të shtojnë plane me pagesë, të ndryshojnë kushtet ose të zhduken në çdo kohë.
- **Pohime të paverifikuara automatikisht.** Etiketa si "pa llogari", "falas", "open-source", "pa gjurmim" pasqyrojnë njohuritë e autorit ose deklaratat e vetë shërbimeve, që nga data e verifikimit (16 qershor 2026); nuk janë garanci. `servicii-de-verificat.md` përmban listën e shërbimeve që duhen rikontrolluar dorazi dhe një procedurë periodike.
- **Privatësia.** Mos dërgoni të dhëna të ndjeshme te shërbime publike (transferim skedarësh, shënime, thirrje, skanim). Ndërfaqet përmes Farside ridrejtojnë te instanca publike të drejtuara nga palë të treta dhe shpesh nuk janë të disponueshme.
- **E drejta e autorit.** Statusi "në domenin publik" ndryshon nga një vend në tjetrin; licencat e imazheve, muzikës dhe shkronjave ndryshojnë nga një shërbim te tjetri. Kontrolloni licencën para ripërdorimit.
- **Shëndeti dhe siguria.** Burimet mjekësore janë informacion i përgjithshëm dhe nuk zëvendësojnë një konsultë mjekësore; në urgjencë telefononi 112. Hartat e motit/detare nuk janë burimi i vetëm për navigim apo siguri.
- **Lista të ndara.** Një lidhje `#d=` mund të shfaqë një listë të bërë nga dikush tjetër; adresat filtrohen në `http`/`https`, por kontrolloni destinacionin para se të hapni një shërbim të panjohur.

## Ekzekutimi lokal / jashtë linje

Shkarkoni `index.html` dhe hapeni në një shfletues. Katalogu, filtrimi dhe redaktimi funksionojnë pa internet; shërbimet e listuara dhe motorët e kërkimit kërkojnë lidhje. Treguesi "quine verified" shfaqet vetëm kur skedari shërbehet përmes `http(s)`.

## Licenca

MIT — shihni skedarin LICENSE.

## Autori

Alexio — Alexandru-Ionuț Chiuță, kontakt: alexio@trom.tf

## Përmbledhje në anglisht

OAZĂ është një katalog me një skedar të vetëm në gjuhën rumune, me 340 shërbime ueb falas në 54 kategori, të zgjedhura sepse përdorimi i tyre bazë nuk kërkon llogari, plus një shirit kërkimi që hap motorin e zgjedhur nga ju. Është i redaktueshëm dhe vetëriprodhues ("quine"): shkarkimi prodhon një skedar të ri të pavarur me ndryshimet tuaja. Vetë faqja nuk ka telemetri, nuk përdor ruajtje të shfletuesit dhe nuk ngarkon burime të jashtme; sajtet e jashtme kontaktohen vetëm kur klikoni. Përshkrimet e shërbimeve të palëve të treta u kontrolluan nga autori më 16 qershor 2026 dhe mund të jenë të vjetruara; shihni `servicii-de-verificat.md` dhe `tools/verifica-servicii.mjs`.

## Historiku / Regjistri i ndryshimeve


### 2.0.1 — 2026-10-27

Vetëm tekst: përshkrim i qartë i asaj që përmban OAZĂ dhe për kë (në aplikacion dhe në këtë README), rreshtat Status / Offline. Shihni CHANGELOG.md.
### 1.2.6 — 2026-10-22

fff-kit 1.1.4: objektivat e prekjes dhe madhësia minimale e tekstit.

- 1.2.5 — 2026-10-22: Jashtë linje: service worker i vërtetë, web manifest dhe ikona (instalohet, rinis jashtë linje); përshkruesi i transparencës tani deklaron service worker.
- 1.2.4 — 2026-10-22: fff-kit 1.1.2: PBKDF2 me 600 000 përsëritje, mbrojtje kundër clickjacking
- 1.2.3 — 2026-10-22: Të 13 thirrjet native alert()/confirm()/prompt() (fshirje, riemërtim dhe shtim kategorie, alternativa e kopjimit të lidhjes, import i pavlefshëm) zëvendësohen me dialogë dhe njoftime brenda faqes (të përkthyera tashmë); tekst ≥ 12 px në celular; objektiv më i madh te fundfaqja.

- 1.1.0 — 2026-10-14: Kopjeruajtje dhe etiketim i të dhënave (fff-kit).

- 1.0.0 — 2026-10-12: versioni dhe data e përditësimit të fundit shfaqen në aplikacion
- **11 tetor 2026** (raundi 7) — CSP me `script-src` sipas hashit SHA-256, pa `'unsafe-inline'`. Rrethi "hashi i skriptit është në vetë skriptin" u thye: guaska e koduar në quine përmban një shenjë në vend të meta-s CSP, dhe `buildSource` e plotëson gjatë ekzekutimit me meta-n e faqes së hapur (kështu hashi jeton vetëm në skedarin në disk, jo në `Q`). Verifikuar: skedari i hapur është bajt për bajt identik me `SELF_SOURCE`, dhe një skedar i prodhuar pas një ndryshimi (brezi i dytë) ngarkohet pa shkelje CSP dhe është nga ana e vet një quine besnik; axe 0 shkelje në 1280×800 dhe 360×740. Nëse e redaktoni skriptin dorazi, rillogaritni hashin në meta-n CSP.
- **11 tetor 2026** — u rregullua quine: guaska e koduar në faqe nuk përfshinte pikëreferimin `main`, kështu "shkarko" dhe "burimi" prodhonin një skedar të ndryshëm nga ai i hapur; tani skedari i shkarkuar është bajt për bajt identik me të hapurin (verifikuar). U shtuan tema e çelët, stili i shtypjes dhe shkurtorja `/`. Shënim: një politikë CSP me hash skripti nuk është e mundur, sepse skripti përmban kodin e vet burimor të koduar (vetëreferim); `'unsafe-inline'` mbetet.
- **11 tetor 2026** — përmbajtja e faqes (kërkimi, shënimet, filtri, kategoritë) është e mbështjellë në një pikëreferim të vetëm `main`, kështu axe-core jep 0 shkelje në 1280×800 dhe 360×740; u verifikua që filtri dhe "burimi (quine)" funksionojnë pa gabime JS.
- Lista me 340 shërbime **nuk u rikontrollua** në këtë raund: pohimet "pa llogari / falas / pa gjurmim" i përkasin autorit dhe datës së treguar në faqe ("kontrolluar nga autori · 16 qershor 2026 · mund të jetë e vjetruar"), e cila mbeti e pandryshuar; rikontrollimi bëhet lokalisht me `tools/verifica-servicii.mjs` (shihni `servicii-de-verificat.md`). Aplikacioni nuk ka numër versioni.

### 1.2.2 — 2026-10-22
- Emrat e rreth 15 hyrjeve të katalogut në gjuhën rumune (TROM Maps, Wiktionary, Courts portal e të tjera) tani janë përkthyer në të gjitha gjuhët.

