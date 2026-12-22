# Carbon X-Ray Ultimate — Kurulum ve Ayar Rehberi

**Minecraft Java Edition (1.20.x – 1.21.x – 26.x+)** sürümleriyle tam uyumlu, 3B neon çerçeveli ve kendinden aydınlatmalı X-Ray kaynak paketi.

## Üretilen Paketler (Ana Dizin & Releases)

1. **`Carbon-XRay-Ultimate.zip`** *(Ana Paket)*
   - **61 doğal arazi bloğunu** (taş, kayrak taşı/deepslate, tüf, toprak, kum, çakıl, netherrack, bazalt, end taşı, sculk, pişmiş toprak vb.) yalnızca dünyada gizler; **envanterde, sandıklarda ve elinizde bloklar %100 normal görünür.**
   - **41 değerli maden ve yapı bloğunu** (Elmas, Zümrüt, Antik Kalıntı/Ancient Debris, Altın, Demir, Kızıltaş, Lapis, Bakır, Kuvars, Kömür, Ametist, Şüpheli Kum/Çakıl, Spawner, Fıçı, Kitaplık, Sculk Katalizörü, Obsidyen) **3B renk kodlu neon kafes** ve **`light_emission: 15` (karanlıkta tam parlaklık)** ile öne çıkarır.
   - **8 özel tel-kafes bloğu:** Katman kayası (`bedrock`) ve gümüşbalığı tuzaklı taşları (`infested_*`) içi boş çerçeve olarak gösterir; arkasındaki elmasları kapatmaz ama tuzakları ve dünya tabanını belli eder.
   - **Tehlike ve Yapı Koruması:** Lav, su, magma bloğu, tozlaşmış kar, sarkıtlar, örümcek ağları ile Mineshaft, Stronghold, Trial Chamber, Ancient City, Bastion ve Fortress yapı blokları görünür bırakılmıştır.

2. **`Carbon-Fullbright-Addon.zip`** *(Opsiyonel Tam Aydınlatma Eklentisi)*
   - Madenler zaten ana pakette kendiliğinden parlar; ancak mağara boşluklarının, yapı koridorlarının ve su altının da Gece Görüşü iksiri olmadan gündüz gibi aydınlanmasını isterseniz bu paketi ana paketin yanında aktif edebilirsiniz. *(Not: Iris/harici gölgelendirici shader paketleri açıksa kapalı tutun.)*

---

## Adım Adım Kurulum

1. Klavyeden **`Win + R`** tuşlarına basın, kutuya `%appdata%\.minecraft\resourcepacks` yazıp **Enter**'a basın.
   *(Alternatif: Oyun içinde **Seçenekler -> Kaynak Paketleri -> Paket Klasörünü Aç** butonuna tıklayın.)*
2. Ana dizindeki (veya [Releases](https://github.com/Tunaergun/carbon-xray-ultimate/releases/tag/v1.0.0) sayfasındaki) **`Carbon-XRay-Ultimate.zip`** (ve isterseniz **`Carbon-Fullbright-Addon.zip`**) dosyasını ZIP'ten **çıkarmadan** doğrudan `resourcepacks` klasörüne kopyalayın. *(Python kurmanıza gerek yoktur.)*
3. Oyun içinde **Kaynak Paketleri** menüsünden paketi sağ tarafa (**Seçili**) aktarın ve en üstte tutun.

---

## Önemli Görüntü Ayarları (Vanilla & Sodium)

* **Vanilla Minecraft:**
  - **Görüntü Ayarları -> Yumuşak Aydınlatma (Smooth Lighting):** `KAPALI` (önerilir)
  - **Parlaklık (Brightness):** `Parlak (%100)`
* **Sodium Modu Kullanıyorsanız (Çok Önemli!):**
  Sodium varsayılan olarak taş içindeki gömülü blok yüzeylerini gizler. Gömülü madenleri görmek için:
  - **Görüntü Ayarları -> Performans (Performance) -> Use Block Face Culling (Blok Yüzeyi Ayıklama):** **`KAPALI (OFF)`** yapın.
  - **Görüntü Ayarları -> Kalite / Genel -> Smooth Lighting (Yumuşak Aydınlatma):** **`KAPALI (OFF)`** yapın.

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
| **Mor / Pembe (`#B84DFF` / `#F066FF`)** | Ametist Bloğu / Tomurcuklanan Ametist (*Budding Amethyst*) |
| **Turkuaz (`#00E5A3`)** | Şüpheli Kum, Şüpheli Çakıl (Arkeoloji), Sculk Katalizörü |
| **Uyarı Sarısı (`#FFEE00`)** | Canavar Çağırıcı (*Monster Spawner*) |
| **Kırmızı-Pembe Kafes (`#FF3366`)** | Gümüşbalığı Tuzaklı Bloklar (*Infested Blocks*) |

---

## Özelleştirme

İstemediğiniz madenleri (ör. kömür veya bakır) listeden çıkarmak ya da yeni bloklar eklemek için `scripts/build_xray_pack.py` içindeki `HIGHLIGHTED_CUBE_ALL` veya `HIDDEN_TERRAIN_GROUPS` listelerini düzenleyip şu komutu çalıştırmanız yeterlidir:

```powershell
python scripts/build_xray_pack.py
python scripts/verify_packs.py
```

> **Not:** Bu kaynak paketini yalnızca tek oyunculu (Singleplayer) dünyalarınızda veya kuralları X-Ray kullanımına açıkça izin veren kendi sunucularınızda kullanmanız önerilir.
