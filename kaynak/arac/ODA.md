# Escape rooms — file `icerik/xNN.json` (cities 87, 90, 93, … 144)

"Bavi ve Dolaşık" is an English game for Turkish teenagers and adults on the phone. In every third city of the new B2 regions the friends are locked in a room. **The only way out is to understand English**: read a note exactly, hear what a recording implies, see through a liar, follow an instruction with an "unless" in it. The owner wants two things: real B2 practice and *real fun*. So: a proper escape room, with objects to explore, clues that belong together, a surprise, and the good feeling of having worked it out. Not a quiz with a lock painted on it.

Read first: `/home/claude/b2/dagitim/macera_plan3.md` (whole saga; your rooms are marked "**Room N**", the result after "→" must be told in `cikis`) and, for the voices of the characters, `/home/claude/b2/dagitim/macera_plan.md`. Material of the city: `python3 /home/claude/b2/arac/plan3.py N` (use the two knots and the city's words wherever they fit; the knots should decide at least two of the locks).

## File: strict JSON
```
{"n":87,"ad":"The Room Above the Harbor","adtr":"Limanın Üstündeki Oda",
 "motif":{"ad":"The Hint","adtr":"İma","e":"💡","soz":"People rarely say what they need. Listen again.","tr":"…"},
 "duvar":"tas",
 "giris":[["bavi","The door just closed. By itself.","Kapı kapandı. Kendi kendine.","kork"], … 4–6 lines],
 "esya":[
  {"id":"mektup","e":"✉️","ad":"a letter on the floor","adtr":"yerde bir mektup","x":20,"y":78,"tip":"not","m":"English text","tr":"Türkçesi"},
  {"id":"radyo","e":"📻","ad":"…","adtr":"…","x":66,"y":40,"tip":"ses","kim":"e","m":"what the recording says","tr":"…"},
  {"id":"pencere","e":"🪟","ad":"…","adtr":"…","x":50,"y":20,"tip":"bak","m":"what you see, one to three English sentences","tr":"…"},
  {"id":"sandik","e":"🧰","ad":"a chest","adtr":"…","x":35,"y":70,"tip":"kilit","k":0},
  {"id":"anahtar","e":"🗝️", … ,"gizli":true,"tip":"not", …}],
 "kilit":[{"tur":"saat", …}, … 5 or 6 locks, the last one is the door],
 "cikis":[["tangle","…","…"], … 5–8 lines],
 "sure":14}
```
**esya**: 9–13 objects. `x`,`y` = position of the center in percent (x 8–92, y 14–88; objects at least 15 apart in x or 13 apart in y; heavy things stand on the floor y > 58, pictures and clocks hang on the wall y < 50). `e` = one emoji that exists in Microsoft's Fluent set (the checker tells you); no two equal. Types: `not` (something to read, 15–90 words: letter, diary page, label, timetable, recipe, rules, receipt), `ses` (a recording, 35–110 words, `kim` "k" woman / "e" man or a speaker key like kemal, flatt, crumb), `bak` (what you see; 5–45 words), `kilit` (opens lock number `k`). `gizli: true` = appears only after a lock has been solved. At least one object is a red herring with a joke. Objects speak good B2 English with personality; total English of all objects 420–650 words.
**kilit**: each lock is an object:
```
{"tur":"saat","yon":"The clock has stopped. Set it to the hour when the guests really left.","yontr":"…",
 "c":"4:35","gerek":["mektup","radyo"],
 "ipucu":["very light nudge (Turkish)","points to the right object and word","almost gives it away"],
 "tuzak":{"5:25":"“twenty-five to five” beşe yirmi beş var demektir, beşi yirmi beş geçe değil."},
 "neden":"Türkçe açıklama: İngilizcedeki hangi söz nasıl bu cevaba götürdü (80–260 harf)",
 "ac":["anahtar"],"cikti":["The clock strikes. A drawer slides open.","Saat çalıyor. Bir çekmece açılıyor."]}
```
Types and their own fields:
- `sayi` — `"c":"417"` (2–5 digits; keypad)
- `kelime` — `"c":["thread"]` (one English word, 3–12 letters; list every defensible answer, at most 3)
- `saat` — `"c":"4:35"` (twelve-hour clock, five-minute steps)
- `sira` — `"k":[["Card text","Türkçesi"], … 5–6]` written in the right order; the player sees them shuffled. Only one order may be possible.
- `sec` — `"k":[["🔴","the red wire","kırmızı tel"], … 4–6]`, `"c":2` (index of the right one): a logic puzzle in language ("unless", "either … or", "the one that is neither …").
- `salter` — `"k":[["the lamp by the window","pencere yanındaki lamba",1],["…","…",0], … 4–6]`: switches on (1) or off (0), then a lever.
- `esle` — `"k":[["get cold","feet"], … 5–6]`: halves that belong together, each pair unique.
- `yalan` — `"k":[["Marco","What he says.","Türkçesi"], … 4]`, `"c":1`: who lies / who is meant / who is the owner; must be provable from the objects.
- `yol` — a map: `"g":[5,5]` (columns, rows), `"nesne":[["🌳",1,2],["⛲",3,0], … 5–8]` (emoji, column, row from 0, top left), `"bas":[0,4]` (start), `"yuz":"n"` (facing n/e/s/w at the start), `"c":[3,1]`: the player follows directions from a note or recording and taps the target square. The directions must work out exactly; walk them yourself on paper.
- `cumle` — `"c":"The door sentence.","ek":["extra","tiles"],"alt":["other correct order"]`: builds a sentence from tiles.
Rules for locks:
- 5 or 6 locks, at least 5 different types, the last one (the door) is a `cumle` or `kelime` that expresses the motif. 
- At least one lock needs **two** objects combined; at least one can only be solved by **listening**; at least one plays with a typical misunderstanding of Turkish speakers (time expressions, "hardly", false friends, "until/by", double meanings …) and has a `tuzak` for it.
- `gerek` = ids of the objects that hold the clue. They must be visible when the lock can be opened: either from the start or through the `ac` of an earlier lock. Not everything is visible at the start: 2–4 objects appear later. Several locks may be open at the same time; the door needs all others.
- `tuzak`: 1–3 typical wrong answers with an explanation that teaches (for `sayi`, `saat`, `kelime`: the wrong input; for `sec`, `yalan`: the index as a string; omit for the other types).
- The answer must follow from the English with certainty; no guessing, no knowledge of the world beyond school. Never write the answer openly anywhere. Test: cover the solution and solve the room yourself, writing down each step; then ask where else a careful solver could end up, and close that door.
- `yon` is English, at most 25 words.
**giris/cikis**: `[speaker, English, Turkish, mood?]`; speakers anlat bavi tangle fuzz mina kemal linnet pip flatt crumb; mood gul kork kiz uz sas. 4–24 words per line. The exit tells what happens to the motif as given in the plan (rescued/lost …), funny or touching, and ends with a pull towards the next city.
City 144 is the finale of the whole game: `cikis` has 18–24 lines and tells the ending in the plan completely; take your time, make it the best scene of all (the sentence “I don't understand you yet. Please, tell me more.” is the door lock, spoken by the player).
**duvar** (look of the room): tas, ahsap, cini, mahzen, gemi, cadir, sahne, gok, beyaz, bahce. **sure**: minutes for the best result, 10–18.

## Language
B2, American spelling, natural, witty; no digits in `m`, `yon`, `giris`, `cikis` and card texts (write "half past six"; the locks have the digits). Turkish natural and correct with full Turkish letters. In English lines the names are Tangle, Fuzz, Mr. Flatt, Crumb, Linnet, Pip; in Turkish Dolaşık, Unutkan, Ütü Bey, Kırıntı, Linnet, Çıtçıt. No religion, politics, alcohol, weapons, horror; real facts about places must be certain.

Check: `python3 /home/claude/b2/arac/oda_dene.py N …` → HATA 0. Then solve each room cold once more from the printed version (`python3 /home/claude/b2/arac/oda_dene.py coz N` prints it without solutions) and repair. Write only your xNN.json files; helpers in `/tmp/oda_NN/`. Final reply: at most 5 lines.
