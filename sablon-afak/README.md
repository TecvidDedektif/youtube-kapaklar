# Âfâkta Âyetler: video şablonu

Bu klasör, Rahmân Sûresi videosunda (Mansûr es-Sâlimî tilaveti, manzaralı dinleme) kullanılan şablonun tamamını içerir.

İçerdikleri:
- video kodları
- açılış ve kapanış (marka) dosyaları
- "Abone ol" rozeti
- yazı tipleri, logo ve sesler

Serinin yeni bir videosu bu dosyalarla aynı düzende üretilir.

> Bu klasörde şifre, API anahtarı veya kilit kodu yoktur. Gemini ve ElevenLabs anahtarları yalnızca GitHub "Secrets" bölümünde durur.

## Klasörler

| Klasör | İçerik |
|---|---|
| `kod/rahman.py` | Ana video: sahneler, meal (birden beliren, ışık geçişli), Allah/Rab/Rahmân/Rahîm kırmızı, nakarat sayacı (k / 31), logo, vinyet |
| `kod/marka.py` | Sinematik açılış ve kapanış (ışık huzmeleri, altın halkalar, metal altın yazı, film greni), `birlestir` komutu |
| `kod/abone.py` | Logonun altında beliren küçük "Abone ol" rozeti: el işareti basar, tık sesi çıkar, "Abone olundu" olur |
| `kod/ortak.py` | Ortak yardımcılar (geçiş eğrileri, renk, yuvarlak kutu, logo) |
| `marka/` | Hazır `acilis.mp4`, `kapanis.mp4`, `abone.mov` (saydam rozet) |
| `sesler/` | `acilis.wav`, `kapanis.wav` (açılış sesi; kapanış = ElevenLabs ile üretilen 9 sn veda müziği: ney, yaylılar, piyano — `marka.py kapanis` bunu ezmesin), `whoosh.mp3` (geçiş sesi, ElevenLabs ile üretildi) |
| `logo/logo.png` | Kanal logosu (Hikmetin Dönüşü) |
| `yazi-tipleri/` | Poppins ve Lora (SIL Open Font License 1.1, `OFL.txt`) |
| `ornek-veri/` | Rahmân için âyet başlangıç zamanları, kelime zamanları ve Pixabay stok sorguları (örnek) |

## Depoda bilerek bulunmayanlar

| Dosya | Neden yok | Nereden alınır |
|---|---|---|
| Kâri kaydı (`salimi.mp3`) | Kaydın hakkı kâriye ya da yayıncıya ait, açık depoda paylaşılamaz | Kaydı kendin indirip çalışma klasörüne koyarsın |
| Pixabay video klipleri | Pixabay lisansı ham dosyaların ayrıca dağıtılmasına izin vermez | `stok/istek.json` ile yeniden indirilir (`ornek-veri/stok_istekleri_rahman.json`) |
| Meal ve Arapça metin (json) | Her seferinde kaynağından indirilir | `https://raw.githubusercontent.com/fawazahmed0/quran-api/1/editions/tur-diyanetvakfi/55.json` (sûre numarasını değiştir) |
| Büyük ara dosyalar (`arka.mp4`, `ses.wav`) | Her videoda yeniden üretilir | `rahman.py arka` ve `rahman.py ses` |

## Kurulum

```bash
pip install cairocffi numpy opencv-python faster-whisper --break-system-packages
mkdir -p ~/.fonts && cp yazi-tipleri/*.ttf ~/.fonts/ && fc-cache -f
# ffmpeg de gerekir
```

Yollar ortam değişkenleriyle ayarlanır:

| Değişken | Ne için | Varsayılan |
|---|---|---|
| `AFAK_DIR` | Çalışma klasörü (kâri mp3, json'lar, çıktılar) | `/home/claude/rahman` |
| `AFAK_STOK1`, `AFAK_STOK2` | Stok klip klasörleri | |
| `AFAK_MARKA` | Açılış/kapanış çıktıları | `../marka` |
| `AFAK_LOGO` | Logo | `../logo/logo.png` |
| `AFAK_WHOOSH` | Geçiş sesi | `../sesler/whoosh.mp3` |

## Yeni video adımları

1. **Kayıt ve metin:** Kâri mp3'ünü ve meal json'unu `AFAK_DIR` klasörüne koy.
2. **Âyet zamanları:**
   - faster-whisper ("small") ile Arapça kelime zamanlarını çıkar.
   - Metinle hizalayıp `ayet_bas.json` dosyasını oluştur: her âyetin başlangıç saniyesi.
   - Yankılı kayıtlarda `silencedetect` işe yaramaz. Hizalamadan sonra tekrar edilen âyetleri elle düzelt (Rahmân'da 60. âyet iki kez okunuyor).
   - Örnek: `ornek-veri/ayet_bas.json`.
3. **Stok klipler:** `stok/istek.json` dosyasına sorguları yaz ve main dalına gönder; GitHub Action klipleri `stok-gecici` dalına koyar. Bir seferde en fazla 18 klip iste.
4. **Ses ve arka plan:** Önce `python3 rahman.py ses`, sonra `python3 rahman.py arka`.
5. **Kontrol kareleri:** `python3 rahman.py kare 10 120 300`. Kareler `AFAK_DIR/kare/` klasörüne çıkar.
6. **Ana video:** İki yarıya bölünüp paralel üretilir, sonra birleştirilir:
   ```bash
   python3 rahman.py video 0 280 out/y1.mp4 & python3 rahman.py video 280 563.6 out/y2.mp4 & wait
   printf "file 'y1.mp4'\nfile 'y2.mp4'\n" > out/l.txt && ffmpeg -f concat -safe 0 -i out/l.txt -c copy out/ana_v.mp4
   ```
7. **Açılış, kapanış ve abone rozeti:**
   ```bash
   python3 marka.py acilis && python3 marka.py kapanis
   python3 abone.py ../marka/abone.mov
   ABONE="33.65,292.40,541.10" python3 marka.py birlestir out/ana_v.mp4 $AFAK_DIR/ses.wav 557.1 out/SON_VIDEO.mp4
   ```
   - `ABONE` ana videodaki saniyelerdir: rozet başta, ortada ve sonda olmak üzere üç kez çıkar.
   - Tık sesi `TIK = 1.9` saniye sonra çalar. Bu anı kayıtta âyet aralarındaki sessiz boşluğa denk getir (RMS ölçümüyle bulunur). Tık sesi asla âyetin üstüne gelmemeli.
   - Ana videonun 0. saniyesi, son dosyada `ACILIS_SN − 0,6` saniyeye denk gelir.

## Kurallar

- **Ses:** aşağıdaki "Ses standardı" bölümüne bak (-20 LUFS, tepe -3 dB).

- **Meal:** Âyet okunurken bir kerede belirir, âyet bitmeden kaybolur ve ekranın alt kısmında durur. Âyet numarası gösterilmez.
- **Kırmızı kelimeler:** "Allah", "Rab", "Rahmân" ve "Rahîm" ile başlayan kelimeler saf kırmızıdır (0.93, 0.07, 0.07).
- **Tasvir:** Peygamber tasviri yoktur; yıldız ya da sembol gibi yanlış anlaşılabilecek desenler kullanılmaz.
- **Veda müziği:** Kapanıştaki veda müziği ElevenLabs ile eklenecek. `birlestir` komutunun `muzik` parametresi bunun için hazır.

## Ses standardı (27 Aralık 2026'dan itibaren, Mecit seçti: "3 olsun")

Kanalın **bütün** videoları için geçerlidir (Âfâkta Âyetler, sûre videoları, Shorts, dersler):

| | Değer |
|---|---|
| Kâri / konuşma sesi | **-20 LUFS** (± 1) |
| En yüksek anlık ses | **-3 dB'yi geçmez** |
| Efektler (açılış, whoosh, vuruş, tık, müzik) | okuyuşun en az 6 dB altında (≈ -26 LUFS), okuyuşun üstüne çıkmaz |

- Kod: `kod/ses_standart.py` (`normalize`, `efekt_kazanc`, `kontrol`). `sure.py ses`, `rahman.py ses`, `marka.py birlestir` ve `kisa.py` bunu kullanır; `birlestir` sonunda ölçer, standart dışındaysa hata verir.
- Gönderilmeden önce her video ölçülür: `python3 ses_standart.py kontrol video.mp4 [bas son]`. Sonuç Mecit'e rakamla yazılır; standart dışındaki video gönderilmez.
- Eski -14 / -15 LUFS ayarları kullanılmaz (çok yüksek geliyordu, özellikle telefonda ve WhatsApp'ta).

## Yeni sûreler için: `kod/sure.py`

`rahman.py` yalnızca Rahmân içindir. Yeni sûrelerde kod değişmez, her şey `AFAK_DIR/ayar.json` dosyasından okunur (örnek: `ornek-veri/ayar_nebe.json`, onu üreten betik: `ornek-veri/ayar_yap_nebe.py`).

- **Kayıt (Mansûr es-Sâlimî):** `https://cdn.mp3quran.net/audio/mansour-salimi/r1/078.mp3` (izin listesinde `*.mp3quran.net` olmalı).
- **Âyet zamanları:** `https://www.mp3quran.net/api/v3/ayat_timing/?surah=78&read=245`. Başlangıçlar kayıttaki en sessiz ana kaydırılır, whisper ile doğrulanır.
- **Komutlar:** `sure.py ses`, `sure.py arka`, `sure.py kare ...`, `sure.py video bas son cikti.mp4`; sonra `marka.py birlestir`.
- **Kapak:** `python3 kapak.py klip.mp4 6 "Nebe Sûresi" "Mansûr es-Sâlimî" kapak.jpg` (kapaklar `afak/` klasöründe).
- Stok kliplerde insan, tren, yemlik gibi görüntüler elenir; klipler kullanılmadan önce önizleme tablosunda kontrol edilir.

## Tanıtım short'u: `kod/kisa.py`

Her uzun video için 1080x1920, 60 saniyenin altında tanıtım. Ayarlar `AFAK_DIR/kisa.json` (üreten örnek: `ornek-veri/kisa_ayar_nebe.py`): kanca âyeti, geçiş kartı, güçlü bir bölüm, "Tamamı aşağıdaki videoda" kartı ve 0,5 sn kapak karesi. Vuruş ve whoosh sesi yalnızca kartlarda çalar, okuyuşun üstüne gelmez.

Stok kliplerde etiketlere de bakılır: "ancient ruins desert" araması Masada, Qumran, Arad (İsrail) getirdi, bunlar kullanılmaz. Kalıntı için Türkiye'deki antik şehirler ve Petra kullanıldı.

## Serinin yazı tarzı (27 Aralık 2026'dan itibaren, Mecit onayladı)

Büyük harf **Bebas Neue** (OFL, `yazi-tipleri/`), beyaz, ekranın ortasında; Allah, Rab, Rahmân, Rahîm kırmızı. Meal bir seferde değil, hoca okudukça parça parça gelir.

- `ayar.json` içinde `parcalar` alanı varsa `sure.py` bu tarzı kullanır: `{"âyet": [["metin", kayıttaki saniye], ...]}`. Örnek üretici: `ornek-veri/parca_nebe.py`, `ornek-veri/parca_kaf.py`. Saniyeler `kelimeler_ar.json` içindeki kelime anlarından seçilir; bir parça ekranda saniyede en fazla 17-18 harf hızında kalmalı. Hoca bir yeri tekrar okursa parça da tekrar gelir.
- `yanki: 0.32` okuyuşa hafif cami yankısı ekler.
- `kisa.json` içinde `"tarz": "buyuk"` short'u da aynı tarza çevirir.
- Rahmân: `ornek-veri/hazirla_rahman.py` parçaları saniyeye değil Arapça kelime sırasına bağlar (`"|3 metin"` = 3. kelimeden itibaren), zamanı kendisi hizalar. Yeni sûrelerde bu yol tercih edilir. Nakarat altın renkte, sağ üstte sayaçla çıkar.
- Telif: Salam Network, Mansûr es-Sâlimî'nin Rahmân kaydına bildirim koyuyor (27 Aralık 2026: yayını engellemiyor, geliri etkileyebilir). Yükleyince Studio'da Claims sayfasına bakılır.

## Tefekkür kartı (28 Aralık 2026, Şems ile başladı)

`ayar.json` içine isteğe bağlı `tefekkur` eklenirse okuma bitince "ÂFÂKTA BİR TEFEKKÜR" kartı çıkar (sesi yok, yazılar sırayla belirir), sonra "Sadakallâhü'l-azîm" gelir:

```json
"tefekkur": {"sure": 9.5, "satirlar": [["bilgi cümlesi", 0.8], ["ikinci bilgi", 3.4], ["“âyet…” (Sûre, N)", 6.0]]}
```

Son satır altın renkte ve italik yazılır. Bilgiler doğrulanmış, sade cümleler olur. Örnek: `ornek-veri/ayar_sems.json`.
Sahneler âyetin anlattığı şeye tam oturtulur (güneş → güneş, ay → ay); sahne değişimi âyet sınırında olur.
