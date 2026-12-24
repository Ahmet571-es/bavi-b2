# Reasons and meanings — file `icerik/fNN.json`

"Bavi ve Dolaşık" teaches English (zero → B2) to Turkish adults on the phone. Playtesters said: some tasks tell you that you are wrong but not **why**, and tapped words in stories and gap texts show a dictionary meaning that doesn't fit ("You're fired" → ateş). You close these holes. For each of your cities N run `python3 /home/claude/b2/arac/neden_bak.py N > /tmp/fNN.txt`, read **all** of it, and write **only** `/home/claude/b2/icerik/fNN.json` (two-digit number, UTF-8, one entry per line). Never edit other project files; helper files only in `/tmp/nedenNN/`.

```
{"n":72,
 "gloss":{"m":{"fired":"işten çıkarmak"},"z0":{…},"z1":{…},"pa":{…},"pt":{…}},
 "kur":{"0.7":"…","0.13":"…","1.12":"…","1.13":"…"},
 "bosluk":[["…",… one per gap],["…",…]],
 "cikan":["…","…","…","…"],
 "don":{"0.0":"…","0.1":"…", … all 12 …,"1.5":"…"},
 "alt":{"0.17":["another correct sentence"],"g0.7":["…"]},
 "trm":{"4":"…","12.0":"…"}}
```

## gloss — Turkish shown when a word is tapped
Same rules as before: the dump shows each sentence and under it `word=current Turkish`. Give an override for **every** word whose shown Turkish would mislead or puzzle the learner in this sentence, and for every word marked `?` (unless it's a name). Key = the form exactly as printed before `=`. Value = short natural Turkish, dictionary form, max 45 characters, the meaning **here**. Phrasal verbs and fixed phrases as a whole: `"put":"put … out: söndürmek"`. Fits already → leave it out; inflected forms with the base meaning are fine (went=gitmek). Two different meanings in one text: `"a; b"`. Texts: `m` story, `z0` `z1` gap texts of the two lessons, `pa` `pt` exam texts (only cities 55–84).

## kur, bosluk, cikan, don — the reason, one Turkish line each
Shown after a wrong answer, under the correct sentence. Write **one or two short Turkish sentences, 40–150 characters**, that let the learner understand it and not repeat the mistake: name the thing in the sentence that decides (“three days ago” bitmiş bir zaman; bu yüzden took), or what the tempting wrong option would mean. Concrete words of this very sentence, never a general rule name alone, never "doğru cevap budur", never a repetition of the instruction. Quote English in “…”. Simple everyday Turkish, sen dili, no grammar jargon beyond what the city's lesson itself uses, no dash as punctuation, no parentheses if avoidable.
- `kur`: learner builds the sentence from tiles with two extra wrong tiles → say why the word order is so or why the extra tile doesn't fit.
- `bosluk`: for each gap (options are shown, first is right).
- `cikan`: for each removed sentence of the long reading: which word before or after ties it to this place (cities 31–84; otherwise `[]`).
- `don`: for each of the 12 transformations → what changes and why (what the typical Turkish mistake is).

## alt — correct answers that the game would refuse (optional)
The dump lists the practice sentences and the lesson `kur` sentences with the tiles the learner gets and the alternatives already accepted. Add a full sentence only if it can be built from the offered tiles (using an extra tile or leaving one word out is allowed), is clearly correct, natural, and fits the Turkish shown. E.g. Turkish “Verilerin toplanması üç yıl sürdü.”, target “The collection of the data took three years.” → also “The collection of data took three years.”. Pay attention to noun + noun against “of”, optional the/that, adverb places, and two halves in the other order. Never list something that breaks the very rule being taught. Mostly empty.

## trm — only cities 1–21, optional
Beginners compare the story's Turkish word by word. Where the Turkish line is so free that it teaches a wrong pair (“Nice bread!” = “Taze ekmek!”, “I'm very hungry!” = “Kurt gibi açım!”), give a closer but natural Turkish line. Key = line number in the dump (`12`, or `12.0` for a choice). Leave good ones.

Check: `python3 /home/claude/b2/arac/neden_dene.py N …` → HATA 0. Reread your file once as a strict teacher: is every reason true, and would an adult learner understand it at once? Final reply: at most 4 lines, and name anything in the source files that is really wrong (don't fix it there).
