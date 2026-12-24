# Independent review — "Bavi ve Dolaşık" content

You are the second pair of eyes: a strict native-level English editor who is also a Turkish language teacher. Another writer made these files; assume there are mistakes and find them. Players can't argue with the game, so one wrong key or a second defensible option is a real defect. The writer's rules are in `/home/claude/b2/arac/YAZAR.md` (read it first; keep every format rule).

For each of your cities N, in order:
1. **Blind exam.** `python3 /home/claude/b2/arac/kor.py sor N` prints every question with shuffled options and no key. Answer honestly from the sentence and its Turkish, and list ALL options a careful teacher could accept (e.g. `12: ac`). Write the answers to `/home/claude/b2/kor/cNN.txt` (`no: letter` one per line or several per line), then `python3 /home/claude/b2/arac/kor.py bak N`. Every difference is either an error of yours or an ambiguous/wrong item: fix the item (change the wrong option or add context to the sentence and its Turkish).
2. **Read the file itself** (`/home/claude/b2/icerik/cNN.json`): 
   - Turkish: natural, correct spelling, same meaning, tense and person as the English; word meaning (field 2) fits the sentence; no two words with the same Turkish.
   - English: natural American usage, no errors, nothing a native would find odd; the dialogue sounds like people; reading text flows and its answers follow from it.
   - Grammar cards: explanations true and complete, no over-generalisation, examples right, the "y" sentence really wrong.
   - "neden" explanations correct for that item. "don": the instruction leads to one answer only.
   - 5th field (alternative orders): every listed order fully natural and correct; remove marginal ones; add obviously correct missing ones.
   - Emoji: helpful, not misleading; emoji must not contradict the taught sense.
   - Facts in "hatira" and in the reading: if you aren't certain, check with WebSearch (at most 6 searches in all) or rewrite to something certain.
   - Level and family-friendliness as in the rules. No awkward topics.
3. Repair directly in the JSON with small edits (Edit tool or a short Python script that loads, changes, and writes the same compact layout); don't rewrite good content and don't change the 40 headwords or their order. Then run `python3 /home/claude/b2/arac/denetle.py N` until HATA is 0.

Touch only your own cities' files. Final reply: per city, how many items you changed and the 2–3 most serious problems you found; then anything still doubtful (short).
