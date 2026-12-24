# B2 exam practice — file `icerik/pNN.json` (cities 55–84)

The game has lessons, texts and drills. What is missing is practice in the style of a real B2 "Use of English" paper (the well-known task types, but entirely your own original texts; never copy or imitate a published test). One new stop per B2 city, typed answers, no options to choose from. `python3 /home/claude/b2/arac/sehir.py N` prints city N (theme, knots, 40 words), `python3 /home/claude/b2/arac/eski2.py N` prints the texts that already exist there (don't repeat their topics or plots).

One strict JSON file per city, one entry per line:
```
{"n":66,
 "acik":{"ad":"English title","adtr":"Türkçesi","t":"Text with {1} … {8} gaps.","b":[["which"],"…"],"n":["kısa Türkçe neden", … 8],"tr":"Bütün metnin Türkçesi"},
 "turet":{"ad":"…","adtr":"…","t":"Text with {1} … {8} gaps.","b":[["INVENT","inventions"], … 8],"n":["…" ×8],"tr":"…"},
 "es":[{"a":"First sentence.","k":"UNLESS","b":"Second sentence with one gap ____ .","c":["the answer","another accepted answer"],"n":"kısa Türkçe neden"}, … 6]}
```
- **acik** (open cloze): 140–170 words, an interesting, slightly funny or surprising true-to-life text (article, column, review, letter…). 8 gaps, **one word each**, grammar words mainly: prepositions, articles, relative pronouns, auxiliaries, linkers, "as/than/so/such", "there/it", quantifiers, parts of fixed phrases and phrasal verbs. `b[i]` = list of every word a strict examiner would accept (usually one, at most three). No gap may accept more than three words: rewrite until it's tight. Test eight different points.
- **turet** (word formation): 140–170 words. 8 gaps; `b[i]` = [ROOT IN CAPITALS, "answer", optional second accepted spelling/answer]. Mix: nouns (‑tion, ‑ness, ‑ity, ‑ment, ‑er, ‑th), adjectives, adverbs, at least two negative prefixes (un‑, in‑, im‑, dis‑, ir‑, mis‑), at least one plural or verb form, one with an internal change (strong→strength, high→height, prove→proof, long→length…). The context must make the form and the sense (positive/negative, singular/plural) unmistakable.
- **es** (key word transformations): 6 items. The second sentence must mean the same as the first; the gap takes **two to five words including the key word unchanged**. Cover six different B2 structures (conditionals, wish/if only, passive/causative, reported speech, comparison, inversion, modals of deduction, phrasal verbs, so/such, used to, despite/although, cleft…). `c` = every answer a strict examiner would accept, contractions included (each 2–5 words, contraction counts as two words). `b` must read correctly with every accepted answer.
- `n`: Turkish, max 110 characters, says *why* (structure or meaning), not just the rule's name.
- Vocabulary at most B2; use some of the city's words; American spelling; no digits; no quotation marks problems (use “ ” sparingly). Family-friendly and neutral: no alcohol, pork, gambling, dating/sex, smoking, weapons, religion, politics, disputed places, stereotypes, real living people. Facts must be true or clearly fictional.
- Turkish: natural and correct, full Turkish letters.
- Vary genres and topics across your cities; the city's theme may be used from an unexpected side.

Check: `python3 /home/claude/b2/arac/sinav_dene.py N …` → HATA 0. Then print the tasks without the answers, solve them cold, and ask at every gap "what else could stand here?"; add it to the list or rewrite the sentence. Write only your pNN.json files; helpers in /tmp/sinavNN/. Final reply: at most 3 lines.

---
# Independent review of pNN.json (for reviewers)
Read the rules above. For each file: print the three tasks **without** answers (write a small script), solve all 22 items cold and write down your answers and every other word/phrase you would accept; only then compare with the keys. Repair directly in the file: missing accepted answers (at most three per one-word gap, otherwise tighten the sentence), keys that a strict examiner wouldn't accept, second sentences in `es` that don't mean the same, gaps that give away nothing or are solvable without reading, false facts, unnatural English, stiff or wrong Turkish, explanations that don't explain. The gaps must test at least six different points per text. Run `sinav_dene.py` again (HATA 0). Final reply: at most 5 lines: cold-solve score, number of repairs, worst defect.
