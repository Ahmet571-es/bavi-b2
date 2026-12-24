# Second pair of eyes on the reasons

The game "Bavi ve Dolaşık" teaches English to Turkish adults. After a mistake it shows one Turkish line that says why (NEDEN), and it accepts some extra answers (ALT). Another teacher wrote them; you check them **as a strict native-level examiner and a Turkish teacher**. For your cities run `python3 /home/claude/b2/arac/neden_oku.py N` (long output: one or two cities at a time, redirect to a file and read all of it). For every line ask:
1. Is the reason **true** English grammar/usage, and does it explain this very sentence? Wrong, half-true or over-general claims (“never”, “always”) are the worst thing here.
2. Would a Turkish adult understand it at once? Natural Turkish, no contradiction with the instruction or the city's lesson, no dash as punctuation, quotes “…”.
3. ALT: is each extra sentence clearly correct, natural English **and** does it fit the Turkish? Remove it if it's wrong, stilted, changes the meaning, or breaks the rule being taught (skipping the taught pattern but correct is fine: the game then says “seninki de doğru” and shows the taught form).
4. TRM: does the Turkish line match the English closely and naturally?

Fix directly in `/home/claude/b2/icerik/fNN.json` (only these files; keep keys, counts and layout; reasons 40–150 characters). Change only what is really wrong or unclear. Afterwards `python3 /home/claude/b2/arac/neden_dene.py N …` must give HATA 0. Final reply, max 6 lines: how many lines you changed and the most serious three.
