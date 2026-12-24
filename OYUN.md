# Bavi ve Dolaşık — çalışma rehberi

Sıfırdan B2'ye İngilizce oyunu (Türkçe arayüz). Yayın: https://ahmet571-es.github.io/bavi-b2/ (`gh-pages` dalı). Kaynak `main` dalında, `kaynak/` altında.
Başlangıç: 24 Aralık 2026. "Bavi ve Unutkan" (kelime-bavulu deposu) ile aynı dünyadan, ayrı oyun; o depoya ve `ingilizce` deposuna dokunulmaz.

## Oyun
- 84 şehir, 4 bölge: A1 Keten Kıyısı (1–14), A2 Pamuk Ovası (15–30), B1 Yün Yaylası (31–54), B2 İpek Yolu (55–84). Her bölge sonunda kapı sınavı (40 soru, 32 doğru), sonda B2 kalesi ve belge.
- İkinci sürüm (24 Aralık 2026): kullanıcı "daha detaylı, B2'ye azami yakın, daha eğlenceli, daha öğretici" istedi. Gerçek dersler, üç kat alıştırma, uzun dinleme/okuma/yazma, karakterlerle konuşma, bölümlü hikâye, yeni mini oyunlar, köy ve bölge kapışmaları eklendi. Eski kayıtlar aynen açılır; biten şehirlerde yeni duraklar isteğe bağlı gezilir.
- Durak kodları: k1–k7 kelime (A1–A2'de 4, B1–B2'de 7), l1 l2 ders, d1 d2 düğüm, a1 a2 ustalık antrenmanı, m macera, n dinleme, s konuşma, r rol, o okuma, u uzun okuma, y yazma, w uzun yazma, e sınav provası (yalnız B2, 55–84), p düello. Sıra `motor.js` içindeki `AKIS` tablosunda; dört ayrı akış şehirden şehre döner.
- 4.980 kelime ve kalıp (84×40 + 31–84 arası şehirlerde 30 ek), 168 düğüm: her birinde 12–15 adımlı ders, 36 madde, 6 dönüştürme, boşluklu metin, ayıklama oyunu. 84 macera bölümü, 84 dinleme, 84 rol, 54 uzun okuma ve uzun yazma.
- Bölge sonunda önce kapışma (`PATRON`, dört tur), sonra kapı sınavı. Lunaparkta 9 oyun. Köy (`koy.js`): düğmeyle yapı alınır, her gün bir komşu soru sorar.
- Kurallar: yanlış soru iki kez doğru bilinene kadar geri gelir; tekrar takvimi 1, 3, 7, 16, 35, 80 gün (`ARA`); vakti gelen 10 kelime birikince önce tekrar yapılır; düelloda 5 yanlışta tur kaybedilir.
- Kayıt: localStorage `bavi-b2-1`. Kelime kimliği "şehir sırası.kelime sırası" (0'dan başlar), düğüm "şehir.0|1". **Yayınlanmış şehirlerin sırası ve içlerindeki kelime sırası değişmemeli**, yoksa ilerlemeler kayar. Düzeltme yerinde yapılır.

## Dosyalar (`kaynak/`)
- `icerik/cNN.json`: şehirlerin ana içeriği (`arac/YAZAR.md`, denetim `arac/DENETCI.md`). `gNN.json`: dersler ve ek alıştırma (`arac/DERS.md`). `mNN.json`: macera (`arac/MACERA.md`, olaylar `dagitim/macera_plan.md`, `macera_notlar.md`). `bNN.json`: dinleme, rol, uzun okuma ve yazma, 30 ek kelime (`arac/BECERI.md`, `arac/OBEK.md`). İkinci denetim `arac/DENETCI2.md`, başka doğru sıralamalar `arac/SIRA.md`.
- `eNN.json` (`arac/CILA.md`): dokunulan kelimelerin bağlama göre anlamı, rol ve dönüştürmede başka doğru cevaplar. `pNN.json` (55–84, `arac/SINAV.md`): sınav provası metinleri. `fNN.json` (`arac/NEDEN.md`, denetimi `arac/NEDEN_DENET.md`): her “sen kur”, boşluk, düşen cümle ve dönüştürme için tek satırlık neden; hikâye, boşluklu metin ve sınav metinlerinin sözlüğü; oyunun ayrıca doğru sayacağı cümleler; A1 hikâyelerinde yakın çeviri. Hepsini `yap.py` birleştirir.
- `mNN.json` içindeki `yeni` kayıtlarının üçüncü öğesi karakterin görünüşüdür (yasli, gozluk, cocuk, şapka türleri; `arac/KISI.md`).
- `arac/mufredat.py`: şehir, tema, dilbilgisi tablosu. `dagitim/sehirler.json`: şehirlerin kelimeleri.
- `oyun/`: motor.js (kayıt, ses, içerik), oyunlar.js (soru türleri, mini oyunlar), ekran.js (harita, duraklar, sınav, sayfalar), dersler.js (ders, antrenman, Defter), oyun2.js (yeni mini oyunlar, kapışmalar), macera.js (hikâye, dinleme, rol, uzun okuma, yazı doktoru), koy.js (köy, dükkân, komşular), cizim.js (karakterler, simgeler), stil.css, index.html.
- `oyun/doktor.js`: Yazı doktoru, kural tabanlıdır (yapay zekâ değil). Söz dağarı `veri_dil.json` (`arac/dil.py` üretir, sitede `v/dil.json`). `arac/doktor_dene.js`: oyunun 14.998 doğru metninde yanlış alarm (2, ikisi de hikâyedeki şaka) ve bilinen öğrenci hataları. `arac/doktor_olc.js 1 DOSYA`: bağımsız yazılmış iki öğrenci derlemi (`yazi_derlem1.json`, `yazi_derlem2.json`). Kural eklenmeden önce görülmemiş ikinci derlemde hataların %51'ini yakaladı, doğru yazılarda neredeyse hiç yanılmadı; kurallar bu iki derlemle genişletildiği için şimdiki %75 yeni yazılar için iyimserdir. Yeni kural eklerken üçünü de çalıştır, yanlış alarm artmamalı.
- Yarım kalan işler: `S.yar` (durak → biten bölümler, bölüm içi cevaplar, hikâye satırı, yazılan boşluklar), `S.sn` (kapı sınavı), `S.pt` (kapışma turu), `S.tk` (günlük tekrar sayacı).
- `yasak/`: aynı şehirde birbirinin yerine geçebilecek kelimeler; seçeneklerde yan yana gelmez.
- `uretim/`: ses üretimi. Betikler GitHub Actions'ta çalışır (`ses-uretim` dalına `liste.jsonl` ile gönderilir, 20 makine üretir ve konuşma tanımayla denetler, sonuç `ses-cikti` dalına gelir).

## Yeniden kurma sırası
1. `denetle.py`, `denetle2.py g|m|b` (biçim, seviye), `kor.py`, `kor2.py` (kör sınav)  2. `seslist.py` → `duzelt_yaz.py` → `seslist.py` (eş yazımlı kelimelerin okunuşu: read, live, close, use…)  3. değişen klipler için Actions  4. `sespaket.py`  5. `yap.py` (site/)  6. `gorsel.py`  7. `bot.py`, `bot2.py`, `cevrimdisi.py` denemeleri; elle oynama `oyna.py` (`arac/OYUNCU.md`)  8. `site/` → `gh-pages`.
Betiklerde yollar `/home/claude/b2` olarak yazılıdır; `kaynak/` oraya kopyalanır. Gerekenler: pip `kokoro-onnx lemminflect wordfreq cmudict fonttools brotli pillow playwright`, npm `@lobehub/fluent-emoji-3d @fontsource/baloo-2 @fontsource/andika`; okunuş için kelime-bavulu deposundaki `kaynak/okunus.py` (dal `asama-2-tek-sohbet`), seviye için CEFR-J Wordlist 1.5.

## Kaynaklar
CEFR-J Wordlist Version 1.5 (Yukio Tono, Tokyo University of Foreign Studies; http://www.cefr-j.org), wordfreq (Robyn Speer), Microsoft Fluent Emoji (MIT), Baloo 2 ve Andika yazı tipleri (OFL), sesler Kokoro-82M (Apache 2.0).

## Sesle ilgili öğrenilenler
- Kokoro'ya espeak yazımı olduğu gibi verilirse "oy" sesi "ay" çıkar (boy → bye). `fonem.py` içindeki `misaki()` çevirisi şarttır.
- "I" vurgusuz verilirse cümle başında duyulmaz; `incele()` onu `ˌI`, "a" sözcüğünü `ɐ` yazar ve bitişen küçük sözcükleri (in the, of the) ayırır.
- Tek kelimeler noktayla biter, sondaki ʤ `dʒ` yazılır (yoksa cage → "K"). Kırpma iki eşiklidir.
- Son durum (25 Aralık 2026): 28.620 klip, paketler yaklaşık 374 MB (`kN` kelimeler, `dN` düğüm, `eN` ders, hikâye, dinleme, rol, uzun metin, sınav). Konuşma tanımayla denetlendi; insan kulağıyla baştan sona dinlenmedi.

