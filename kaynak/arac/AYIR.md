# Why does this card belong in that basket? — file `icerik/hNN.json`

In "Bavi ve Dolaşık" (English for Turkish adults) each lesson has a sorting game: a card with a word or sentence, two or three baskets. A wrong card only says where it goes, not why. For each of your cities N run `python3 /home/claude/b2/arac/ayir_bak.py N` and write **only** `/home/claude/b2/icerik/hNN.json` (two-digit number, UTF-8):
```
{"n":1,"ayir":[["he tek kişi: is","…", one line per card, same order …],["…",…]]}
```
Each line: Turkish, 12–75 characters, says what in **this** card decides (“they çoğul: are”, “ten people birden çok: are”, “since May bir başlangıç anı: since”). True, concrete, understood at a glance, no dash as punctuation, English words may stand in “…” or plain. No two lines of one game identical. If a card is ambiguous (fits two baskets), or the prompt/basket names are unclear or wrong, write the best line and report it. Check: `python3 /home/claude/b2/arac/ayir_bak.py dene N …` → HATA 0. Final reply: max 5 lines, only real problems in the games.
