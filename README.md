# Carbon X-Ray Ultimate

![Minecraft](https://img.shields.io/badge/Minecraft-1.20.x%20--%2026.4+-22c55e?style=flat-square&logo=minecraft)
![Pack Format](https://img.shields.io/badge/Pack%20Format-65.0%20--%20200.255-0ea5e9?style=flat-square)
![Python Generator](https://img.shields.io/badge/Generator-Pure%20Python%203%20(Zero%20Deps)-facc15?style=flat-square&logo=python)
![License](https://img.shields.io/badge/License-MIT-a855f7?style=flat-square)
![AI-Assisted](https://img.shields.io/badge/Development-AI--Assisted%20Engineering-00f5ff?style=flat-square)

## 📥 Tek Tıkla Doğrudan İndir (Hazır `.zip` Paketleri)

> **Python kurmanıza veya herhangi bir `.py` dosyası çalıştırmanıza gerek yoktur!**  
> Aşağıdaki `.zip` paketini indirip **ZIP'ten çıkarmadan** doğrudan `%appdata%\.minecraft\resourcepacks` klasörüne atmanız yeterlidir *(aynı dosyalar bu reponun ana sayfasında da doğrudan yer alır)*:

[![Carbon X-Ray Ultimate İndir](https://img.shields.io/badge/⬇%20Carbon--XRay--Ultimate.zip-68%20KB-00b894?style=for-the-badge)](https://github.com/Tunaergun/carbon-xray-ultimate/releases/download/v1.0.0/Carbon-XRay-Ultimate.zip)
[![Carbon Fullbright Addon İndir](https://img.shields.io/badge/⬇%20Carbon--Fullbright--Addon.zip-5%20KB-f39c12?style=for-the-badge)](https://github.com/Tunaergun/carbon-xray-ultimate/releases/download/v1.0.0/Carbon-Fullbright-Addon.zip)

---

**Minecraft Java Edition (1.20.x – 1.21.x – 26.4+)** ile uyumlu, **3B neon tel-kafes çerçeveli**, **kendinden aydınlatmalı (`light_emission: 15`)** ve **envanter simgelerini bozmayan** açık kaynaklı X-Ray kaynak paketi + sıfır bağımlılıklı saf Python üreticisi.

> **Eşlik Eden Admin & Radar Modu:** Tek tuşla **`[X]`** X-Ray açıp kapatmak, yeraltı sandıklarını `smartCull` engelinden kurtarıp duvar arkasından görmek ve **oyun içinden canlı maden filtresi** kullanmak için ayrı repomuzdaki modla birlikte kullanabilirsiniz:  
> **[Tunaergun/carbon-admin-mod](https://github.com/Tunaergun/carbon-admin-mod)**

---

## Paket İçeriği (Ana Dizin & Releases)

Hazır `.zip` paketleri doğrudan bu reponun **ana dizininde** ve [Releases](https://github.com/Tunaergun/carbon-xray-ultimate/releases/tag/v1.0.0) sayfasında kullanıma hazırdır. *(Geliştirici betikleri `scripts/` klasöründedir; kurulum için gerekli değildir.)*

1. **`Carbon-XRay-Ultimate.zip`** *(Ana Paket — 206 dosya)*
   - **61 doğal arazi bloğu** (taş, kayrak taşı/deepslate, tüf, toprak, kum, çakıl, netherrack, bazalt, end taşı, sculk vb.) **yalnızca dünyada** gizlenir; **envanterde, sandıklarda ve elinizde %100 normal görünür.**
   - **41 değerli maden ve hedef blok** (Elmas, Zümrüt, Antik Kalıntı/Ancient Debris, Altın, Demir, Kızıltaş, Lapis, Bakır, Kuvars, Kömür, Ametist, Şüpheli Kum/Çakıl, Spawner, Fıçı, Kitaplık, Sculk Katalizörü, Obsidyen) **3B renk kodlu neon çerçeve** ve **`light_emission: 15`** (karanlıkta tam parlaklık) ile öne çıkarılır.
   - **8 özel tel-kafes bloğu:** Katman kayası (`bedrock`) ve gümüşbalığı tuzaklı bloklar (`infested_*`) içi boş çerçeve olarak görünür; arkasındaki madenleri kapatmaz ama tuzakları ve dünya tabanını belli eder.
   - **Tehlike ve Yapı Koruması:** Lav, su, magma bloğu, tozlaşmış kar, sarkıtlar, örümcek ağları ile Mineshaft, Stronghold, Trial Chamber, Ancient City, Bastion ve Fortress yapı blokları görünür bırakılmıştır.
2. **`Carbon-Fullbright-Addon.zip`** *(Opsiyonel Tam Aydınlatma Eklentisi)*
   - Mağara boşluklarının, yapı koridorlarının ve su altının da Gece Görüşü iksiri olmadan gündüz gibi aydınlanmasını sağlar. *(Harici shader paketleri açıksa kapalı tutun.)*

---

## Hızlı Kurulum

1. Klavyeden **`Win + R`** tuşlarına basıp **`%appdata%\.minecraft\resourcepacks`** klasörünü açın.
2. **`Carbon-XRay-Ultimate.zip`** (ve isterseniz **`Carbon-Fullbright-Addon.zip`**) dosyasını **ZIP'ten çıkarmadan** doğrudan `resourcepacks` klasörüne kopyalayın.
3. Oyun içinde **Seçenekler → Kaynak Paketleri** menüsünden paketi sağ tarafa (**Seçili**) aktarın ve en üstte tutun.

### Önemli Görüntü Ayarları (Vanilla & Sodium)
- **Vanilla Minecraft:** Yumuşak Aydınlatma (`Smooth Lighting`): `KAPALI`, Parlaklık: `Parlak (%100)`.
- **Sodium Kullanıyorsanız:** **Performans → Use Block Face Culling (`Blok Yüzeyi Ayıklama`): `KAPALI (OFF)`**, **Smooth Lighting: `KAPALI (OFF)`**.

Detaylı ayarlar ve özelleştirme rehberi için **[KURULUM_VE_AYARLAR.md](./KURULUM_VE_AYARLAR.md)** dosyasına göz atabilirsiniz.

---

## 3B Neon Renk Kodları

| Renk | Maden / Blok Grubu |
| :--- | :--- |
| **Camgöbeği (`#00F5FF`)** | Elmas Cevheri, Kayrak Elmas, Elmas Bloğu |
| **Zümrüt Yeşili (`#00FF66`)** | Zümrüt Cevheri, Kayrak Zümrüt, Zümrüt Bloğu |
| **Neon Macenta (`#FF00CC`)** | Antik Kalıntı (*Ancient Debris*), Netherite Bloğu |
| **Altın Sarısı (`#FFD700`)** | Altın Cevherleri, Yaldızlı Karataş, Ham Altın, Fıçı, Kitaplık |
| **Gümüş-Kayısı (`#FFB07C`)** | Demir Cevherleri, Ham Demir Damar Bloğu, Demir Bloğu |
| **Lazer Kırmızısı (`#FF2020`)** | Kızıltaş Cevherleri, Kızıltaş Bloğu |
| **Elektrik Mavisi (`#2E6BFF`)** | Lapis Lazuli Cevherleri, Lapis Bloğu |
| **Canlı Turuncu (`#FF7722`)** | Bakır Cevherleri, Ham Bakır Damar Bloğu |
| **Buz Beyazı (`#F0F8FF`)** | Nether Kuvarsı Cevheri |
| **Çelik Grisi (`#9AA8B8`)** | Kömür Cevherleri, Kömür Bloğu |
| **Mor / Pembe (`#B84DFF` / `#F066FF`)** | Ametist Bloğu / Tomurcuklanan Ametist |
| **Turkuaz (`#00E5A3`)** | Şüpheli Kum/Çakıl (Arkeoloji), Sculk Katalizörü |
| **Uyarı Sarısı (`#FFEE00`)** | Canavar Çağırıcı (*Monster Spawner*) |
| **Kırmızı-Pembe Kafes (`#FF3366`)** | Gümüşbalığı Tuzaklı Bloklar (*Infested Blocks*) |

---

## Teknik Mimari & Kaynaktan Üretim (`scripts/`)

Bu paket elle çizilmiş PNG dosyaları yerine tamamen **kodla (prosedürel olarak)** üretilir; sıfır harici kütüphane (`PIL`/`Pillow` dahi gerekmez!) kullanan saf Python 3 standart kütüphanesiyle çalışır:

- **Sadece `blockstates` Yönlendirmesi:** Arazi bloklarının görünmez modeli yalnızca `blockstates/` katmanından bağlanır; bu sayede `models/item/` ve elinizdeki/envanterinizdeki eşya simgeleri bozulmaz.
- **Z-Fighting & Face-Cull Önleyici 3B Geometri:** Değerli madenler 12 çubuklu, mikro içe çekilmiş 3B tel-kafes model elemanlarıyla oluşturulur; komşu bloklar yüzünden silinmez ve titreşim (Z-fighting) yapmaz.
- **Ham RGBA PNG Üreticisi:** `scripts/build_xray_pack.py`, `zlib` + `CRC32` kullanarak `16×16` şeffaf/neon çerçeve dokularını ve paket ikonunu doğrudan bayt düzeyinde yazar.
- **Minecraft 26.4 `pack.mcmeta` Uyumu:** Yeni nesil format aralığı (`"min_format": [65, 0], "max_format": [200, 255]`) ile uyumludur.
- **Otomatik Yapı Doğrulayıcı (`scripts/verify_packs.py`):** Üretilen ZIP'lerdeki tüm JSON referanslarını, PNG CRC sağlama toplamlarını ve 3B model geometrilerini kontrol eder.

### Kendiniz Üretmek ve Özelleştirmek İçin *(Yalnızca Geliştiriciler)*

```powershell
python scripts/build_xray_pack.py
python scripts/verify_packs.py
```

İstemediğiniz madenleri çıkarmak veya yeni bloklar eklemek için `scripts/build_xray_pack.py` içindeki `HIGHLIGHTED_CUBE_ALL` veya `HIDDEN_TERRAIN_GROUPS` listelerini düzenleyip yukarıdaki komutları çalıştırmanız yeterlidir.

---

## Yapay Zeka Destekli Geliştirme (AI-Assisted Engineering)

Bu kaynak paketi ve prosedürel üretim araçları, **açık ve şeffaf bir şekilde yapay zeka destekli mühendislik (AI-assisted engineering)** süreciyle tasarlanıp geliştirilmiştir.

İnsan yönlendirmesi ve yapay zeka iş birliğiyle:
- Hiçbir harici kütüphaneye bağımlı olmayan **saf Python 3 RGBA PNG / JSON / ZIP üretim hattı** (`scripts/build_xray_pack.py`),
- Envanter simgelerini koruyan **blockstate-yalıtımlı arazi gizleme mimarisi**,
- Komşu yüzey ayıklamasından etkilenmeyen **12-bar 3B neon tel-kafes geometrisi** ve `light_emission: 15` ışıklandırması,
- Minecraft 26.4'ün güncellenen `pack.mcmeta` şemasına (`min_format` / `max_format`) uyum,
- Otomatik **ZIP / JSON / PNG CRC doğrulama testi** (`scripts/verify_packs.py`)

iteratif olarak geliştirilmiş ve oyun içinde test edilerek doğrulanmıştır.

---

## Kullanım Notu & Lisans

- **Kullanım Notu:** Bu kaynak paketini yalnızca **tek oyunculu (Singleplayer)** dünyalarınızda veya X-Ray kullanımına açıkça izin veren kendi sunucularınızda kullanmanız önerilir.
- **Lisans:** Bu proje **[MIT Lisansı](./LICENSE)** ile açık kaynaklıdır.
