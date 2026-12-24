# Kelime dağıtımı
84 şehirlik bir İngilizce oyununda (Türk oyuncular, A1'den B2'ye) her şehirde tam 40 yeni kelime öğretilecek. Görevin: sana verilen seviyenin kelime havuzunu şehirlere, şehrin temasına en uygun biçimde dağıtmak.

- Müfredat: `python3 /home/claude/b2/arac/mufredat.py` (n, seviye, şehir, tema, dilbilgisi). Havuz: `/home/claude/b2/dagitim/havuz.json` (A = A1+A2 şehirleri 1-30, B1 = 31-54, B2 = 55-84). Havuz sıklık sırasındadır.
- Çıktı dosyası: `/home/claude/b2/dagitim/<LV>.txt`, her satır: `n: kelime, kelime, …` (tam 40). Kelimeler sözlük hâlinde, küçük harf (ay/gün adları ve I hariç).
- Aynı kelime iki şehirde olamaz. Denetim: `python3 /home/claude/b2/arac/dagit_kontrol.py <LV>`; "SONUÇ: TAMAM" çıkana kadar düzelt.
- Temaya uygun kelimeler o şehre; soyut ve genel kelimeler (although, however, amount…) dilbilgisine ya da temaya en yakın düşen şehre. Yakın anlamlı ya da biçimce karışan kelimeleri (affect/effect gibi) aynı şehrin aynı 10'luk grubuna koyma. Her şehirdeki 40 kelimeyi 10'arlı dört grup olarak sırala; grup içindekiler birbirine anlamca yakın dursun ama eş anlamlı olmasın.
- Kolay ve sık olan önce: seviyenin ilk şehirlerine havuzun başındaki sık ve somut kelimeler, son şehirlerine daha zor olanlar gelsin.
- Aile dostu oyun: cinsellik, alkol, kumar, uyuşturucu, işkence, silah kelimelerini kullanma. Dinî ya da siyasî yan tutan kelime ekleme.
- Havuzdaki garip, argo ya da öğrenciye faydasız kelimeleri atlayabilirsin (en çok %12'si); yerlerine o temada bir öğrencinin gerçekten ihtiyaç duyacağı, o seviyeye uygun yaygın kelimeleri koy (başka seviyenin havuzunda olan kelimeyi koyma; denetim söyler).
