# Skills — "Bavi ve Dolaşık", version 2 (file `icerik/bNN.json`)

Listening, speaking, guided writing for every city; plus long reading, long writing and 30 extra words for B1–B2 cities (31–84). Goal: bring the learner as close to a real B2 as a game can. `python3 /home/claude/b2/arac/sehir.py N` prints city N; `python3 /home/claude/b2/arac/eski2.py N` prints the dialogue, reading and writing task that already exist (don't repeat their topic or plot) and, for B1–B2, the 30 extra words to teach.

## File: strict JSON, one line per text line
```
{"n":31,
 "dinleme":{"tur":"Radyo programı","ad":"The Night Shift","adtr":"Gece Vardiyası","kim":[["Laura","k"],["Mr. Park","e"]],
   "s":[[0,"English, one breath of speech, at most 45 words.","Türkçesi"], …],
   "soru":[["question",["right","wrong","wrong"],"kısa Türkçe neden"], … ],
   "not":[["He starts work at ____.","midnight"], … ]},
 "rol":{"ad":"Türkçe başlık","yer":"Türkçe durum: kimsin, ne istiyorsun","kim":["Laura","k"],
   "s":[["What the other person says.","Türkçesi","Türkçe yönerge: ne söyleyeceksin","A model answer.","Türkçesi",["key","words"]], … ],
   "uzun":{"konu":"Türkçe konuşma görevi","plan":["1. adım","2. adım","3. adım"],"kalip":[["To begin with, …","Öncelikle…"], … 4],"ornek":"Model talk in English.","tr":"Türkçesi"}},
 "kalip":[["useful phrase for the existing writing task","Türkçesi"], … 5],
 "uzunyazi":{"tur":"Resmî e-posta","g":"Türkçe görev","plan":["paragraf 1: …","…"],"kalip":[["I am writing to…","… için yazıyorum"], … 8],"sart":["three","exact","expressions"],"en_az":90,"ornek":"Model text"},
 "uzun":{"tur":"Dergi yazısı","ad":"English title","adtr":"Türkçe başlık","p":[["paragraph","Türkçesi"], …],
   "soru":[["question",["right","wrong","wrong","wrong"],"Türkçe neden"], … 6],
   "cikan":[[1,"A sentence copied exactly from paragraph index 1."],[2,"…"],[3,"…"],[4,"…"]],"fazla":"One extra sentence on the topic that fits none of the four places.",
   "sozluk":{"hard word":"Türkçesi"}},
 "obek":[["carry out","yürütmek","f","","They [carried out] a small survey.","Küçük bir anket yürüttüler.",["carried away","looked after","turned down"]], … 30]}
```
A1–A2 cities (1–30) have only `dinleme`, `rol` (without `uzun` part), `kalip`.

### dinleme
Real-life listening, a different genre each time: announcement, voicemail, weather report, radio ad, tour guide, recipe, phone call, news, interview, podcast, short lecture, meeting, lost-property call, sports commentary, audio diary. 1–2 speakers (mostly one). Length in words: A1 45–75, A2 90–125, B1 190–240, B2 290–370. Spoken style, natural fillers sparingly ("well", "you know"), something surprising or useful in it.
`soru`: A1 4 (question and options in Turkish), A2 4, B1 5, B2 6 (English): main idea, detail, attitude, inference. Wrong options must use words that are heard, but be clearly false. `not`: note completion, A1–A2 3, B1–B2 4: a sentence with ____ whose answer is 1–3 words **exactly as heard** (no digits; a number is written as a word), only one possible answer. Notes follow the order of the recording, and don't repeat what a question gives away.

### rol
The learner speaks with a microphone. The other person speaks, the learner gets a Turkish cue and answers. Turns: A1 4, A2 5, B1 6, B2 6. Model answers: A1 3–7 words, A2 5–10, B1 7–14, B2 10–20; they use the city's knots and words. The cue tells the content, not the wording ("Ona iki gecelik oda istediğini söyle"). 2–4 key words = content words that any good answer to that cue would contain (lower case, as in the model). The scene must stay logical when the model answers are given. A small comic turn is welcome.
`uzun` (B1–B2): a one-minute talk. Plan 3–4 steps, 4 phrases, model B1 70–90 words, B2 110–140.

### kalip / uzunyazi
`kalip`: 5 phrases that help with the **existing** writing task of the city. `uzunyazi`: exam-style writing, genres rotate: formal e-mail, informal e-mail, story, article, review, report, opinion essay, for-and-against essay, proposal, letter of application/complaint. en_az: B1 90, B2 140; model: B1 100–130 words, B2 160–190, in paragraphs separated by \n\n, containing the three `sart` strings exactly; 8 phrases useful for this genre. The plan has one entry per paragraph (Turkish, says what goes in).

### uzun (long reading)
B1 320–400 words, B2 540–660, 5–8 paragraphs. Genres rotate: magazine article, travel story, short story, interview, science explained, opinion column, biography of an **invented** person, letter, review. Truly interesting, well built, with a voice; no filler, no lists of platitudes. Facts must be certain (timeless general knowledge); no statistics, no claims about living people or companies.
6 questions, 4 options of similar length, right first: main idea, detail, inference, writer's attitude, reference ("it" in paragraph 3), meaning in context. `cikan`: 4 sentences from different paragraphs, none of them the first sentence of the text; each must clearly belong to its place through reference words or logic, and to no other gap. `fazla` is a tempting extra. The learner sees the text with 4 gaps and 5 sentences, so check every sentence in every gap.

### obek (30 extra words and phrases)
Exactly the 30 items printed for the city, in that order. Format and rules as in the main vocabulary: [item, Turkish (1–3 words, the sense used), type f/i/s/z/b/k, emoji or "", sentence with the item in [brackets] (max 14 words B1, 16 B2), Turkish sentence, 3 wrong options of the same form that are impossible in that sentence]. No two of the city's 30 may share a Turkish meaning.

## Language rules
- American spelling, natural spoken/written English, straight apostrophes, no digits or symbols in anything that is read aloud (write twenty past six). Grammar only up to this city; vocabulary: this and earlier cities; words above that only where the context helps, listed in `sozluk` (readings). The checker prints unknown words.
- Turkish natural and correct with full Turkish letters, not word by word.
- Family-friendly and neutral: no alcohol, pork, gambling, dating/sex, smoking, weapons, religion comparison, politics, disputed territories, stereotypes; no medical or legal advice presented as fact.
- Vary names (Turkish and international), situations, openings. Nothing generic: every text needs one concrete, memorable idea.

## Work order
1. Per city: print the material, plan, write with the Write tool.
2. `python3 /home/claude/b2/arac/denetle2.py b N` → fix HATA, take UYARI seriously.
3. Reread as a strict examiner: is every key right and every distractor false by the text; is each note answer unique and heard exactly; does each removed sentence fit only one gap; does the Turkish sound Turkish?
4. Final reply: cities done, doubts (max 5 lines). Touch only your own files.
