# Meanings on tap — file `icerik/eNN.json` for cities 85–144

In "Bavi ve Dolaşık" (English for Turkish adults, B2) the learner can tap any word in a text and sees its Turkish. By default the dictionary shows the word's first meaning, which is often wrong **in this sentence** ("board" = tahta, although it means a committee; "run" = koşmak, although somebody runs a shop). You repair that, and three smaller things. For each of your cities N run `python3 /home/claude/b2/arac/anlam3.py N > /tmp/e3_N.txt`, read **all** of it in parts, and write **only** `/home/claude/b2/icerik/eNN.json` (e.g. e97.json, e130.json; UTF-8, one text per line). Never edit other project files.

```
{"n":97,
 "gloss":{"o":{"run":"işletmek","put":"put … off: ertelemek","off":"put … off: ertelemek"},"s":{…},"n":{…},"r":{…},"ru":{…},"u":{…},"m":{…},"z0":{…},"z1":{…},"ps":{…},"pa":{…},"pt":{…},"q":{…},"f":{…},"x":{…}},
 "rolalt":[["another natural order of reply 0"],[],…],
 "cikan":["…","…","…","…"],
 "alt":{"0.17":["another correct sentence"],"g0.7":["…"]}}
```
1. **gloss** — for each text an override for **every** word whose shown Turkish would mislead or puzzle the learner in this sentence, and for every word marked `?` (unless it is a name). Key = the form exactly as printed before `=`; value = short natural Turkish in dictionary form, max 45 characters, the meaning **here**. Phrasal verbs, idioms and fixed phrases as a whole on each of their content words: `"put":"put … off: ertelemek"`. Fine as it is → leave it out (inflected forms with the base meaning are fine: went = gitmek). Two different meanings in one text: `"a; b"`. Expect 8–25 overrides per text. Text codes: o reading, s dialogue, n listening, r role-play, ru talk, u long reading, m story, z0 z1 gap texts, ps pa pt exam texts, q panel, f matching texts, x escape room (every third city).
2. **rolalt** — for each of the six role-play replies every other order of **exactly the same words** that is clearly correct, natural and fits; `[]` if none.
3. **cikan** — one Turkish line (40–150 characters) per removed sentence: which word before or after ties it to this place. Quote English in “…”, no dash, no straight quotes.
4. **alt** (optional, mostly empty) — correct full sentences that the game would refuse although they can be built from the offered tiles (leaving one word out or using an extra tile is allowed), natural, fitting the Turkish. Never one that breaks the rule being taught.
Check: `python3 /home/claude/b2/arac/anlam3.py dene N …` → HATA 0. Reread your glosses once: would a learner who taps this word understand the sentence? Final reply: at most 4 lines; name anything in the source files that is really wrong (don't fix it).
