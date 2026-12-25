# 2,400 words for sixty new B2 cities (85–144)
File to write: `/home/claude/b2/dagitim/yeni3.json` = {"85":[40 items], …, "144":[40 items]}.
`python3 /home/claude/b2/arac/mufredat.py | sed -n '86,145p'` prints the sixty cities: number, level, name, Turkish theme, knot 1, knot 2 (the English hints for the theme are in `/home/claude/b2/arac/mufredat.py`, lists B2B and B2C).
Learners are Turkish adults on the way from B2 entry to a solid B2. They already know 4,980 words and phrases: `/home/claude/b2/dagitim/ogretilen.json` (all), `ogretilen_obek.txt` (the multi-word ones). Pool of not yet taught B1–B2 words, by frequency: `/home/claude/b2/dagitim/kalan3.txt` (word, level, part of speech; it contains unsuitable words, skip them).

Each city: 40 items = 4 packs of 10, in this order:
- pack 1: ten single words of the city's theme (nouns, verbs, adjectives mixed)
- pack 2: eight more single words useful for an adult B2 learner (not necessarily the theme; high in the pool; also verbs/adverbs/adjectives, abstract nouns) + two theme collocations
- pack 3: ten multi-word items that belong to the city's two knots (its phrasal verbs, idioms, fixed phrases, collocations). If the knot's own examples are already taught, take other good ones of the same kind. If a knot is pure grammar, take phrases that typically occur with it.
- pack 4: ten collocations, phrasal verbs or set phrases for the theme, of the kind that makes a B2 text sound natural (verb + noun, adjective + noun, adverb + adjective, preposition phrases)
So 18 single words + 22 multi-word items. Single words: prefer the pool; about a third may come from outside it if they are clearly useful upper-B2 words for the theme (e.g. sustainable, negotiate, reluctant … if not yet taught). Nothing rare, technical, literary or archaic; no C2.

Rules: American spelling, lower case (except proper adjectives), dictionary form (verbs in the base form, no "something/someone" unless it is indispensable, then "sb"/"sth" are forbidden too: choose another item), multi-word items 2–6 words. No item twice in the whole file; none already taught (compare with ogretilen.json, lower case, and also avoid trivial variants of taught items: plural, -ing form, the same phrase with "a"). In one city no two items that have the same Turkish translation. No sex, alcohol, drugs, gambling, weapons, war, religion, party politics, slurs, brand names, contractions.
Verify by script: 60 cities × 40, 18 single + 22 multi-word (pack 1: 10 single; pack 2: 8 single + 2 multi; packs 3 and 4: multi), no duplicates, nothing already taught. A hyphenated word counts as single. Read your list once more as a teacher: is each item worth learning at B2, natural, and in the right city? Final reply: at most 3 lines.
