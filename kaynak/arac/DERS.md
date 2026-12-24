# Lessons and practice — "Bavi ve Dolaşık", version 2 (file `icerik/gNN.json`)

The game already has, per grammar knot, 3 short cards and 16 sentences (`icerik/cNN.json`). The owner says: *too little teaching, too little practice, not fun enough*. You write the real lessons and the extra practice. Audience: Turkish adults and teenagers on a phone who know no grammar terms and no English beyond what the game has taught. **Teaching quality comes first**: after your lesson the learner must be able to explain the rule in his own words and use it.

`python3 /home/claude/b2/arac/sehir.py N` prints city N (level, theme, two knots, 40 words, grammar already taught). `python3 /home/claude/b2/arac/eski.py N` prints the existing cards and 16 sentences of both knots: read them, build on them, never repeat their sentences.

## File: strict JSON, one step / item per text line
```
{"n":22,
 "ders":[[step, step, …],[…second knot…]],
 "madde":[[20 items],[20 items]],
 "bosluk":[{…},{…}],
 "don":[[3],[3]],
 "ayir":[{…},{…}]}
```

### ders — 12 to 15 steps per knot
An interactive lesson told by Bavi (warm, a little clumsy, funny suitcase). Dolaşık (a grumpy ball of yarn) keeps interrupting with claims. Speak Turkish, second person "sen". Short sentences. No grammar terms without a plain explanation. Explain **why**, compare with Turkish, give a memory hook or picture from daily life. One idea per step. Step types (first element is the type):

- `["anlat","Türkçe metin, en çok 230 karakter",[["I [have lived] here [for] two years.","İki yıldır burada yaşıyorum."]]]` teaches one idea; 0–3 examples; [brackets] mark the part to colour (several allowed).
- `["tablo","Başlık",["Kim","Kalıp","Örnek"],[["I / you / we / they","have + 3. hâl","We have waited."],["he / she / it","has + 3. hâl","She has waited."]]]` 2–3 columns, 2–5 rows, short cells.
- `["kesfet","Türkçe soru",[["I have lived here for two years.","…"],["…","…"],["…","…"]],["doğru cevap","yanlış","yanlış"],"Türkçe açıklama"]` the learner discovers the rule from 3–4 examples **before** it is explained.
- `["sor","She has worked here [since] May.","Mayıstan beri burada çalışıyor.",[["for","for süre ister: for two months. May ise başlangıç."],["from","from ile devam eden iş anlatılmaz."]],"May bir başlangıç noktası: since."]` a question whose every wrong answer has its own explanation (that is the heart of the teaching). 2 wrong answers.
- `["durum","Türkçe bir durum",[["the sentence that fits","Türkçesi"],["a correct sentence that means something else","Türkçesi"]],"neden"]` first one is right. Shows the difference in meaning.
- `["dolasik","He has lived here since three years.","Dolaşık'ın demek istediği Türkçe",false,"He has lived here for three years.","neden"]` Dolaşık claims a sentence is correct; the learner says doğru/yanlış. If true, 5th element repeats the sentence. Use at least one true and one false per lesson; false ones are typical mistakes of Turkish speakers.
- `["kur","Türkçe cümle","English sentence.",["extra","tiles"],["other correct full sentence"]]` the learner builds it. 1–2 extra tiles that cannot form another correct sentence. Last list may be empty.
- `["ozet",["kural 1","kural 2","kural 3"],[["English","Türkçe"],["…","…"]]]` always the last step: 2–4 one-line rules (max 90 characters) and 2–4 model sentences; saved in the learner's rule notebook, so it must be complete on its own.

A good lesson: hook from life (anlat) → kesfet → anlat → tablo (when there are forms) → sor → anlat (second form or negative/question) → sor → durum → dolasik → kur → anlat (trap for Turkish speakers) → dolasik → sor → kur → ozet. Vary the order between knots so that it doesn't feel like a template. Cover **every** form named in the knot title. For knots with many items (phrasal verbs, linkers, word formation), group them, give an image or a logic for each, and test each at least once in the lesson or the items.

### madde — 20 new items per knot
`["She [has been] ill since Monday.","Pazartesiden beri hasta.",["is","was","has gone"],"since ile süren durum: has been.",["alternative full order, if any"]]`
Same rules as before: [target] 1–4 words; exactly 3 wrong options, each **definitely wrong** in that sentence with that Turkish (ask: "could any careful teacher accept this?"; if yes, change it or add a time word); 4th field why, max 110 characters; 5th field only if the same words can stand in another correct order.
- 1–6: easy, one form each. 7–14: medium, varied persons, negatives, questions. 15–20: mixed with grammar of earlier cities or inside a mini-context of two short sentences (at most 5 two-sentence items; [target] in either).
- Sentence length: A1 3–9 words, A2 4–12, B1 6–14, B2 8–18. Real-life, a bit of humour, use the city's 40 words often.

### bosluk — one short text per knot with gaps
`{"ad":"Türkçe başlık","t":"English text with gaps {1} … {6}.","b":[["right","wrong","wrong"], … ],"tr":"Bütün metnin Türkçesi"}`
6 gaps (8 at B2), each with exactly one right answer given the whole text; at least 4 test this knot, others earlier grammar or the city's words. Text length without gaps: A1 40–60 words, A2 60–80, B1 90–120, B2 120–160. A tiny story, message, review or news item with a smile at the end.

### don — 3 new transformations per knot
`["given sentence","target sentence","kısa Türkçe talimat"]` the instruction must lead to exactly one answer. At B1–B2 use exam-style rewriting ("“unless” ile başla", "“since” ile yeniden söyle").

### ayir — a sorting game per knot
`{"yon":"Süre mi, başlangıç mı?","sepet":["for","since"],"k":[["two days",0],["Monday",1], … 12 items]}` 2 or 3 baskets, 12 items (max 4 words each, 3+ per basket), each belonging to exactly one basket beyond doubt. If the knot has no natural sorting, sort meanings or uses ("söz / plan", "kibar / kaba", "doğru cümle / yanlış cümle").

## Language rules
- American spelling; natural modern English; straight apostrophes. Only grammar taught up to this city (at A1 strictly). Vocabulary: this and earlier cities plus function words; the checker lists unknown words, replace them unless that hurts.
- Turkish: natural, correct spelling with full Turkish letters; not word by word. No emoji in text.
- No digits or symbols in English sentences (write ten, half past six). No quotation marks inside English items.
- Family-friendly and neutral: no alcohol, pork, gambling, dating/sex, smoking, weapons, religion comparison, politics, disputed territories, stereotypes. Bayram and iftar are fine.
- Vary names, situations and sentence openings; no sentence may appear twice in the file or in the old file.

## Work order
1. For each city: print both scripts, plan both lessons, write the file with the Write tool.
2. `python3 /home/claude/b2/arac/denetle2.py g N` → fix every HATA, take UYARI seriously.
3. Reread with fresh eyes as (a) a beginner: is it clear, is anything used before it is explained? (b) a strict teacher: is every key right, every wrong option really wrong, every explanation true?
4. Final reply: cities done and doubts, max 5 lines. Touch only your own files.
