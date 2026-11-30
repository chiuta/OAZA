# OAZĂ — hediye onlayn hızmetler

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · [Türkçe](README.tr.md) · **Qırımtatarca** · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

**Versiya:** 2.1.3 · **Soñki yañartma:** 2026 senesi 22 noyabr

**Vaziyet:** muqayyat (2.0.1). Cedvel muharrir tarafından 2026 senesi 16 iyunde teşkerildi ve eskirgen ola bilir; bu közden keçirüv vaqtında hızmetler yañıdan teşkerilmedi.

**Oflayn:** qısmen. Saife ve Diqqat oflayn çalışa; cedveldeki hızmetler haricîdir ve ağ bağlantısını talap etelermi (tek basqanıñızda bağlanıla).

Interfeys tilleri: **Română, English, Français, Italiano, Español, Português (PT), Deutsch, Magyar**

Bir tek HTML dosyasında, (esas şeklinde) hesapsız qullanıla bilgeni içün seçilgen, 54 kategoriyada 340 bedava veb hızmetniñ kataloğı.

**Canlı:** https://chiuta.github.io/OAZA/

![Ekran körüntisi](screenshot.en.png)

## Bu nedir

OAZĂ, trade-free (ticaretsiz) areketiniñ ruhunda bir "başlanğıç saifesi"dir: kategoriyalarğa köre toplanğan haricî asbaplar ve hızmetler (izlev, suni aqıl, haritalar, kod, oquv, musiqi, ilim, serbest yazılım, Romaniya menbaları ve digerleri) cedveli ve sizniñ saylağan izlev motorıñıznı açqan bir izlev satırı. Muharrir cedveli **2026 senesi 16 iyunde** teşkerdi; o **eskirgen ola bilir** ("Sıñırlar ve ihtarlar" bölümine baqıñız).

Dosya tüzetile bilgen bir "quine"dir: saifede deñiştirile bile ve "endir" tuğması deñişikliklerińizle, yine öz-özüne yeterli yañı bir dosya yaratır.

## İmkânlar

- **Diqqat (2.0)**: "🌿 diqqat" tuğması qısqa ve tamamen oflayn bir aqım açar: yol köstergen nefes (alma/tutma/berme; `prefers-reduced-motion` ayarına uyğun animatsiyalı bir daire ile), mesajlı aralıqlar ve **brauzerde yaratılğan muhit sesi** (yağmur, qoñur gürültü, dalğalar; WebAudio, ses dosyaları yoq). 3 azır programma, **özel programmalar** (sırası deñiştirile bilgen nefes/aralıq adımları; en çoq 60 daq.) ve **yerli gündelik** (müddet, keyf 1–5, not; tek cihazda saqlanır, bir basuv ile silinir). Tıbbiy asbap degil.
- 54 kategoriyada 340 hızmet; qısqa añlatma, domen ve etiketli kartlar (`TROM`, `local`, `instabil`, `temp`, ★ tevsiye etilgen); bazı kategoriyalarda ihtar notu bar.
- Cedvelniñ derhal süzülüvi (aksentke duyğusız: "cautare" "Căutare"ni tapa), netice olmağanda mesaj; `/` tuşı imleçni süzgüç yerine alıp barır.
- Avtomatik açıq tema (`prefers-color-scheme: light`) ve basma stili (kartlar 3 sütunda, tam adres ile; satırlar ve tuğmalar gizli).
- 7 izlev motorlı izlev satırı (DuckDuckGo, SearXNG, Brave, Startpage, Mojeek, Marginalia, Wikipedia); izlev yañı sekmede açıla.
- Tüzetüv rejimi: hızmet ekleysiñiz, deñiştiresiñiz, kóçüresiñiz yaki silesiñiz; kategoriya ekleysiñiz, adını deñiştiresiñiz yaki silesiñiz; başlıqnı ve altbaşlıqnı tüzetesiñiz; ham JSON malümatını körip tüzetesiñiz; JSON ithal/ihraç etesiñiz; standart cedvelge qaytasıñız.
- `#d=` parçalı bağlantı ile bölüşüv (cedveliñiz adreske kodlana); açılğanda cedvelniñ muharrirniñ olmağanı aqqında ihtar çıqa ve adresler arıtıla (tek `http`/`https`).
- "Bu dosyanı endir" ve "menba (quine)": dosya, deñişikliklerińiz de dahil, özüni yañıdan qura.
- Saqlanmağan deñişikliklerińiz olsa saifeden çıqqanda ihtar.
- Hızmetlerni devirli teşkerüv içün betik: `tools/verifica-servicii.mjs` (yerlide çalıştırıla; telefonda, Termux'ta: `curl -sL https://raw.githubusercontent.com/chiuta/OAZA/main/tools/verifica-termux.sh | bash`; baqıñız `servicii-de-verificat.md`).

## Qullanıcı rehberi

1. Saifeni açıñız ve kategoriyalarğa baqıñız yaki kartlarnı daraltmaq içün "cedvelni süz" yerine yazıñız.
2. Veb izlevi içün satırnıñ solundan motornı saylañız, terminni yazıñız ve "izle"ge yaki Enter'ge basıñız; saylanğan motor yañı sekmede açıla.
3. Hızmetni yañı sekmede açmaq içün kartqa basıñız. Evel añlatmanı ve kategoriya notunı (reklamalar, sıñırlar, lisenziyalar) oquñız.
4. Cedvelñizni ozelleştirmek içün "✎ bu saifeni tüzet"ke basıñız; soñra kartlardaki ve üst satırdaki tuğmalardan faydalanıñız.
5. Deñişikliklerińizni saqlamaq içün "↧ bu dosyanı endir"ge basıñız ve dosyanı saqlañız; başqasına yollamaq içün "⇗ bağlantı"ğa basıñız (pek büyük cedveller pek uzun bağlantılar çıqara).
6. "↺ sıfırla" standart cedvelge qaytara; "asıl kataloğğa qayt" (üstteki ihtardan) bağlantıdan yüklengen cedvelni çıqara.

## Mahremiyet ve ağ

- Yerli saqlav: `localStorage`, `sessionStorage`, IndexedDB yaki cookie qullanmay; deñişiklikler siz endirgenge qadar tek açıq saifede bulunalar.
- Ağ: saife haricî betik, şrift, resim yaki diger menba yüklemey. Saifeniñ biricik ağ çağırısı, tek saife `http(s)` üzerinden berilgende ve tek yüklengende, başlıqtaki rozettaki "quine teşkerildi" köstergisi içün öz dosyasına (aynı menşe) yapılğan istektir; 6 saniyelik müddet sıñırı bar. Saifedeki `Content-Security-Policy` bağlantılarnı aynı menşe ile sıñırlay.
- Haricî serverler: cedveldeki 340 hızmetniñ (318 başqa domen) ve 7 izlev motorınıñ serverleri. Olarğa **tek kartqa** yaki "izle"ge **basqanıñızda** bağlanıla; saife yollayıcı (referrer) malümatını yollamay (`no-referrer`). İzlev terimi saylanğan motorğa bara; cedveldeki hızmetlerde yapqanlarıñız OAZĂ'nıñ degil, olarnıñ idaresindedir.
- Brauzer izinleri: ehtiç bir izin (yer, kamera, mikrofon) istemey.
- "Telemetriya yoq" iddiası OAZĂ dosyasına ait, haricî hızmetlerge degil.

## Tam nelerni ihtiva ete

OAZĂ hızmet degil, bağlantılar cedvelidir: "hediye" (gifted) ticaretsiz ruhta bedava berilgen demektir. O hiçbir şey saqlamay; başqalar tarafından yürütilgen hızmetlerni toplay ve tasvir ete. Kodtan sayılğanı kibi: **54 kategoriyada 340 hızmet**, 318 başqa domen, ★ ile işaretlengeni 44, etiketler `trom` (6), `local` (8), `instabil` (7), `temp` (1).

Kategoriyalar (kategoriya başına hızmet): Căutare (8), Inteligență artificială (7), Hărți, vreme & navigare (8), Traducere & limbă (7), Fișiere & transfer (5), Documente, notițe & pastebin (6), Cod & dezvoltare (8), Date & diagrame (6), Imagine, PDF & design (8), Imagini libere & media CC (6), Comunicare (4), Video liber (3), Audio & unelte (5), Muzică & radio liber (7), Jocuri libere (6), Știință, matematică & cer (6), Cărți & lectură liberă (6), Știință & academic deschis (6), Învățare & referință (5), Confidențialitate & securitate (6), Frontend-uri private (4), Scriere & cuvinte (7), Cultură, artă & domeniu public (6), Date deschise & statistici (6), Playground-uri de cod (6), Focus & timp (6), Educație deschisă (OER) (6), România: instituții & date publice (6), România: biblioteci digitale (6), România: presă liberă (6), Cer, sateliți & UAP (8), Software liber & Linux (7), Scriitori RO: limbă & dicționare (5), Hărți meteo & seismologie RO (6), Radio & TV publice RO (6), Muzee & patrimoniu RO (6), Hărți istorice (6), Benzi desenate & SF (6), Radiouri tematice (7), Muzică clasică liberă (6), Film în domeniu public (6), Hărți meteo marine (6), Jocuri de logică (6), Fonturi libere (6), Programe libere esențiale (10), Distribuții Linux (8), Libertate digitală & licențe (8), Cloud personal & self-hosting (8), Căutare liberă & metacăutare (7), Android liber & degooglizat (6), Unelte pentru muzicieni (6), Hărți stelare & atlas ceresc (6), Sănătate & prim-ajutor (6), Utilitare & viteză (6).

Kimler içün: hesapsız ve mümkün olğanca reklamasız, izlemesiz veb asbaplarını isteğen er kes içün; vurğu romence qullanıcılarğa qoyulğan (Romaniya müesseseleri, rqamlı kitaphaneler, matbuat, devlet radiosı ve televideniyesi, müzeyler, ava raylığı). Cedvelge kirsetüv tevsiye degil (aşağıya baqıñız). Aynı añlatma ilovede "OAZĂ nedir ve neni ihtiva ete?" başlığı altında bar.

## Sıñırlar ve ihtarlar

- **Üçünci taraf hızmetleri.** Cedveldeki hızmetler muharrirge ait degil ve onıñ ile bağı yoq (TROM etiketli olğanlardan maada). Cedvelge kirsetüv tevsiye degil. Olar hesap talap etebilir, reklama köstere bilir, pullu planlar qoşa bilir, şartlarını deñiştire bilir yaki er vaqıt yoq ola bilir.
- **Avtomatik teşkerilmegen iddialar.** "hesapsız", "bedava", "açıq kod", "izleme yoq" kibi etiketler teşkerüv tarihi (2026 senesi 16 iyun) itibarınen muharrirniñ bilgisini yaki hızmetlerniñ öz beyanlarını aks ete; kafalet degil. `servicii-de-verificat.md` qolnen yañıdan teşkerilmesi kerek olğan hızmetler cedvelini ve devirli usulnı ihtiva ete.
- **Mahremiyet.** Amme hızmetlerge (dosya aktarıv, notlar, çağırılar, taramalar) hassas malümat yollamañız. Farside üzerinden çalışqan ön yüzler üçünci taraflar yürüten amme nusqalarına yönelte ve çoqunlıqta mevcut degil.
- **Müellif aqqı.** "Amme malı" statusı memleketten memleketke farqlı; resimler, musiqi ve şriftlerniñ lisenziyaları hızmetten hızmetke başqa. Yañıdan qullanmazdan evel lisenziyanı teşkeriñiz.
- **Sağlıq ve emniyet.** Tıbbiy menbalar umumiy malümattır ve tıbbiy müracaatnıñ yerini tutmay; ekstren alda 112'ni çağırıñız. Ava raylığı/deñiz haritaları seyir yaki emniyet içün biricik menba degil.
- **Bölüşilgen cedveller.** `#d=` bağlantısı başqa biriniñ yapqan cedvelini köstere bilir; adresler `http`/`https` ile sıñırlana, amma tanımağan hızmetni açmazdan evel maqsatnı teşkeriñiz.

## Yerlide / oflayn çalıştırmaq

`index.html` dosyasını endiriñiz ve brauzerde açıñız. Katalog, süzüv ve tüzetüv internetsiz çalışa; cedveldeki hızmetler ve izlev motorları bağlantı talap ete. "Quine teşkerildi" köstergisi tek dosya `http(s)` üzerinden berilgende körüne.

## Lisenziya

MIT — LICENSE dosyasına baqıñız.

## Muharrir

Alexio — Alexandru-Ionuț Chiuță, bağlantı: alexio@trom.tf

## İngilizce hulasa

OAZĂ, esas qullanıvı hesap talap etmegeni içün seçilgen 54 kategoriyada 340 bedava veb hızmetniñ romence bir tek dosyalı kataloğıdır; ayrıca saylağan motorıñıznı açqan izlev satırı bar. O tüzetile bile ve öz-özüni çoğalta ("quine"): endirüv deñişikliklerińizle yañı müstaqil dosya yaratır. Saifeniñ özünde telemetriya yoq, brauzer saqlavını qullanmay ve haricî menba yüklemey; haricî saytlarğa tek basqanıñızda bağlanıla. Üçünci taraf hızmetleriniñ añlatmaları muharrir tarafından 2026 senesi 16 iyunde teşkerildi ve eskirgen ola bilir; baqıñız `servicii-de-verificat.md` ve `tools/verifica-servicii.mjs`.

## Tarih / Deñişiklikler jurnalı


### 2.0.1 — 2026-10-27

Tek metin: OAZĂ'nıñ neni ihtiva etkeniniñ ve kimler içün olğanınıñ açıq tasviri (ilovede ve bu README'de), Vaziyet / Oflayn satırları. Baqıñız CHANGELOG.md.
### 1.2.6 — 2026-10-22

fff-kit 1.1.4: tuvunuv maqsatları ve eñ kiçik metin ölçüsi.

- 1.2.5 — 2026-10-22: Oflayn: aqiqiy service worker, veb manifesti ve işaretçikler (qurula bile, oflayn qayta başlana); şeffaflıq tasvirleyicisi endi service worker'nı bildire.
- 1.2.4 — 2026-10-22: fff-kit 1.1.2: PBKDF2 600 000 tekrarlav, clickjacking'ge qarşı qorçalav
- 1.2.3 — 2026-10-22: 13 yerli alert()/confirm()/prompt() çağırısınıñ areketi (silüv, kategoriyanıñ adını deñiştirüv ve qoşuv, sıfırlav, bağlantı kopiyalav yedegi, yaramaz ithal) saife içindeki diyalog pencerelerinen ve bildirimlernen deñiştirildi (evelden tercime etilgen); mobilde metin ≥ 12 px; daha büyük altbilgi maqsadı.

- 1.1.0 — 2026-10-14: Yedek ve malümat etiketlemesi (fff-kit).

- 1.0.0 — 2026-10-12: versiya ve soñki yañartma tarihi ilovede kösterile
- **2026 senesi 11 oktâbr** (7-nci devir) — `script-src` içün SHA-256 hash'li, `'unsafe-inline'`siz CSP. "Betiktiñ hash'i betiktiñ özündedir" devri bozuldı: quine'de kodlanğan qabuq CSP meta'sınıñ yerinde bir işaretçi ihtiva ete ve `buildSource` onı çalışuv vaqtında açıq saifeniñ meta'sı ile toldura (boylece hash tek diskteki dosyada bulunır, `Q` içinde degil). Teşkerildi: açıq dosya `SELF_SOURCE` ile bayt-bayt aynıdır ve deñişiklikten soñ yaratılğan dosya (ekinci nesil) CSP bozuvlarsız yüklene ve o da sadıq quine'dir; axe 1280×800 ve 360×740'ta 0 bozuv. Betikni qolnen tüzetseñiz, CSP meta'sındaki hash'ni yañıdan esaplañız.
- **2026 senesi 11 oktâbr** — quine tüzetildi: saifede kodlanğan qabuqta `main` landmark yoq edi, şuña körä "endir" ve "menba" açıq dosyadan farqlı dosya yaratalar edi; endi endirilgen dosya açıq dosya ile bayt-bayt aynıdır (teşkerildi). Açıq tema, basma stili ve `/` qısqa yolı qoşuldı. Not: betik öz kodlanğan menbasını ihtiva etkeni içün (öz-müracaat) betik-hash'li CSP siyaseti mümkün degil; `'unsafe-inline'` qala.
- **2026 senesi 11 oktâbr** — saife mündericesi (izlev, notlar, süzgüç, kategoriyalar) bir tek `main` landmark'ına sarıldı, şuña körä axe-core 1280×800 ve 360×740'ta 0 bozuv bere; süzgüçniñ ve "menba (quine)"niñ JS hatasız çalışqanı teşkerildi.
- 340 hızmetlik cedvel bu devirde **yañıdan teşkerilmedi**: "hesapsız / bedava / izleme yoq" iddiaları muharrirge ve saifede köstergen tarihke ("muharrir tarafından teşkerildi · 2026 senesi 16 iyun · eskirgen ola bilir") aittir ve bu tarih deñişmedi; yañıdan teşkerüv yerlide `tools/verifica-servicii.mjs` ile yapıla (baqıñız `servicii-de-verificat.md`). İlovede versiya numerası yoq.

### 1.2.2 — 2026-10-22
- Romence katalog kirişlerinden takriben 15'iniñ adları (TROM Maps, Wiktionary, Courts portal ve digerleri) endi bütün tillerde tercime etilgen.

