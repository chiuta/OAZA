# OAZĂ — officia interretialia ingeniosis

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · **Latina**

**Versio:** 2.1.3 · **Ultima renovatio:** 2026-11-22

**Status:** stabilis (2.0.1). Index ab auctore die 16 Iunii 2026 inspectus est et exolevisse potest; haec recensio officia non denuo inspexit.

**Sine rete:** ex parte. Pagina et Focus sine rete operantur; officia enumerata externa sunt et nexum cum rete requirunt (solum cum premis adeuntur).

Linguae interfaciei: **Română, English, Français, Italiano, Español, Português (PT), Deutsch, Magyar**

Catalogus 340 officiorum interretialium gratuitorum in 54 categoriis, electorum quia sine ratione (in forma fundamentali) adhiberi possunt, in uno tantum fasciculo HTML.

**In vivo:** https://chiuta.github.io/OAZA/

![Imago scaenae](screenshot.en.png)

## Quid sit

OAZĂ est "pagina initialis" ad exemplum motus trade-free: index instrumentorum et officiorum externorum (quaestio, intellegentia artificialis, tabulae geographicae, codex, lectio, musica, scientia, programmata libera, subsidia Romanica aliaque), per categorias ordinatorum, cum vecte quaestionis qui machinam quaestionis a te electam aperit. Auctor indicem die **16 Iunii 2026** inspexit; **exolevisse potest** (vide "Fines et monita").

Fasciculus est "quine" emendabilis: in pagina ipsa mutari potest, et bottonus "deponere" novum fasciculum gignit, itidem per se sufficientem, cum mutationibus tuis.

## Facultates

- **Focus (2.0)**: bottonus "🌿 focus" brevem processum plane sine rete aperit: respirationem ductam (inspirare/tenere/exspirare cum circulo animato qui `prefers-reduced-motion` observat), pausas cum nuntio et **sonum ambientem in navigatro generatum** (pluvia, strepitus fuscus, fluctus; WebAudio, sine fasciculis sonoris). 3 programmata parata, **programmata propria** (gradus respirationis/pausae ordine mutabiles; max. 60 min) et **diarium locale** (duratio, animus 1–5, nota; in instrumento tantum servatur, uno pressu deletur). Non est instrumentum medicum.
- 340 officia in 54 categoriis; tabellae cum brevi descriptione, dominio et notis (`TROM`, `local`, `instabil`, `temp`, ★ commendatum); quaedam categoriae notam cautionis habent.
- Index statim colatur (sine discrimine diacriticorum: "cautare" invenit "Căutare"), cum nuntio ubi nihil invenitur; clavis `/` cursorem ad campum colandi movet.
- Thema clarum automaticum (`prefers-color-scheme: light`) et stilus impressionis (tabellae in 3 columnis, cum plena inscriptione; vectes et bottoni celati).
- Vectis quaestionis cum 7 machinis (DuckDuckGo, SearXNG, Brave, Startpage, Mojeek, Marginalia, Wikipedia); quaestio in nova tabula aperitur.
- Modus emendandi: officia addis, mutas, moves vel delis; categorias addis, renominas vel delis; titulum et subtitulum emendas; data JSON cruda vides et emendas; JSON importas/exportas; indicem praedefinitum restituis.
- Communicatio per nexum cum fragmento `#d=` (index tuus in inscriptione codicatur); in apertura monitum apparet indicem non esse auctoris, et inscriptiones purgantur (solum `http`/`https`).
- "Hunc fasciculum deponere" et "fons (quine)": fasciculus se ipsum reficit, mutationibus tuis inclusis.
- Monitum cum paginam relinquis si mutationes non servatas habes.
- Scriptum ad officia periodice verificanda: `tools/verifica-servicii.mjs` (localiter exsequendum; in telephono, in Termux: `curl -sL https://raw.githubusercontent.com/chiuta/OAZA/main/tools/verifica-termux.sh | bash`; vide `servicii-de-verificat.md`).

## Manuale usoris

1. Aperi paginam et categorias perlustra vel in campo "colare indicem" scribe ut tabellae contrahantur.
2. Ad quaestionem interretialem, machinam a sinistra vectis elige, terminum scribe et preme "search" vel Enter; machina electa in nova tabula aperitur.
3. Tabellam preme ut officium in nova tabula aperiatur. Prius descriptionem et notam categoriae lege (reclamationes, fines, licentiae).
4. Ad indicem tuum aptandum, preme "✎ edit this page"; deinde bottonibus in tabellis et vecte superiore utere.
5. Ut mutationes serves, preme "↧ download this file" et fasciculum serva; ut eas alii mittas, preme "⇗ link" (indices permagni nexus perlongos efficiunt).
6. "↺ reset" ad indicem praedefinitum redit; "return to the original catalogue" (ex monito in summo) indicem ex nexu onustum removet.

## Secretum et rete

- Repositio localis: neque `localStorage`, neque `sessionStorage`, neque IndexedDB, neque crustula adhibet; mutationes in pagina aperta tantum exsistunt donec eas deposueris.
- Rete: pagina nulla scripta, formas litterarum, imagines aliasve res externas onerat. Unica paginae vocatio retialis est petitio ad proprium fasciculum (eadem origo), tantum in onerando facta cum pagina per `http(s)` praebetur, ad indicium "quine verified" in insigni capitis; terminum 6 secundorum habet. `Content-Security-Policy` in pagina nexus ad eandem originem coercet.
- Hospites externi: hospites 340 officiorum enumeratorum (318 dominia diversa) et 7 machinarum quaestionis. **Solum cum premis** tabellam vel "search" adeuntur; pagina nullum referentem mittit (`no-referrer`). Terminus quaestionis ad machinam electam pervenit, et quae in officiis enumeratis agis, ab illis regitur, non ab OAZĂ.
- Permissiones navigatri: nullam permissionem petit (locum, camerum, microphonum).
- Adfirmatio "sine telemetria" ad fasciculum OAZĂ pertinet, non ad officia externa.

## Quid exacte contineat

OAZĂ est index nexuum, non officium: "gifted" significat gratis oblatum, in spiritu trade-free. Nihil hospitatur; officia ab aliis administrata congregat et describit. Ex codice numeratum: **340 officia in 54 categoriis**, 318 dominia diversa, 44 ★ notata, notae `trom` (6), `local` (8), `instabil` (7), `temp` (1).

Categoriae (officia per categoriam): Căutare (8), Inteligență artificială (7), Hărți, vreme & navigare (8), Traducere & limbă (7), Fișiere & transfer (5), Documente, notițe & pastebin (6), Cod & dezvoltare (8), Date & diagrame (6), Imagine, PDF & design (8), Imagini libere & media CC (6), Comunicare (4), Video liber (3), Audio & unelte (5), Muzică & radio liber (7), Jocuri libere (6), Știință, matematică & cer (6), Cărți & lectură liberă (6), Știință & academic deschis (6), Învățare & referință (5), Confidențialitate & securitate (6), Frontend-uri private (4), Scriere & cuvinte (7), Cultură, artă & domeniu public (6), Date deschise & statistici (6), Playground-uri de cod (6), Focus & timp (6), Educație deschisă (OER) (6), România: instituții & date publice (6), România: biblioteci digitale (6), România: presă liberă (6), Cer, sateliți & UAP (8), Software liber & Linux (7), Scriitori RO: limbă & dicționare (5), Hărți meteo & seismologie RO (6), Radio & TV publice RO (6), Muzee & patrimoniu RO (6), Hărți istorice (6), Benzi desenate & SF (6), Radiouri tematice (7), Muzică clasică liberă (6), Film în domeniu public (6), Hărți meteo marine (6), Jocuri de logică (6), Fonturi libere (6), Programe libere esențiale (10), Distribuții Linux (8), Libertate digitală & licențe (8), Cloud personal & self-hosting (8), Căutare liberă & metacăutare (7), Android liber & degooglizat (6), Unelte pentru muzicieni (6), Hărți stelare & atlas ceresc (6), Sănătate & prim-ajutor (6), Utilitare & viteză (6).

Cui: cuivis qui instrumenta interretialia sine ratione et, quantum fieri potest, sine reclamationibus vel vestigatione cupit; pondus in usoribus Romanice loquentibus ponitur (institutiones Romanicae, bibliothecae digitales, diurna, radiophonia et televisio publica, musea, tempestas). Enumeratio commendatio non est (vide infra). Eadem descriptio in applicatione est, sub "What is OAZĂ and what does it contain?".

## Fines et monita

- **Officia tertiarum partium.** Officia enumerata auctoris non sunt nec cum eo coniunctionem habent (exceptis iis quae TROM notantur). Enumeratio commendatio non est. Rationem postulare, reclamationes ostendere, consilia pretio constantia addere, condiciones mutare vel quovis tempore evanescere possunt.
- **Adfirmationes non automatice verificatae.** Notae quales "sine ratione", "gratis", "open-source", "sine vestigatione" scientiam auctoris vel ipsorum officiorum declarationes referunt, ad diem verificationis (16 Iunii 2026); non sunt cautiones. `servicii-de-verificat.md` indicem officiorum quae manu denuo inspicienda sunt et rationem periodicam continet.
- **Secretum.** Noli data sensibilia ad officia publica mittere (translatio fasciculorum, notae, vocationes, perscrutatio). Frontendes per Farside ad exempla publica a tertiis administrata deflectunt et saepe praesto non sunt.
- **Ius auctoris.** Condicio "in dominio publico" a regione ad regionem differt; licentiae imaginum, musicae et formarum litterarum ab officio ad officium differunt. Licentiam ante reutendum inspice.
- **Salus et securitas.** Subsidia medica notitia generalis sunt nec consultationem medicam supplent; in necessitate voca 112. Tabulae tempestatis/maritimae non sunt unicus fons ad navigationem vel securitatem.
- **Indices communicati.** Nexus `#d=` indicem ab alio factum ostendere potest; inscriptiones ad `http`/`https` coluntur, sed destinationem inspice antequam officium ignotum aperias.

## Localiter / sine rete exsequi

Depone `index.html` et in navigatro aperi. Catalogus, colatio et emendatio sine interrete operantur; officia enumerata et machinae quaestionis nexum requirunt. Indicium "quine verified" tantum apparet cum fasciculus per `http(s)` praebetur.

## Licentia

MIT — vide fasciculum LICENSE.

## Auctor

Alexio — Alexandru-Ionuț Chiuță, contactus: alexio@trom.tf

## Summarium Anglicum

OAZĂ est catalogus Romanice scriptus in uno fasciculo, 340 officiorum interretialium gratuitorum in 54 categoriis, electorum quia usus eorum fundamentalis rationem non requirit, additur vectis quaestionis qui machinam a te electam aperit. Emendabilis est et se ipsum reproducens ("quine"): depositio novum fasciculum per se stantem cum mutationibus tuis gignit. Pagina ipsa nullam telemetriam, nullam repositionem navigatri habet nec res externas onerat; loca externa solum cum premis adeuntur. Descriptiones officiorum tertiarum partium ab auctore die 16 Iunii 2026 inspectae sunt et exolevisse possunt; vide `servicii-de-verificat.md` et `tools/verifica-servicii.mjs`.

## Historia / Index mutationum


### 2.0.1 — 2026-10-27

Textus tantum: clara descriptio eius quod OAZĂ contineat et cui (in applicatione et in hoc README), lineae Status / Offline. Vide CHANGELOG.md.
### 1.2.6 — 2026-10-22

fff-kit 1.1.4: fines tactus et minima magnitudo textus.

- 1.2.5 — 2026-10-22: Sine rete: verus service worker, web manifest et icones (installari potest, sine rete restart); descriptor perspicuitatis nunc service worker declarat.
- 1.2.4 — 2026-10-22: fff-kit 1.1.2: PBKDF2 cum 600 000 iterationum, tutela contra clickjacking
- 1.2.3 — 2026-10-22: Omnes 13 vocationes nativae alert()/confirm()/prompt() (deletio, renominatio et additio categoriae, reductio ad exscriptionem nexus, importatio invalida) dialogis et nuntiis in pagina substituuntur (iam translatis); textus ≥ 12 px in telephonis; maior finis in pede paginae.

- 1.1.0 — 2026-10-14: Exemplar subsidiarium et notatio datorum (fff-kit).

- 1.0.0 — 2026-10-12: versio et dies ultimae renovationis in applicatione ostenduntur
- **11 Octobris 2026** (circuitus 7) — CSP cum `script-src` per haschum SHA-256, sine `'unsafe-inline'`. Circulus "haschum scripti in ipso scripto esse" fractus erat: cortex in quine codicatus signum loco CSP-meta continet, et `buildSource` id in tempore exsecutionis cum meta paginae apertae implet (ita haschum in fasciculo in disco tantum vivit, non in `Q`). Verificatum: fasciculus apertus byte per byte idem est ac `SELF_SOURCE`, et fasciculus post modificationem genitus (secunda generatio) sine violationibus CSP onerat et vicissim quine fidelis est; axe 0 violationes ad 1280×800 et 360×740. Si scriptum manu emendas, haschum in CSP meta iterum computa.
- **11 Octobris 2026** — quine correctum: cortex in pagina codicatus signum `main` non includebat, itaque "deponere" et "fons" fasciculum ab aperto diversum gignebant; nunc fasciculus depositus byte per byte idem est ac apertus (verificatum). Thema clarum, stilus impressionis et compendium `/` addita sunt. Nota: consilium CSP cum hascho scripti fieri non potest, quia scriptum fontem suum codicatum continet (auto-relatio); `'unsafe-inline'` manet.
- **11 Octobris 2026** — contentum paginae (quaestio, notae, colum, categoriae) in unum signum `main` involutum est, itaque axe-core 0 violationes ad 1280×800 et 360×740 reddit; verificatum est colum et "fons (quine)" sine erroribus JS operari.
- Index 340 officiorum hoc circuitu **non est denuo inspectus**: adfirmationes "sine ratione / gratis / sine vestigatione" auctoris sunt et diei in pagina ostensae ("ab auctore inspectum · 16 Iunii 2026 · exolevisse potest"), qui immutatus mansit; recognitio localiter fit per `tools/verifica-servicii.mjs` (vide `servicii-de-verificat.md`). Applicatio numerum versionis non habet.

### 1.2.2 — 2026-10-22
- Nomina circiter 15 introituum catalogi Romanice scriptorum (TROM Maps, Wiktionary, Courts portal aliorumque) nunc in omnes linguas translata sunt.

