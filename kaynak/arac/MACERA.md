# Story episodes — "Bavi ve Dolaşık", version 2 (file `icerik/mNN.json`)

You write one episode per city of a continuing adventure in graded English. It is the fun heart of the game **and** listening/reading practice. Read `/home/claude/b2/dagitim/macera_plan.md` completely (premise, cast, all four parts), then write your cities in order. Keep a running note of facts you establish and stay consistent with the plan; the last line of an episode leads to the next city in the plan.

`python3 /home/claude/b2/arac/sehir.py N` prints city N: level, theme, grammar knots, 40 words, grammar already taught.

## File: strict JSON, one line per text line
```
{"n":10,"ad":"The Little Purple Cloud","adtr":"Küçük Mor Bulut","fon":"kar","yer":"Kopenhag'da bir köprü, sabah",
 "ozet":"Önceki bölüm: … (Türkçe, en çok 160 karakter)",
 "yeni":[["Hans","e"]],
 "s":[
  ["anlat","It is a cold morning in Copenhagen. It is snowing.","Kopenhag'da soğuk bir sabah. Kar yağıyor."],
  ["bavi","My wheels are freezing!","Tekerleklerim donuyor!","kork"],
  ["ses","Hüüü… hüüü…","kapi"],
  ["?","Bulut ağlıyor. Ona ne dersin?",[["Why are you crying?","Neden ağlıyorsun?"],["Are you a cheese sandwich?","Sen peynirli sandviç misin?","fuzz","No… but now I am hungry too!","Hayır… ama şimdi ben de acıktım!"],["Goodbye, and thank you.","Hoşça kal, teşekkürler.","mina","Wait! We can't leave him here!","Dur! Onu burada bırakamayız!"]]],
  …
 ],
 "soru":[["Why is Fuzz crying?",["He can't remember.","He is hungry.","He is cold."],"Neden (Türkçe)"], … 4],
 "merak":"Unutkan bir şey hatırlıyor: makas. Ama kimin makası?"}
```
- `fon` (backdrop), one of: sokak meydan deniz gemi tren ucak havaalani muze pazar lokanta otel ev orman dag col kar ofis okul laboratuvar kutuphane gece magara stadyum tiyatro hastane fabrika istasyon. You may change it inside the episode with a line `["fon","muze"]`.
- Lines: `[speaker, English, Turkish, mood]`. speaker = anlat (narrator), bavi, tangle, fuzz, mina, kemal, snip, pip, or a name from `yeni`. mood is optional: gul (laugh), kork (afraid), kiz (angry), uz (sad), sas (surprised).
- `["ses","Turkish sound word","effect"]` sound effect, 1–2 per episode; effect one of: kapi, gulme, makas, patlama, kosma, zil, su, ruzgar.
- `["?","Türkçe yönlendirme",[right,wrong,wrong]]`: 3–4 per episode. The player speaks. First option [English, Turkish] is the only one that fits; the other two are grammatical English that doesn't fit **this moment**, each with a funny reaction [English, Turkish, reacting speaker, reaction English, reaction Turkish]. At least two "?" per episode must use the city's grammar knots. The line after "?" follows from the right option.
- Length without "?" options: A1 14–18 lines (3–9 words each), A2 18–22 (4–13), B1 22–26 (5–18), B2 26–32 (6–24). Dialogue mostly; the narrator only sets the scene.
- `soru`: 4 comprehension questions, 3 options, right one first; A1 in Turkish, A2 and up in English; ask about cause, intention and what really happened, not only details.
- `merak`: one Turkish teaser line for the next episode.

## Language
- Only grammar taught up to this city (A1 strictly: before 13 no past tense except was/were in 12; Kemal's and Tangle's past are told with what is available). Use both knots several times, naturally. Use at least 10 of the city's 40 words. Words of earlier cities are free; other words only if the picture or context makes them clear; list every such word in `"sozluk":{"word":"Türkçesi"}` (the checker tells you).
- American spelling, straight apostrophes, contractions, real spoken English. No digits/symbols. Turkish: lively, natural, not word by word; correct letters; "sen" among friends.
- Names in English lines: Tangle, Fuzz, Lady Snip, Pip; in Turkish: Dolaşık, Unutkan, Makas Hanım, Çıtçıt.
- Family-friendly and neutral: no alcohol, gambling, romance, smoking, weapons (scissors only cut threads and words), politics, stereotypes about nations. No real persons. Facts about places must be certain.
- Every line must be good to **hear**: the voice engine reads it. No "hmm", "ugh", "pfff" (write "Oh!" "Oh no!" "Wow!" "Hey!").

## Work order
Write each file with the Write tool, run `python3 /home/claude/b2/arac/denetle2.py m N`, fix HATA, then reread the episode aloud in your head: is it funny, does the plot follow, does each wrong option clearly not fit, does it end with a pull? Improve. Final reply (max 12 lines): cities done, and the facts/gags you established that a later writer must know.
