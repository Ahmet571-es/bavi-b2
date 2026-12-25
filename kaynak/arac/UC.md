# Third version: sixty new B2 cities (85–144)

"Bavi ve Dolaşık" is a published English game for Turkish-speaking teenagers and adults (phone, Turkish interface). It takes them from zero through 84 cities. The owner now says: *too little B2; I want it as close to a real B2 as possible, and more fun.* So there are sixty new cities, all at B2: 85–114 = region **B2.2**, 115–144 = region **B2.3**. The learner arrives here knowing about 5,000 words and all basic B2 grammar. These cities must take him from "just B2" to a **solid, confident B2**: rich natural English, nuance, collocations, long texts, fast listening, own opinions.

`python3 /home/claude/b2/arac/plan3.py N` prints everything about city N: theme, its two knots, its 40 words (4 packs), the genres assigned to it, its line in the story. The full list of cities and knots (so that you don't take away another city's topic): `python3 /home/claude/b2/arac/mufredat.py`.

## Files per city (NN = number, e.g. `c97.json`, `c130.json`, in `/home/claude/b2/icerik/`)
| file | content | spec |
|---|---|---|
| `cNN` | 40 words, 2 knots (3 cards + 16 sentences + 3 rewrites each), dialogue, reading, short writing, souvenir | `arac/YAZAR.md` |
| `gNN` | the 2 lessons, 20 more sentences per knot, gap texts, 3 rewrites, sorting game | `arac/DERS.md` |
| `fNN` | the reasons for g and c (see below) | `arac/NEDEN.md` (only `kur`, `bosluk`, `don`) |
| `hNN` | one reason per sorting card | `arac/AYIR.md` |
| `bNN` | listening, role-play + talk, phrases, long writing, long reading | `arac/BECERI.md` |
| `vNN` | panel listening, matching reading | below |
| `pNN` | exam practice (4 tasks) | `arac/SINAV.md` + below |
| `mNN` | story episode | `arac/MACERA.md` + `dagitim/macera_plan3.md` |
Write **only** the files you were asked for. The specs were written for the first 84 cities; what is said here has priority.

## Changes against the old specs (85–144)
- Level: full B2, natural adult English, no simplified textbook tone. Sentences in `madde` 8–18 words, varied openings, real situations, irony and humor welcome. Vocabulary: B2 and below plus the city's items; a harder word only where the context explains it (readings: list it in `sozluk`). The checker prints unknown words; replace what isn't needed.
- **Knots.** Many knots are contrasts or families (phrasal verbs, idioms, collocations, spoken phrases). For these: group the items, give each family a picture or a logic (what does *up* add? "completion, reaching a point"), show the item in a mini situation, test meaning **and** form **and** what sounds natural. Every item named in the knot title must appear in the lesson, the cards or the sentences; add 3–6 further common ones of the same kind. For spoken-phrase knots the options must differ in function or tone (too rude here, answers something else, contradicts the next sentence), never in taste.
- The lesson must teach something that a learner who already knows the basics doesn't know: nuance, tone, typical Turkish interference, why native speakers choose this form. Explanations in lively, plain Turkish.
- `don` (rewrites) are typed. Write the instruction so that one answer is right, and list every other answer that a strict but fair teacher would accept as a 4th element: `["given","target","talimat",["other correct answer"]]` (leave it out if there is none).
- `cNN.konusma.rol`: the two wrong replies per line are **on the topic** and good English, but clearly wrong right there (tense, logic, politeness, contradicts what comes next). No absurd ones.
- `cNN.yazma`: use the assigned short-writing genre.
- `fNN` = `{"n":NN,"kur":{…},"bosluk":[[8 reasons],[8 reasons]],"don":{"0.0":"…",…,"1.5":"…"}}`. Keys: `kur` = "knot.step" (both from 0) of every `kur` step in the lesson; `don` "0.0"–"0.2" are the three rewrites in cNN, "0.3"–"0.5" the three in gNN, same for "1.x". Write it right after the lesson, while you know why. 40–150 characters each.
- `hNN`: as in AYIR.md.
- `bNN` has **no** `obek` field. `dinleme` 340–430 words (6 questions, 4 notes), faster and more natural than before: hesitation, self-correction, change of plan, a speaker who means more than he says. `uzun` 640–780 words, 6–9 paragraphs. `uzunyazi`: `en_az` 160, model 170–215 words. `rol.uzun.ornek` 120–150 words. Use the assigned genres.
- `pNN` gets a fourth task `secme` (multiple-choice cloze), first in the file after "n":
  `"secme":{"ad":"…","adtr":"…","t":"Text with {1} … {8} gaps.","b":[["right","wrong","wrong","wrong"], … 8],"n":["kısa Türkçe neden" ×8],"tr":"…"}` — 140–170 words. Tests collocation, phrasal verbs, linkers, shades of meaning. The three wrong options are the same part of speech and close in meaning, but **impossible in this gap** for a clear reason (collocation, following preposition, meaning). The reason says why the right one fits and, if useful, why the tempting one doesn't.
- `mNN`: two new speakers and one new key, see `dagitim/macera_plan3.md`.

## `vNN.json` — panel listening and matching reading
```
{"n":97,
 "panel":{"tur":"Podcast","ad":"Everybody Wants a Castle","adtr":"Herkes Bir Kale İster","durum":"Türkçe tek cümle: kim, nerede, ne konuşuyor",
   "kim":[["Nadia","k"],["Owen","e"],["Ruth","k"]],
   "s":[[0,"One to three spoken sentences, at most 55 words.","Türkçesi"], …],
   "kimdi":[["Someone said it was not worth the money.",1,"Türkçe kısa neden, kayıttaki sözü göstererek"], … 7],
   "soru":[["question",["right","wrong","wrong"],"Türkçe neden"], … 4],
   "yakala":[["fair enough","tamam, haklısın (tartışmayı bitirir)"], … 5]},
 "esle":{"tur":"Forum","ad":"Would you do it again?","adtr":"…","giris":"Türkçe tek cümle: bu dört metin ne",
   "metin":[["Marta","text of 110–140 words","Türkçesi"], … 4],
   "soru":[["Which person changed their mind because of a child?",2,"Türkçe neden, metindeki kanıtla"], … 8],
   "sozluk":{"hard word":"Türkçesi"}}}
```
- **panel**: 450–560 words in total, 3–5 speakers, 12–22 turns (five-monologue types: 5 turns of 85–110 words split into `s` entries of at most 55 words with the same speaker index). Real talk: interrupting, agreeing halfway, changing one's mind, irony. Each speaker has a clear, different position and a way of speaking. `kimdi`: 7 statements in other words than the recording; index of the speaker, each speaker at least once; exactly one speaker fits each. `soru`: overall point, attitude, implied meaning, what was decided. `yakala`: 5 useful spoken expressions exactly as heard, with meaning and use.
- **esle**: the four texts share a topic, and share enough details that the learner must read carefully (a word from the question appears in the wrong text, too). 8 questions beginning with "Which person/text/place …", index of the only right text, each text twice (±1). Paraphrase, never copy the words.

## General
Same language rules as in the old specs: American spelling, straight apostrophes in items, no digits or symbols in anything read aloud, no real living people or companies, no invented facts or statistics presented as real, timeless certain facts only, family-friendly and neutral (no alcohol, pork, gambling, dating/sex, smoking, weapons, religion comparison, party politics, disputed places, national stereotypes, medical or legal advice). Turkish: natural, full Turkish letters, not word by word. Names varied and international; don't use Ali, Emma, Sarah, Tom, Ayşe again and again. No text may be generic: each needs one concrete, memorable idea, and texts of one city must not tell the same story twice.
Helper files only in your own folder `/tmp/u3_NN/`.

## Checks (HATA must be 0; take UYARI seriously)
`python3 arac/denetle.py N` (c) · `denetle2.py g N` · `denetle2.py b N` · `denetle2.py m N` · `denetle2.py v N` · `sinav_dene.py N` (p) · `neden3_dene.py N` (f) · `ayir_bak.py dene N` (h) — all in `/home/claude/b2/arac/`.
Then reread every key as a strict examiner: could a wrong option be right? Does the Turkish say exactly this? Is every reason true?
