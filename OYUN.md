# Bavi ve Dolaşık — çalışma rehberi

Sıfırdan B2'ye İngilizce oyunu (Türkçe arayüz). Yayın: https://ahmet571-es.github.io/bavi-b2/ (`gh-pages` dalı). Kaynak `main` dalında, `kaynak/` altında.
Başlangıç: 24 Aralık 2026. "Bavi ve Unutkan" (kelime-bavulu deposu) ile aynı dünyadan, ayrı oyun; o depoya ve `ingilizce` deposuna dokunulmaz.

## Oyun
- 84 şehir, 4 bölge: A1 Keten Kıyısı (1–14), A2 Pamuk Ovası (15–30), B1 Yün Yaylası (31–54), B2 İpek Yolu (55–84). Her bölge sonunda kapı sınavı (40 soru, 32 doğru), sonda B2 kalesi ve belge.
- Şehir = 10 durak: k1 d1 k2 d2 k3 s k4 o y p (kelime ×4, dilbilgisi düğümü ×2, konuşma, okuma, yazma, halat çekme düellosu).
- 3.360 kelime (84×40), 168 düğüm (84×2, her birinde 3 kart, 16 madde, 3 dönüştürme), 84 konuşma, 84 okuma, 84 yazma.
- Kurallar: yanlış soru iki kez doğru bilinene kadar geri gelir; tekrar takvimi 1, 3, 7, 16, 35, 80 gün (`ARA`); vakti gelen 10 kelime birikince önce tekrar yapılır; düelloda 5 yanlışta tur kaybedilir.
- Kayıt: localStorage `bavi-b2-1`. Kelime kimliği "şehir sırası.kelime sırası" (0'dan başlar), düğüm "şehir.0|1". **Yayınlanmış şehirlerin sırası ve içlerindeki kelime sırası değişmemeli**, yoksa ilerlemeler kayar. Düzeltme yerinde yapılır.

## Dosyalar (`kaynak/`)
- `icerik/cNN.json`: şehirlerin içeriği. Biçim ve yazım kuralları `arac/YAZAR.md`, bağımsız denetim yöntemi `arac/DENETCI.md`.
- `arac/mufredat.py`: şehir, tema, dilbilgisi tablosu. `dagitim/sehirler.json`: şehirlerin kelimeleri.
- `oyun/`: motor.js (kayıt, ses, içerik), oyunlar.js (soru türleri, mini oyunlar), ekran.js (harita, duraklar, sınav, sayfalar), cizim.js (karakterler, simgeler), stil.css, index.html.
- `yasak/`: aynı şehirde birbirinin yerine geçebilecek kelimeler; seçeneklerde yan yana gelmez.
- `uretim/`: ses üretimi. Betikler GitHub Actions'ta çalışır (`ses-uretim` dalına `liste.jsonl` ile gönderilir, 20 makine üretir ve konuşma tanımayla denetler, sonuç `ses-cikti` dalına gelir).

## Yeniden kurma sırası
1. `denetle.py` (biçim, seviye), `kor.py` (kör sınav)  2. `seslist.py` → `duzelt_yaz.py` → `seslist.py` (eş yazımlı kelimelerin okunuşu: read, live, close, use…)  3. değişen klipler için Actions  4. `sespaket.py`  5. `yap.py` (site/)  6. `gorsel.py`  7. `bot.py`, `bot2.py`, `cevrimdisi.py` denemeleri  8. `site/` → `gh-pages`.
Betiklerde yollar `/home/claude/b2` olarak yazılıdır; `kaynak/` oraya kopyalanır. Gerekenler: pip `kokoro-onnx lemminflect wordfreq cmudict fonttools brotli pillow playwright`, npm `@lobehub/fluent-emoji-3d @fontsource/baloo-2 @fontsource/andika`; okunuş için kelime-bavulu deposundaki `kaynak/okunus.py` (dal `asama-2-tek-sohbet`), seviye için CEFR-J Wordlist 1.5.

## Kaynaklar
CEFR-J Wordlist Version 1.5 (Yukio Tono, Tokyo University of Foreign Studies; http://www.cefr-j.org), wordfreq (Robyn Speer), Microsoft Fluent Emoji (MIT), Baloo 2 ve Andika yazı tipleri (OFL), sesler Kokoro-82M (Apache 2.0).

## Sesle ilgili öğrenilenler
- Kokoro'ya espeak yazımı olduğu gibi verilirse "oy" sesi "ay" çıkar (boy → bye). `fonem.py` içindeki `misaki()` çevirisi şarttır.
- "I" vurgusuz verilirse cümle başında duyulmaz; `incele()` onu `ˌI`, "a" sözcüğünü `ɐ` yazar ve bitişen küçük sözcükleri (in the, of the) ayırır.
- Tek kelimeler noktayla biter, sondaki ʤ `dʒ` yazılır (yoksa cage → "K"). Kırpma iki eşiklidir.
- Son durum (24 Aralık 2026): 12.122 klip; konuşma tanımayla 3.335 kelimenin 1'i, 8.787 cümlenin yaklaşık 50'si farklı yazıldı, onlar da özel adlar ve eş seslilerdir.

