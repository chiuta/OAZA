# OAZĂ — interretaj servoj por talentuloj

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · **Esperanto** · [Latina](README.la.md)

**Versio:** 2.1.3 · **Laste ĝisdatigita:** 2026-11-22

**Stato:** stabila (2.0.1). La listo estis kontrolita de la aŭtoro la 16-an de junio 2026 kaj povas esti malaktuala; ĉi tiu revizio ne rekontrolis la servojn.

**Eksterrete:** parte. La paĝo kaj Focus funkcias eksterrete; la listigitaj servoj estas eksteraj kaj bezonas retan konekton (kontaktataj nur kiam vi klakas).

Lingvoj de la interfaco: **Română, English, Français, Italiano, Español, Português (PT), Deutsch, Magyar**

Katalogo de 340 senpagaj TTT-servoj en 54 kategorioj, elektitaj ĉar ili uzeblas sen konto (en baza formo), en unu sola HTML-dosiero.

**Rekte:** https://chiuta.github.io/OAZA/

![Ekrankopio](screenshot.en.png)

## Kio ĝi estas

OAZĂ estas "startpaĝo" en la spirito de la trade-free movado: listo de eksteraj iloj kaj servoj (serĉado, AI, mapoj, kodo, legado, muziko, scienco, libera programaro, rumanaj rimedoj kaj aliaj), grupigitaj laŭ kategorioj, kun serĉa breto, kiu malfermas la serĉilon laŭ via elekto. La aŭtoro kontrolis la liston la **16-an de junio 2026**; ĝi **povas esti malaktuala** (vidu "Limoj kaj avertoj").

La dosiero estas redaktebla "quine": ĝi modifeblas en la paĝo mem, kaj la butono "elŝuti" generas novan dosieron, ankaŭ memstaran, kun viaj ŝanĝoj.

## Funkcioj

- **Focus (2.0)**: la butono "🌿 focus" malfermas mallongan, tute eksterretan procezon: gviditan spirado (enspiri/teni/elspiri kun viveca cirklo, kiu respektas `prefers-reduced-motion`), paŭzojn kun mesaĝo kaj **ĉirkaŭan sonon generitan en la retumilo** (pluvo, bruna bruo, ondoj; WebAudio, sen sondosieroj). 3 pretaj programoj, **proprajn programojn** (reordigeblaj paŝoj de spirado/paŭzo; maks. 60 min) kaj **lokan taglibron** (daŭro, humoro 1–5, noto; konservita nur en la aparato, forviŝebla per unu klako). Ne estas medicina ilo.
- 340 servoj en 54 kategorioj; kartoj kun mallonga priskribo, domajno kaj etikedoj (`TROM`, `local`, `instabil`, `temp`, ★ rekomendita); kelkaj kategorioj havas singardan noton.
- Tuja filtrado de la listo (sendepende de diakritaj signoj: "cautare" trovas "Căutare"), kun mesaĝo kiam ne estas rezultoj; la klavo `/` movas la kursoron al la filtrokampo.
- Aŭtomata hela etoso (`prefers-color-scheme: light`) kaj presa stilo (kartoj en 3 kolumnoj, kun la plena adreso; stangoj kaj butonoj kaŝitaj).
- Serĉa breto kun 7 serĉiloj (DuckDuckGo, SearXNG, Brave, Startpage, Mojeek, Marginalia, Wikipedia); la serĉo malfermiĝas en nova langeto.
- Redakta reĝimo: vi aldonas, modifas, movas aŭ forigas servojn; aldonas, renomas aŭ forigas kategoriojn; redaktas la titolon kaj subtitolon; vidas kaj redaktas la krudajn JSON-datumojn; importas/eksportas JSON; restarigas la implicitan liston.
- Kunhavigo per ligilo kun fragmento `#d=` (via listo estas kodigita en la adreso); je la malfermo aperas averto, ke la listo ne estas tiu de la aŭtoro, kaj la adresoj estas purigitaj (nur `http`/`https`).
- "Elŝuti ĉi tiun dosieron" kaj "fonto (quine)": la dosiero rekonstruas sin, inkluzive de viaj ŝanĝoj.
- Averto kiam vi forlasas la paĝon, se vi havas nekonservitajn ŝanĝojn.
- Skripto por perioda kontrolo de la servoj: `tools/verifica-servicii.mjs` (lanĉata loke; en telefono, en Termux: `curl -sL https://raw.githubusercontent.com/chiuta/OAZA/main/tools/verifica-termux.sh | bash`; vidu `servicii-de-verificat.md`).

## Uzogvidilo

1. Malfermu la paĝon kaj foliumu la kategoriojn aŭ tajpu en la kampo "filtri la liston" por malvastigi la kartojn.
2. Por TTT-serĉo, elektu la serĉilon maldekstre de la breto, tajpu la terminon kaj premu "search" aŭ Enter; la elektita serĉilo malfermiĝas en nova langeto.
3. Klaku karton por malfermi la servon en nova langeto. Legu unue la priskribon kaj la noton de la kategorio (reklamoj, limoj, licencoj).
4. Por adapti vian liston, premu "✎ edit this page"; poste uzu la butonojn sur la kartoj kaj la supran breton.
5. Por konservi viajn ŝanĝojn, premu "↧ download this file" kaj konservu la dosieron; por sendi ilin al alia persono, premu "⇗ link" (tre grandaj listoj produktas tre longajn ligilojn).
6. "↺ reset" revenas al la implicita listo; "return to the original catalogue" (el la averto supre) forigas liston ŝargitan el ligilo.

## Privateco kaj reto

- Loka konservado: ĝi uzas nek `localStorage`, nek `sessionStorage`, nek IndexedDB, nek kuketojn; la ŝanĝoj ekzistas nur en la malfermita paĝo ĝis vi elŝutos ilin.
- Reto: la paĝo ne ŝargas skriptojn, tiparojn, bildojn aŭ aliajn eksterajn rimedojn. La sola reta voko de la paĝo estas peto al sia propra dosiero (sama origino), farata nur dum ŝargado kiam la paĝo estas servata per `http(s)`, por la indikilo "quine verified" sur la ĉapa insigno; ĝi havas tempolimon de 6 sekundoj. `Content-Security-Policy` en la paĝo limigas la konektojn al la sama origino.
- Eksteraj gastigantoj: tiuj de la 340 listigitaj servoj (318 apartaj domajnoj) kaj de la 7 serĉiloj. Ili estas kontaktataj **nur kiam vi klakas** karton aŭ "search"; la paĝo ne sendas referenton (`no-referrer`). La serĉa termino atingas la elektitan serĉilon, kaj tion, kion vi faras en la listigitaj servoj, regas ili, ne OAZĂ.
- Permesoj de la retumilo: ĝi petas neniun permeson (loko, fotilo, mikrofono).
- La aserto "sen telemetrio" rilatas al la dosiero OAZĂ, ne al la eksteraj servoj.

## Kion ĝi precize enhavas

OAZĂ estas listo de ligiloj, ne servo: "gifted" signifas proponita senpage, en la trade-free spirito. Ĝi gastigas nenion; ĝi grupigas kaj priskribas servojn funkciigatajn de aliaj. Kalkulite el la kodo: **340 servoj en 54 kategorioj**, 318 apartaj domajnoj, 44 markitaj per ★, etikedoj `trom` (6), `local` (8), `instabil` (7), `temp` (1).

Kategorioj (servoj laŭ kategorio): Căutare (8), Inteligență artificială (7), Hărți, vreme & navigare (8), Traducere & limbă (7), Fișiere & transfer (5), Documente, notițe & pastebin (6), Cod & dezvoltare (8), Date & diagrame (6), Imagine, PDF & design (8), Imagini libere & media CC (6), Comunicare (4), Video liber (3), Audio & unelte (5), Muzică & radio liber (7), Jocuri libere (6), Știință, matematică & cer (6), Cărți & lectură liberă (6), Știință & academic deschis (6), Învățare & referință (5), Confidențialitate & securitate (6), Frontend-uri private (4), Scriere & cuvinte (7), Cultură, artă & domeniu public (6), Date deschise & statistici (6), Playground-uri de cod (6), Focus & timp (6), Educație deschisă (OER) (6), România: instituții & date publice (6), România: biblioteci digitale (6), România: presă liberă (6), Cer, sateliți & UAP (8), Software liber & Linux (7), Scriitori RO: limbă & dicționare (5), Hărți meteo & seismologie RO (6), Radio & TV publice RO (6), Muzee & patrimoniu RO (6), Hărți istorice (6), Benzi desenate & SF (6), Radiouri tematice (7), Muzică clasică liberă (6), Film în domeniu public (6), Hărți meteo marine (6), Jocuri de logică (6), Fonturi libere (6), Programe libere esențiale (10), Distribuții Linux (8), Libertate digitală & licențe (8), Cloud personal & self-hosting (8), Căutare liberă & metacăutare (7), Android liber & degooglizat (6), Unelte pentru muzicieni (6), Hărți stelare & atlas ceresc (6), Sănătate & prim-ajutor (6), Utilitare & viteză (6).

Por kiu: ĉiu, kiu volas TTT-ilojn sen konto kaj, laŭeble, sen reklamoj aŭ spurado; la akcento estas sur rumanlingvaj uzantoj (rumanaj institucioj, ciferecaj bibliotekoj, gazetaro, publika radio kaj televido, muzeoj, veterprognozo). Listigo ne estas rekomendo (vidu sube). La sama priskribo troviĝas en la aplikaĵo, sub "What is OAZĂ and what does it contain?".

## Limoj kaj avertoj

- **Servoj de triaj partioj.** La listigitaj servoj ne apartenas al la aŭtoro kaj ne havas rilaton kun li (krom tiuj markitaj TROM). Listigo ne estas rekomendo. Ili povas postuli konton, montri reklamojn, aldoni pagajn planojn, ŝanĝi siajn kondiĉojn aŭ malaperi iam ajn.
- **Asertoj ne aŭtomate kontrolitaj.** Etikedoj kiel "sen konto", "senpaga", "open-source", "sen spurado" reproduktas la scion de la aŭtoro aŭ la proprajn deklarojn de la servoj, je la dato de kontrolo (16-a de junio 2026); ili ne estas garantioj. `servicii-de-verificat.md` enhavas la liston de servoj, kiujn oni devas rekontroli permane, kaj periodan proceduron.
- **Privateco.** Ne sendu sentemajn datumojn al publikaj servoj (dosiertransdono, notoj, vokoj, skanado). Fasadoj tra Farside alidirektas al publikaj instancoj funkciigataj de triaj partioj kaj ofte ne disponeblas.
- **Aŭtorrajto.** La stato "publika havaĵo" malsamas de lando al lando; la licencoj de bildoj, muziko kaj tiparoj malsamas de servo al servo. Kontrolu la licencon antaŭ reuzo.
- **Sano kaj sekureco.** Medicinaj rimedoj estas ĝenerala informo kaj ne anstataŭas kuracistan konsulton; en urĝo vokiĝu 112. Veteraj/maraj mapoj ne estas la sola fonto por navigado aŭ sekureco.
- **Kunhavigitaj listoj.** Ligilo `#d=` povas montri liston farita de iu alia; la adresoj estas filtritaj al `http`/`https`, sed kontrolu la celon antaŭ ol malfermi nekonatan servon.

## Lanĉo loke / eksterrete

Elŝutu `index.html` kaj malfermu ĝin en retumilo. La katalogo, filtrado kaj redaktado funkcias sen interreto; la listigitaj servoj kaj la serĉiloj bezonas konekton. La indikilo "quine verified" aperas nur kiam la dosiero estas servata per `http(s)`.

## Licenco

MIT — vidu la dosieron LICENSE.

## Aŭtoro

Alexio — Alexandru-Ionuț Chiuță, kontakto: alexio@trom.tf

## Resumo en la angla

OAZĂ estas unudosiera rumanlingva katalogo de 340 senpagaj TTT-servoj en 54 kategorioj, elektitaj ĉar ilia baza uzo ne bezonas konton, plus serĉa breto, kiu malfermas vian elektitan serĉilon. Ĝi estas redaktebla kaj memreprodukta ("quine"): elŝuto produktas novan memstaran dosieron kun viaj ŝanĝoj. La paĝo mem havas nenian telemetrion, nenian konservadon en la retumilo kaj ne ŝargas eksterajn rimedojn; eksteraj retejoj estas kontaktataj nur kiam vi klakas. La priskriboj de servoj de triaj partioj estis kontrolitaj de la aŭtoro la 16-an de junio 2026 kaj povas esti malaktualaj; vidu `servicii-de-verificat.md` kaj `tools/verifica-servicii.mjs`.

## Historio / Ŝanĝolisto


### 2.0.1 — 2026-10-27

Nur teksto: klara priskribo de tio, kion OAZĂ enhavas kaj por kiu (en la aplikaĵo kaj en ĉi tiu README), linioj Status / Offline. Vidu CHANGELOG.md.
### 1.2.6 — 2026-10-22

fff-kit 1.1.4: tuŝceloj kaj minimuma teksta grandeco.

- 1.2.5 — 2026-10-22: Eksterrete: reala service worker, web manifest kaj piktogramoj (instalebla, rekomencas eksterrete); la transparenca priskribilo nun deklaras la service worker.
- 1.2.4 — 2026-10-22: fff-kit 1.1.2: PBKDF2 kun 600 000 ripetoj, protekto kontraŭ clickjacking
- 1.2.3 — 2026-10-22: Ĉiuj 13 denaskaj alert()/confirm()/prompt() vokoj (forigo, renomado kaj aldono de kategorio, rezerva kopio de ligilo, nevalida importo) estas anstataŭigitaj per dialogoj kaj sciigoj en la paĝo (jam tradukitaj); teksto ≥ 12 px en poŝtelefono; pli granda celo en la piedlinio.

- 1.1.0 — 2026-10-14: Sekurkopio kaj etikedado de datumoj (fff-kit).

- 1.0.0 — 2026-10-12: la versio kaj la dato de la lasta ĝisdatigo estas montrataj en la aplikaĵo
- **11-a de oktobro 2026** (rondo 7) — CSP kun `script-src` laŭ SHA-256-haketo, sen `'unsafe-inline'`. La cirklo "la haketo de la skripto estas en la skripto mem" estis rompita: la ŝelo kodigita en la quine enhavas markilon anstataŭ la CSP-meta, kaj `buildSource` plenigas ĝin dum ruliĝo per la meta de la malfermita paĝo (tiel la haketo vivas nur en la dosiero sur disko, ne en `Q`). Kontrolite: la malfermita dosiero estas bajto post bajto identa al `SELF_SOURCE`, kaj dosiero generita post modifo (dua generacio) ŝargiĝas sen CSP-malobservoj kaj siavice estas fidela quine; axe 0 malobservoj ĉe 1280×800 kaj 360×740. Se vi redaktas la skripton permane, rekalkulu la haketon en la CSP-meta.
- **11-a de oktobro 2026** — riparita la quine: la ŝelo kodigita en la paĝo ne inkluzivis la orientilon `main`, tial "elŝuti" kaj "fonto" produktis dosieron malsaman ol la malfermita; nun la elŝutita dosiero estas bajto post bajto identa al la malfermita (kontrolite). Aldonitaj la hela etoso, la presa stilo kaj la ŝparvojo `/`. Noto: CSP-politiko kun skripta haketo ne eblas, ĉar la skripto enhavas sian propran kodigitan fontkodon (mem-referenco); `'unsafe-inline'` restas.
- **11-a de oktobro 2026** — la enhavo de la paĝo (serĉo, notoj, filtro, kategorioj) estas envolvita en unu orientilon `main`, tial axe-core donas 0 malobservojn ĉe 1280×800 kaj 360×740; kontrolite, ke la filtro kaj "fonto (quine)" funkcias sen JS-eraroj.
- La listo de 340 servoj **ne estis rekontrolita** en ĉi tiu rondo: la asertoj "sen konto / senpaga / sen spurado" apartenas al la aŭtoro kaj al la dato montrata en la paĝo ("kontrolita de la aŭtoro · 16-a de junio 2026 · povas esti malaktuala"), kiu restis senŝanĝa; la rekontrolo okazas loke per `tools/verifica-servicii.mjs` (vidu `servicii-de-verificat.md`). La aplikaĵo ne havas versionumeron.

### 1.2.2 — 2026-10-22
- La nomoj de ĉirkaŭ 15 rumanlingvaj katalogaj eroj (TROM Maps, Wiktionary, Courts portal kaj aliaj) nun estas tradukitaj en ĉiuj lingvoj.

