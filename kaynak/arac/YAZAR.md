# Content spec — "Bavi ve Dolaşık" (English game for Turkish speakers, zero → B2)

You write the content of whole cities. One JSON file per city: `/home/claude/b2/icerik/cNN.json` (NN = two digits). The game engine turns every sentence into many exercise types (choose, build from tiles, type, error-hunt, dictation, shadowing), and every English string is recorded by a voice engine. So a mistake is multiplied: accuracy beats speed.

Players: Turkish adults and children on phones. The story: Bavi (a living suitcase) and the player travel the world untangling sentences that Dolaşık (a grumpy ball of yarn) has tangled. You don't write story text; you write language content.

## Get your material
`python3 /home/claude/b2/arac/sehir.py N` prints city N: level, theme, its two grammar knots, its 40 words in order (4 packs of 10) and the grammar already taught. Use exactly those 40 words, in that order.

## File format (strict JSON, UTF-8)
```
{"n":31,
 "kelime":[["apply","başvurmak","f","📝","I want to [apply] for this job.","Bu işe başvurmak istiyorum.",["agree","travel","happen"]], … 40],
 "dugum":[{"ad":"Present perfect continuous","soru":"Ne zamandır yapıyorsun?",
   "kart":[{"b":"Ne işe yarar?","m":"Geçmişte başlayıp hâlâ süren işi, süresiyle birlikte anlatır.","o":[["I have been waiting for an hour.","Bir saattir bekliyorum."],["…","…"]]},
           {"b":"Nasıl kurulur?","m":"have / has + been + fiil-ing. …","o":[…]},
           {"b":"Dikkat!","m":"Türkçede “bekliyorum” dediğimiz için …","y":"I am waiting for an hour.","o":[["I have been waiting for an hour.","…"]]}],
   "madde":[["She [has been working] here since May.","Mayıstan beri burada çalışıyor.",["is working","works","worked"],"since ile başlayıp süren iş: have been + -ing."], … 16],
   "don":[["I started learning English two years ago.","I have been learning English for two years.","“for two years” ile yeniden söyle"], … 3]}, {second knot}],
 "konusma":{"ad":"The first interview","yer":"Bir ofiste, iş görüşmesinde","kim":[["Emma","k"],["Ali","e"]],
   "s":[[0,"Good morning. Please have a seat.","Günaydın. Lütfen oturun."],[1,"…","…"], … 8-12 lines],
   "rol":[[1,["wrong reply A","wrong reply B"]],[5,["…","…"]],[7,["…","…"]]],
   "soru":[["Why does Ali want the job?",["right answer","wrong","wrong"],"kısa Türkçe neden"], … 4]},
 "okuma":{"ad":"English title","adtr":"Türkçe başlık","p":[["English paragraph.","Türkçesi."], … 2-5],
   "soru":[["question",["right","wrong","wrong","wrong"],"kısa Türkçe neden"], … 5],
   "sozluk":{"rare word":"Türkçesi"}},
 "yazma":{"g":"Türkçe görev: ne yazacak","sart":["three","useful","expressions"],"en_az":25,"ornek":"A model answer in English."},
 "hatira":{"e":"🗽","ad":"Özgürlük Anıtı","bilgi":"Şehir hakkında kesin doğru, zamanla değişmeyen tek cümle."}}
```

### kelime (40)
- [word, Turkish meaning, type, emoji, sentence, sentence in Turkish, 3 wrong words].
- Turkish meaning: the most common sense(s) in 1–3 words, matching the sense used in the sentence; verbs as mastar (-mek/-mak); add a short parenthesis only when two words would otherwise share the same Turkish (e.g. "ay (gökteki)"). **No two of the 40 may have the same Turkish meaning.**
- type: f fiil, i isim, s sıfat, z zarf, b bağlaç/edat/other, k kalıp (multi-word).
- emoji: one clear emoji for concrete words, otherwise "". Never a flag. Never a misleading one.
- sentence: natural, useful, something people really say; 3–9 words at A1, up to 11 at A2, 13 at B1, 15 at B2. The target word stands once, in [square brackets]; prefer the dictionary form, an inflected form is fine when natural. For multi-word items bracket the whole phrase; if it is split, choose a sentence where it isn't.
- 3 wrong words: single words/phrases of the same type and form as the target that are **clearly impossible or nonsensical in that sentence** (a teacher would never accept them). Not synonyms, not near misses. Must fit the grammar slot when possible (same part of speech), and not be rare words.

### dugum (2 knots, the grammar points printed for the city)
- "soru": a catchy Turkish question/headline (max 40 characters).
- "kart": exactly 3 cards. Plain, warm, correct Turkish, max 230 characters each "m"; assume the player knows no grammar terms: explain with meaning and pattern. 1–3 examples each ("o"). The third card is always "Dikkat!" with the typical mistake Turkish speakers make; "y" = the wrong sentence (without the correct one it would be confusing, so "o" has the right one). If the knot covers a contrast or several forms, all of them must appear in the cards.
- "madde": exactly 16 sentences practising the knot; cover every form listed in the knot's title (affirmative, negative, question…), from easy to hard, varied subjects and vocabulary from this and earlier cities. [target] = the part that carries the grammar (1–4 words). 3 wrong options: typical learner errors (ideally including what a Turkish speaker would say), **each definitely wrong in that sentence with that Turkish translation**. If a wrong option could be defended in any reading, change it or add context (a time word). Never punctuation-only or spelling-trick differences. 4th field: why, in Turkish, max 110 characters.
- Sentence length: A1 3–8 words, A2 4–11, B1 6–13, B2 7–16.
- Players also rebuild these sentences from word tiles, so word order must be fixed. Avoid sentences with freely movable parts; if another order of exactly the same words is also correct, add a 5th field: a list of those complete alternative sentences (no brackets).
- "don": 3 transformations [given sentence, target sentence, short Turkish instruction]. The instruction must lead to one single correct answer (say which word to use). At A1 simple ones (olumsuz yap, soru yap).

### konusma
- A natural, slightly funny scene that fits the theme and uses the knots and the city's words. 8–9 lines at A1, 10 at A2, 11 at B1, 12 at B2. Two speakers, one "k" (woman) and one "e" (man); names simple (one can be Turkish). Line format [speaker index, English, Turkish].
- "rol": exactly 3 lines (index in "s", all by the same speaker, never line 0) where the player must choose the right reply; 2 wrong replies each that clearly do not fit what was just said.
- "soru": 4 comprehension questions, first option right. A1: question and options in Turkish. A2 and up: in English.

### okuma
- Length: A1 45–70 words, A2 90–120, B1 150–190, B2 220–280. Genres vary: message, email, notice, blog, news story, review, story, short essay. Interesting, with a small surprise or useful fact. No invented facts about real people or companies; no statistics you aren't sure of; fictional characters are fine.
- 5 questions, 4 options, first is right; include main idea, detail, inference and (B1+) meaning of a word in context. Options similar in length. Right answer must follow from the text, wrong ones must be clearly false by the text. A1 questions in Turkish, A2+ in English.
- "sozluk": every word in the reading or the dialogue that the checker lists as unknown, with the Turkish meaning in this context (key = the form as printed, lower case).

### yazma
- "sart": 3 expressions the player must use (from the city's words/knots, short, that can appear exactly as written). en_az: A1 15, A2 25, B1 45, B2 70 words. "ornek" must contain all three sart strings exactly and be at least en_az words.

### hatira
- One souvenir for the city: emoji, Turkish name, and one certain, timeless fact in Turkish. For non-city wrap-ups pick something fitting.

## Language rules
- American spelling; natural modern English; contractions welcome in dialogue. In "madde" and "kelime" prefer straight apostrophes (').
- Only grammar taught up to this city (the script lists it). In cities 1–12 no past tense; before 14 no "did"; etc. Fixed phrases (How are you? Thank you.) are fine.
- Vocabulary: words of this and earlier cities plus basic function words. The checker prints unknown words; replace them with known ones wherever it doesn't hurt naturalness (cities 1–14: strictly).
- Turkish: natural, correct spelling with full Turkish letters (İ ı ğ ş ç ö ü, and â/î only where needed); don't translate word by word. "sen" by default, "siz" in formal scenes.
- Numbers in English sentences as words where short (ten, twenty), so the voice reads them right. No abbreviations, no symbols like & % $ in English strings, no ALL CAPS words, no quotation marks inside kelime/madde sentences.
- Family-friendly and neutral: no alcohol, pork, gambling, dating/sex, smoking, weapons detail, religion comparison, party politics, disputed territories, stereotypes about nations. Bayram and iftar are welcome as ordinary culture.
- Variety: don't reuse the same names, frames or sentences across cities; avoid "Ali goes to school" style. A little humour.

## Work order
1. Print the city, plan, write the file with the Write tool (compact JSON: one word / madde / line per text line).
2. `python3 /home/claude/b2/arac/denetle.py N` → fix every HATA; treat UYARI seriously (unknown words, long sentences).
3. After all your cities pass, reread every madde and every kelime option list once with fresh eyes, asking “could this wrong option also be right?” and “does the Turkish say exactly this?”, and repair.
4. Reply only with: cities done, and anything you are unsure about (max 5 lines).
