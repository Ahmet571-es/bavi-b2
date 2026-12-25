# Full B2 practice exams — files `icerik/t1.json` … `t6.json`

"Bavi ve Dolaşık" is an English game (Turkish interface, phone) that leads Turkish learners from zero to B2. Its last part gets six complete practice exams with the task types that are usual in international B2 exams. **All texts, tasks and recordings must be your own original work**: never copy, translate or imitate a published test, and don't mention any exam board. A learner who solves them must get an honest picture: level, length and difficulty have to be those of a real B2 exam, and every key must stand up to a strict examiner. Look at the exam practice that already exists for tone and format of the first four tasks: `/home/claude/b2/arac/SINAV.md` (rules for `acik`, `turet`, `es` apply here too) and `/home/claude/b2/arac/UC.md` (task `secme`).

## File: strict JSON
```
{"n":1,"ad":"Practice Exam One","konu":"Türkçe tek satır: bu denemede hangi konular var",
 "secme":{"ad","adtr","t" with {1}…{8},"b":[[right,wrong,wrong,wrong]×8],"n":[…8],"tr"},
 "acik":{… 8 gaps …}, "turet":{… 8 gaps …}, "es":[… 6 items …],
 "uzun":{"ad":"…","adtr":"…","tur":"novel extract / magazine article / …","p":["paragraph", … 6–8],"soru":[["question",["right","wrong","wrong","wrong"],"Türkçe neden, metindeki kanıtla"], … 6]},
 "bosluk":{"ad":"…","adtr":"…","p":["paragraph with {1} standing where a sentence was removed", …],"c":["sentence 1", … "sentence 6"],"fazla":"one extra sentence","n":["Türkçe neden: hangi söz bağlıyor" ×6]},
 "esle":{"ad":"…","adtr":"…","giris":"English instruction line","metin":[["A name or title","text"], … 4–5],"soru":[["Which person …?",index,"Türkçe neden"], … 10]},
 "d1":[{"durum":"You hear two friends talking about a concert.","s":[["k","text"],["e","text"]],"soru":["What does the woman say about it?",["right","wrong","wrong"],"Türkçe neden"]}, … 8],
 "d2":{"durum":"You will hear …","kim":"k","s":["part of the talk, at most 55 words", …],"not":[["The first boat was made of ____ .",["plastic bottles"]], … 10]},
 "d3":{"durum":"You will hear five people talking about …","s":[["k",["part, at most 55 words","part"]], … 5],"cumle":["statement A", … 8],"c":[index for speaker 1, … 5],"n":["Türkçe neden" ×5]},
 "d4":{"durum":"You will hear an interview with …","kim":[["Interviewer name","e"],["guest name","k"]],"s":[[0,"…"],[1,"at most 55 words"], …],"soru":[["question",["right","wrong","wrong"],"Türkçe neden"], … 7]},
 "yazma":{"deneme":{"soru":"essay question in English","not":["idea one","idea two","(your own idea)"],"ornek":"model essay","tr":"Türkçe kısa görev açıklaması"},
   "secmeli":[{"tur":"E-mail","soru":"task in English","tr":"…","ornek":"model answer"},{…},{…}]},
 "konusma":{"b1":["question", … 6],"b2":[{"durum":"Türkçe","a":"Situation A in one English sentence.","b":"Situation B in one English sentence.","soru":"Compare … and say …","ornek":"model answer, 110–140 words"}],
   "b3":{"soru":"decision question","madde":["five","short","prompts"],"karar":"Now decide which two …","ornek":[["A","…"],["B","…"], … 10–12 short turns]},"b4":[["discussion question","model answer 40–70 words"], … 4]},
 "sozluk":{"hard word":"Türkçesi"}}
```
Lengths (words): secme/acik/turet 145–175 each · uzun 560–680 · bosluk 520–640 (with its sentences) · esle 560–680 altogether · d1 eight extracts of 65–95 · d2 420–500 · d3 five times 85–110 · d4 600–720 · essays/models 150–190 · es as in SINAV.md.

## What makes it good
- **uzun**: a text with a voice and with things between the lines (attitude, irony, change of mind). Questions: at least two on inference/attitude, one on a word or phrase in context, one on reference or the function of a sentence, no two on the same sentence; they follow the order of the text. Wrong options come from the text but are false.
- **bosluk**: every removed sentence is tied by reference and logic to exactly one place; test all 7 sentences in all 6 gaps.
- **esle**: every question fits one text only; at least five questions have a distractor in another text; paraphrase everything.
- **d1**: varied situations (monologues and dialogues), the question asks for feeling, purpose, opinion, detail, function, place, agreement. The right option is never the words that are heard; the wrong ones are mentioned but not true.
- **d2**: notes in the order of the talk; answer 1–3 words exactly as heard; list variants that are also right (["old boat","boat"]…, at most 3); before each answer something plausible but wrong is mentioned.
- **d3**: 8 statements, 5 used; speakers mention things that fit wrong statements.
- **d4**: opinions and reasons, not only facts.
- Spoken texts must sound spoken: contractions, hesitation (sparingly), self-correction, changing direction.
- Position of right options is shuffled by the game: always write the right one first; similar length of options.
- **yazma/konusma** models: strong B2, natural, not C2; the three points of the essay must be treated.
- Topics differ from task to task and from exam to exam (your exam's topic area is given in your assignment).
General rules: American spelling, no digits in anything read aloud (d1–d4) and none in gap texts, straight apostrophes, no real living people or companies, no invented facts presented as real, neutral and family-friendly (no alcohol, pork, gambling, dating, smoking, weapons, religion, party politics, disputed places, national stereotypes). Turkish: natural, full Turkish letters. Reasons in Turkish 40–170 characters and always pointing to the evidence.
Check: `python3 /home/claude/b2/arac/deneme_dene.py N` → HATA 0. Then print it without the keys (`… deneme_dene.py coz N`), take the whole exam cold like a candidate, compare, repair. Write only your own file; helpers in `/tmp/deneme_N/`. Final reply: at most 5 lines with your cold-solve score.
