# OAZĂ — hediye çevrimiçi hizmetler

[English](README.md) · [Română](README.ro.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Español](README.es.md) · [Português](README.pt.md) · [Deutsch](README.de.md) · [Magyar](README.hu.md) · [Українська](README.uk.md) · [Romani čhib](README.rmy.md) · **Türkçe** · [Qırımtatarca](README.crh.md) · [Русский](README.ru.md) · [Српски](README.sr.md) · [Slovenčina](README.sk.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Ελληνικά](README.el.md) · [ייִדיש](README.yi.md) · [Čeština](README.cs.md) · [Polski](README.pl.md) · [Հայերեն](README.hy.md) · [Русиньскый язык](README.rue.md) · [Shqip](README.sq.md) · [Македонски](README.mk.md) · [Esperanto](README.eo.md) · [Latina](README.la.md)

**Sürüm:** 2.1.3 · **Son güncelleme:** 22 Kasım 2026

**Durum:** kararlı (2.0.1). Liste yazar tarafından 16 Haziran 2026 tarihinde denetlendi ve güncelliğini yitirmiş olabilir; bu gözden geçirme sırasında hizmetler yeniden denetlenmedi.

**Çevrimdışı:** kısmen. Sayfa ve Odak çevrimdışı çalışır; listelenen hizmetler harici olduğundan ağ bağlantısı gerektirir (yalnızca tıkladığınızda bağlanılır).

Arayüz dilleri: **Română, English, Français, Italiano, Español, Português (PT), Deutsch, Magyar**

Tek bir HTML dosyasında, (temel biçimleriyle) hesap olmadan kullanılabildikleri için seçilmiş, 54 kategoride 340 ücretsiz web hizmetinden oluşan bir katalog.

**Canlı:** https://chiuta.github.io/OAZA/

![Ekran görüntüsü](screenshot.en.png)

## Nedir

OAZĂ, ticaretten arınmış (trade-free) hareketin ruhuna uygun bir "başlangıç sayfasıdır": kategorilere göre gruplanmış harici araçların ve hizmetlerin (arama, yapay zekâ, haritalar, kod, okuma, müzik, bilim, özgür yazılım, Romanya kaynakları ve diğerleri) bir listesi ile seçtiğiniz arama motorunu açan bir arama çubuğundan oluşur. Yazar listeyi **16 Haziran 2026** tarihinde denetledi; liste **güncelliğini yitirmiş olabilir** ("Sınırlar ve uyarılar" bölümüne bakın).

Dosya, düzenlenebilir bir "quine"dir: sayfa içinde değiştirilebilir ve "indir" düğmesi, yaptığınız değişiklikleri içeren, yine kendi kendine yeten yeni bir dosya üretir.

## Özellikler

- **Odak (2.0)**: "🌿 odak" düğmesi, kısa ve tamamen çevrimdışı bir akış açar: yönlendirmeli nefes (alma/tutma/verme; `prefers-reduced-motion` ayarına uyan animasyonlu bir daire ile), mesajlı molalar ve **tarayıcıda üretilen ortam sesi** (yağmur, kahverengi gürültü, dalgalar; WebAudio, ses dosyası yok). 3 hazır program, **özel programlar** (sırası değiştirilebilir nefes/mola adımları; en çok 60 dk) ve **yerel günlük** (süre, ruh hali 1–5, not; yalnızca cihazda saklanır, tek tıkla silinebilir). Tıbbi bir araç değildir.
- 54 kategoride 340 hizmet; kısa açıklama, alan adı ve etiketler içeren kartlar (`TROM`, `local`, `instabil`, `temp`, ★ önerilen); bazı kategorilerde uyarı notu bulunur.
- Listenin anlık süzülmesi (aksan duyarsız: "cautare", "Căutare"yi bulur), sonuç olmadığında bir mesaj gösterilir; `/` tuşu imleci süzgeç alanına taşır.
- Otomatik açık tema (`prefers-color-scheme: light`) ve yazdırma stili (kartlar 3 sütunda, tam adresle; çubuklar ve düğmeler gizli).
- 7 arama motorlu arama çubuğu (DuckDuckGo, SearXNG, Brave, Startpage, Mojeek, Marginalia, Wikipedia); arama yeni bir sekmede açılır.
- Düzenleme kipi: hizmet ekler, değiştirir, taşır veya silersiniz; kategori ekler, yeniden adlandırır veya silersiniz; başlığı ve alt başlığı düzenlersiniz; ham JSON verisini görür ve düzenlersiniz; JSON içe/dışa aktarırsınız; varsayılan listeye sıfırlarsınız.
- `#d=` parçalı bir bağlantı ile paylaşım (listeniz adrese kodlanır); açılışta listenin yazara ait olmadığına dair bir uyarı görünür ve adresler temizlenir (yalnızca `http`/`https`).
- "Bu dosyayı indir" ve "kaynak (quine)": dosya, değişiklikleriniz dahil kendini yeniden oluşturur.
- Kaydedilmemiş değişiklikleriniz varsa sayfadan ayrılırken uyarı.
- Hizmetleri düzenli aralıklarla doğrulamak için bir betik: `tools/verifica-servicii.mjs` (yerelde çalıştırılır; telefonda, Termux'ta: `curl -sL https://raw.githubusercontent.com/chiuta/OAZA/main/tools/verifica-termux.sh | bash`; bkz. `servicii-de-verificat.md`).

## Kullanım kılavuzu

1. Sayfayı açın ve kategorilere göz atın ya da kartları daraltmak için "listeyi süz" alanına yazın.
2. Web araması için çubuğun solundan motoru seçin, terimi yazın ve "ara"ya ya da Enter'a basın; seçilen motor yeni bir sekmede açılır.
3. Hizmeti yeni bir sekmede açmak için bir karta tıklayın. Önce açıklamayı ve kategori notunu (reklamlar, sınırlar, lisanslar) okuyun.
4. Listenizi özelleştirmek için "✎ bu sayfayı düzenle"ye basın; ardından kartlardaki ve üst çubuktaki düğmeleri kullanın.
5. Değişikliklerinizi saklamak için "↧ bu dosyayı indir"e basın ve dosyayı kaydedin; bir başkasına göndermek için "⇗ bağlantı"ya basın (çok büyük listeler çok uzun bağlantılar üretir).
6. "↺ sıfırla" varsayılan listeye döner; "özgün kataloğa dön" (üstteki uyarıdan) bir bağlantıdan yüklenen listeyi kaldırır.

## Gizlilik ve ağ

- Yerel depolama: `localStorage`, `sessionStorage`, IndexedDB veya çerez kullanmaz; değişiklikler siz indirene kadar yalnızca açık sayfada bulunur.
- Ağ: sayfa harici betik, yazı tipi, görsel veya başka kaynak yüklemez. Sayfanın tek ağ çağrısı, yalnızca sayfa `http(s)` üzerinden sunulduğunda ve yalnızca yükleme sırasında, üst bilgideki rozetteki "quine doğrulandı" göstergesi için kendi dosyasına (aynı köken) yapılan bir istektir; 6 saniyelik bir zaman aşımı vardır. Sayfadaki bir `Content-Security-Policy` bağlantıları aynı kökenle sınırlar.
- Harici sunucular: listelenen 340 hizmetin (318 farklı alan adı) ve 7 arama motorunun sunucuları. Onlara **yalnızca bir karta** ya da "ara"ya **tıkladığınızda** bağlanılır; sayfa yönlendiren (referrer) bilgisi göndermez (`no-referrer`). Arama terimi seçilen motora ulaşır; listelenen hizmetlerde yaptıklarınız OAZĂ'nın değil, o hizmetlerin yönetimindedir.
- Tarayıcı izinleri: hiçbir izin (konum, kamera, mikrofon) istemez.
- "Telemetri yok" iddiası OAZĂ dosyası için geçerlidir, harici hizmetler için değil.

## Tam olarak ne içerir

OAZĂ bir hizmet değil, bir bağlantı listesidir: "hediye" (gifted), ticaretten arınmış ruhla ücretsiz sunulan anlamına gelir. Hiçbir şey barındırmaz; başkalarının işlettiği hizmetleri gruplar ve tanımlar. Koddan sayıldığı üzere: **54 kategoride 340 hizmet**, 318 farklı alan adı, ★ ile işaretli 44, etiketler `trom` (6), `local` (8), `instabil` (7), `temp` (1).

Kategoriler (kategori başına hizmet): Căutare (8), Inteligență artificială (7), Hărți, vreme & navigare (8), Traducere & limbă (7), Fișiere & transfer (5), Documente, notițe & pastebin (6), Cod & dezvoltare (8), Date & diagrame (6), Imagine, PDF & design (8), Imagini libere & media CC (6), Comunicare (4), Video liber (3), Audio & unelte (5), Muzică & radio liber (7), Jocuri libere (6), Știință, matematică & cer (6), Cărți & lectură liberă (6), Știință & academic deschis (6), Învățare & referință (5), Confidențialitate & securitate (6), Frontend-uri private (4), Scriere & cuvinte (7), Cultură, artă & domeniu public (6), Date deschise & statistici (6), Playground-uri de cod (6), Focus & timp (6), Educație deschisă (OER) (6), România: instituții & date publice (6), România: biblioteci digitale (6), România: presă liberă (6), Cer, sateliți & UAP (8), Software liber & Linux (7), Scriitori RO: limbă & dicționare (5), Hărți meteo & seismologie RO (6), Radio & TV publice RO (6), Muzee & patrimoniu RO (6), Hărți istorice (6), Benzi desenate & SF (6), Radiouri tematice (7), Muzică clasică liberă (6), Film în domeniu public (6), Hărți meteo marine (6), Jocuri de logică (6), Fonturi libere (6), Programe libere esențiale (10), Distribuții Linux (8), Libertate digitală & licențe (8), Cloud personal & self-hosting (8), Căutare liberă & metacăutare (7), Android liber & degooglizat (6), Unelte pentru muzicieni (6), Hărți stelare & atlas ceresc (6), Sănătate & prim-ajutor (6), Utilitare & viteză (6).

Kimler için: hesap olmadan ve mümkün olduğunca reklamsız, izlemesiz web araçları isteyen herkes için; vurgu Romence kullanıcılardadır (Romanya kurumları, dijital kütüphaneler, basın, kamu radyo ve televizyonu, müzeler, hava durumu). Listelemek bir tavsiye değildir (aşağıya bakın). Aynı açıklama uygulamada, "OAZĂ nedir ve ne içerir?" başlığı altında yer alır.

## Sınırlar ve uyarılar

- **Üçüncü taraf hizmetler.** Listelenen hizmetler yazara ait değildir ve onunla bir bağlantıları yoktur (TROM etiketli olanlar hariç). Listelemek bir tavsiye değildir. Hesap isteyebilirler, reklam gösterebilirler, ücretli planlar ekleyebilirler, koşullarını değiştirebilirler veya her an ortadan kalkabilirler.
- **Otomatik olarak doğrulanmayan iddialar.** "hesapsız", "ücretsiz", "açık kaynak", "izleme yok" gibi etiketler, doğrulama tarihi (16 Haziran 2026) itibarıyla yazarın bilgisini veya hizmetlerin kendi beyanlarını yansıtır; garanti değildir. `servicii-de-verificat.md`, elle yeniden denetlenmesi gereken hizmetlerin listesini ve düzenli bir yöntemi içerir.
- **Gizlilik.** Herkese açık hizmetlere (dosya aktarımı, notlar, aramalar, tarama) hassas veri göndermeyin. Farside üzerinden çalışan ön yüzler, üçüncü tarafların işlettiği herkese açık örneklere yönlendirir ve çoğu zaman erişilemez.
- **Telif hakkı.** "Kamu malı" statüsü ülkeden ülkeye değişir; görsellerin, müziğin ve yazı tiplerinin lisansları hizmetten hizmete farklıdır. Yeniden kullanmadan önce lisansı denetleyin.
- **Sağlık ve güvenlik.** Tıbbi kaynaklar genel bilgidir ve bir tıbbi muayenenin yerini tutmaz; acil durumda 112'yi arayın. Hava durumu/deniz haritaları, seyir veya güvenlik için tek kaynak değildir.
- **Paylaşılan listeler.** Bir `#d=` bağlantısı başka biri tarafından hazırlanmış bir listeyi gösterebilir; adresler `http`/`https` ile sınırlanır, ancak bilinmeyen bir hizmeti açmadan önce hedefi denetleyin.

## Yerelde / çevrimdışı çalıştırma

`index.html` dosyasını indirin ve bir tarayıcıda açın. Katalog, süzme ve düzenleme internet olmadan çalışır; listelenen hizmetler ve arama motorları bağlantı gerektirir. "Quine doğrulandı" göstergesi yalnızca dosya `http(s)` üzerinden sunulduğunda görünür.

## Lisans

MIT — LICENSE dosyasına bakın.

## Yazar

Alexio — Alexandru-Ionuț Chiuță, iletişim: alexio@trom.tf

## İngilizce özet

OAZĂ, temel kullanımları hesap gerektirmediği için seçilmiş, 54 kategoride 340 ücretsiz web hizmetinden oluşan, Romence dilinde tek dosyalık bir katalogdur; ayrıca seçtiğiniz motoru açan bir arama çubuğu içerir. Düzenlenebilir ve kendini yeniden üreten ("quine") bir yapıdadır: indirme, değişikliklerinizle yeni bir bağımsız dosya üretir. Sayfanın kendisinde telemetri yoktur, tarayıcı depolaması kullanmaz ve harici kaynak yüklemez; harici sitelere yalnızca tıkladığınızda bağlanılır. Üçüncü taraf hizmetlerin açıklamaları yazar tarafından 16 Haziran 2026 tarihinde denetlendi ve güncelliğini yitirmiş olabilir; bkz. `servicii-de-verificat.md` ve `tools/verifica-servicii.mjs`.

## Geçmiş / Değişiklik günlüğü


### 2.0.1 — 2026-10-27

Yalnızca metin: OAZĂ'nın neleri içerdiğinin ve kimler için olduğunun açık tanımı (uygulamada ve bu README'de), Durum / Çevrimdışı satırları. Bkz. CHANGELOG.md.
### 1.2.6 — 2026-10-22

fff-kit 1.1.4: dokunma hedefleri ve en küçük metin boyutu.

- 1.2.5 — 2026-10-22: Çevrimdışı: gerçek service worker, web manifestosu ve simgeler (kurulabilir, çevrimdışı yeniden başlar); şeffaflık tanımlayıcısı artık service worker'ı bildirir.
- 1.2.4 — 2026-10-22: fff-kit 1.1.2: PBKDF2 600.000 yineleme, clickjacking koruması
- 1.2.3 — 2026-10-22: 13 yerel alert()/confirm()/prompt() çağrısının tamamı (silme, kategori yeniden adlandırma ve ekleme, sıfırlama, bağlantı kopyalama yedeği, geçersiz içe aktarma) sayfa içi iletişim kutuları ve bildirimlerle değiştirildi (zaten çevrilmiş); mobilde metin ≥ 12 px; daha büyük alt bilgi hedefi.

- 1.1.0 — 2026-10-14: Yedekleme ve veri etiketleme (fff-kit).

- 1.0.0 — 2026-10-12: sürüm ve son güncelleme tarihi uygulamada gösterilir
- **11 Ekim 2026** (7. tur) — `script-src` için SHA-256 özetli, `'unsafe-inline'` içermeyen CSP. "Betiğin özeti betiğin kendisindedir" döngüsü kırıldı: quine'de kodlanmış kabuk, CSP meta'sının yerinde bir işaretçi içerir ve `buildSource` bunu çalışma anında açık sayfanın meta'sıyla doldurur (böylece özet yalnızca diskteki dosyada bulunur, `Q` içinde değil). Doğrulandı: açık dosya `SELF_SOURCE` ile bayt bayt aynıdır ve bir değişiklikten sonra üretilen dosya (ikinci nesil) CSP ihlali olmadan yüklenir ve o da sadık bir quine'dir; axe 1280×800 ve 360×740'ta 0 ihlal. Betiği elle düzenlerseniz CSP meta'sındaki özeti yeniden hesaplayın.
- **11 Ekim 2026** — quine düzeltildi: sayfada kodlanmış kabuk `main` landmark'ını içermiyordu, bu yüzden "indir" ve "kaynak" açık dosyadan farklı bir dosya üretiyordu; artık indirilen dosya açık dosyayla bayt bayt aynıdır (doğrulandı). Açık tema, yazdırma stili ve `/` kısayolu eklendi. Not: betik kendi kodlanmış kaynağını içerdiğinden (öz-gönderim) betik özetli bir CSP ilkesi mümkün değildir; `'unsafe-inline'` kalır.
- **11 Ekim 2026** — sayfa içeriği (arama, notlar, süzgeç, kategoriler) tek bir `main` landmark'ına sarıldı, böylece axe-core 1280×800 ve 360×740'ta 0 ihlal verir; süzgecin ve "kaynak (quine)"in JS hatası olmadan çalıştığı doğrulandı.
- 340 hizmetlik liste bu turda **yeniden doğrulanmadı**: "hesapsız / ücretsiz / izleme yok" iddiaları yazara ve sayfada gösterilen tarihe ("yazar tarafından doğrulandı · 16 Haziran 2026 · güncelliğini yitirmiş olabilir") aittir ve bu tarih değişmeden kaldı; yeniden doğrulama yerelde `tools/verifica-servicii.mjs` ile yapılır (bkz. `servicii-de-verificat.md`). Uygulamanın sürüm numarası yoktur.

### 1.2.2 — 2026-10-22
- Romence katalog girdilerinden yaklaşık 15'inin adı (TROM Maps, Wiktionary, Courts portal ve diğerleri) artık tüm dillerde çevrildi.

