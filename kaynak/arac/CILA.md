# Polish pass — file `icerik/eNN.json`

"Bavi ve Dolaşık" teaches English (zero → B2) to Turkish adults. A playtester found four weaknesses that need a careful human-like eye. For each of your cities N (1–84) run `python3 /home/claude/b2/arac/cila_bak.py N` (long output: redirect to a file and read all of it in parts) and write **only** `/home/claude/b2/icerik/eNN.json` (two-digit number, UTF-8, one entry per line). Never edit other project files. Helper files only in your own folder `/tmp/cilaNN/`.

```
{"n":66,
 "gloss":{"o":{"run":"çalışmak (enerjiyle)","put":"put … out: söndürmek","bill":"fatura"},"s":{…},"n":{…},"r":{…},"ru":{…},"u":{…}},
 "rolalt":[["another natural order of reply 0",…],[],…],
 "rolyan":{"5":["plausible but wrong reply","another"],"7":[…],"9":[…]},
 "donalt":{"0.0":["another fully correct answer"],"1.4":[…]}}
```

## 1 gloss — the Turkish shown when the learner taps a word in a text
The dump shows every sentence and under it `word=current Turkish`. The current Turkish is the word's first dictionary meaning, so it's often wrong *in this sentence* (board=tahta where it's a sign; free=ücretsiz where it's empty; run=koşmak where a machine runs; right=sağ in "right now"; just, still, even, well, like, mean, kind, light, last, turn, get, take, hard, close…). For each text give an override for **every** word whose shown Turkish would mislead or puzzle the learner here, and for every word marked `?` (unless it's a name). Rules:
- Key = the word form exactly as printed before `=`. Value = short natural Turkish in dictionary form (max 45 characters), the meaning in this sentence. For phrasal verbs and fixed phrases give the whole: `"put":"put … out: söndürmek"`, `"out":"put … out: söndürmek"`; `"no":"no wonder: şaşmamalı"`.
- Fine as it is → leave it out. A gloss is fine when a learner reading it understands the sentence. Expect 10–25 overrides per text at B1–B2, 3–10 at A1. Inflected forms with the base verb's meaning are fine (went=gitmek).
- Same word twice in one text with different meanings: `"a; b"`.

## 2 rolalt — replies the learner builds from word tiles
For each role-play reply list every other order of **exactly the same words** that is clearly correct, natural and fits the cue (adverbs, time phrases, clause order, "whereas/because/if" halves swapped, "To be honest" at the end …). Same words, same number. `[]` if none. One list per reply, in order.

## 3 rolyan — wrong replies in the conversation
Lines marked `*` are the learner's lines; two wrong replies are offered with the right one. Many are absurdly off topic ("The museum opens at nine"), so nobody has to think. Replace the off-topic ones: each wrong reply must be on the topic of the conversation and good English, but clearly wrong right here, because of the tense, the person, the logic (answers another question), politeness, or because it contradicts what was said or what comes next. No careful learner may be able to defend it, given the previous and the next line. Level: at most this city's level; about the same length as the right line. At A1 (1–14) simple ones: answers a different question about the same topic. Leave out lines whose two wrong replies are already good.

## 4 donalt — rewriting tasks
Shown: given sentence → target | Turkish instruction.
- Cities 1–30 (word tiles): other correct orders of exactly the target's words.
- Cities 31–84 (typed): every other answer a strict but fair teacher would mark right for this instruction: other word orders, optional commas don't matter, optional "that", who/that, contractions are already accepted; include synonyms only if the instruction doesn't exclude them. 0–4 per item, full sentences with punctuation. If a linker needs a full stop or semicolon before it (however, nevertheless, on the other hand, therefore…), never list a version with a comma there.
Leave out items without alternatives.

Check with `python3 /home/claude/b2/arac/cila_dene.py N …` → HATA 0. Then reread your file once as a strict teacher. Final reply: at most 4 lines, and name anything in the source files that is really wrong (don't fix it there).
