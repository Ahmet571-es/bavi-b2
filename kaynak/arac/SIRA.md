# Missing correct word orders

A game for Turkish learners shows a Turkish sentence and shuffled word tiles; the learner rebuilds the English sentence. If they build another correct sentence with the same words, the game must accept it. Your job: find sentences that have another correct, natural order of **exactly the same words** and which the file does not list yet.

Files: `/home/claude/b2/icerik/cNN.json` → `dugum[0..1].madde` (16 each) and `icerik/gNN.json` → `madde[0..1]` (20 each). Item: `["English with [target]", "Turkish", [wrong options], "why", ["alternative full order", …]?]`. Field 5 is optional.

Print them compactly with Python (id, English, Turkish, field 5), read every one and think: can the adverb, time phrase, place phrase, particle (put it off / put off the meeting), linker clause, indirect object, or "both/also/only/never/usually/already" stand somewhere else? Can a question tag along? Can the inverted sentence also be said in plain order with the same tiles ("I have never seen…")? Would a careful American teacher accept it as a translation of this Turkish sentence?

Already accepted automatically, so don't list: moving one whole time/place/linker phrase from the end to the front or back (Yesterday … / … yesterday; When …, … / … when …). Commas, capitals and the full stop don't matter.

Rules
- Add only orders that are clearly correct AND natural AND mean the same as the Turkish. No clumsy or doubtful ones, nothing that defeats the very point being taught (e.g. if the item trains adverb position, don't add a position the lesson calls wrong).
- Exactly the same words, each used the same number of times. No brackets in alternatives. Same end punctuation.
- Skip sentences with two sentences in them or over 14 words.
- Remove a listed alternative only if it is clearly wrong or changes the meaning.
- Change nothing else. Apply edits with a Python script doing exact text replacement of that item's line (files keep one item per text line) so that the layout stays; helper files only in your own folder /tmp/siraNN/.
- Then run `python3 /home/claude/b2/arac/denetle.py NN …` for the c files and `python3 /home/claude/b2/arac/denetle2.py g NN …`: HATA must be 0.

Final reply: at most 4 lines (how many items got new orders in c and g, anything odd).
