/* Yazı doktorunu dener. Çalıştır: node arac/doktor_dene.js [ayrinti]
   1) Derlem: oyunun bütün doğru İngilizcesi (dersler 1–144, sınavlar t, p, v, x, oda, hikâye, örnek yazılar). Her uyarı yanlış alarmdır, 0 beklenir.
   2) Alıştırmalardaki yanlış seçeneklerin ne kadarı yakalanıyor (yalnız bilgi).
   3) Kalıcı listeler: arac/doktor_yanlis.txt, doktor_dogru.txt, doktor_dogru2.txt, yazi_derlem*.json ve bu dosyadaki B2 listeleri.
   Yanlış alarm ya da beklenmeyen kaçak varsa çıkış kodu 1 olur. */
const fs = require('fs'), D = require('/home/claude/b2/oyun/doktor.js'), { doktor, bicim, yukle } = D, KOK = '/home/claude/b2/', B = KOK + 'icerik/', T = new Map();
yukle(JSON.parse(fs.readFileSync(KOK + 'veri_dil.json', 'utf8')));
const iki = n => String(n).padStart(2, '0'), J = f => { try { return JSON.parse(fs.readFileSync(B + f, 'utf8')); } catch (e) { return null; } };
const TR = x => { const k = x.split(/\s+/); return k.filter(w => /^[^A-ZÇĞİÖŞÜ]*[çğışöü]/.test(w)).length / k.length > .1; }; /* Türkçe satırlar derleme girmez */
const e = (k, x) => { if (typeof x !== 'string') return; x = x.replace(/[\[\]]/g, '').trim(); if (/[a-z]/i.test(x) && !TR(x) && !T.has(x)) T.set(x, k); }, dol = (t, L) => t.replace(/\{(\d)\}/g, (_, i) => L[i - 1] ?? '');
const D0 = x => x || [], dol2 = q => q[0].replace(/_{3,}( (?=[.,!?]))?/, [].concat(q[1])[0]);

/* ---- 1. derlem ---- */
for (let n = 1; n <= 144; n++) { const oku = h => J(h + iki(n) + '.json'), c = oku('c'), b = oku('b'), g = oku('g'), m = oku('m'), f = oku('f'), ee = oku('e'), p = oku('p'), v = oku('v'), x = oku('x');
  if (c) { e(n + '.yazma', c.yazma?.ornek); D0(c.okuma?.p).forEach(q => e(n + '.okuma', q[0])); D0(c.konusma?.s).forEach(s => e(n + '.konusma', s[1])); D0(c.kelime).forEach(k => e(n + '.kelime', k[4]));
    D0(c.dugum).forEach(d => { D0(d.madde).forEach(q => { e(n + '.madde', q[0]); D0(q[4]).forEach(y => e(n + '.maddealt', y)); }); D0(d.kart).forEach(q => D0(q.o).forEach(o => e(n + '.kart', o[0]))); D0(d.don).forEach(q => { e(n + '.don', q[0]); e(n + '.don', q[1]); }); }); }
  if (b) { D0(b.dinleme?.s).forEach(s => e(n + '.dinleme', s[1])); D0(b.dinleme?.not).forEach(q => e(n + '.not', dol2(q))); D0(b.rol?.s).forEach(s => { e(n + '.rol', s[0]); e(n + '.rol', s[3]); }); e(n + '.dakika', b.rol?.uzun?.ornek); e(n + '.uzunyazi', b.uzunyazi?.ornek); D0(b.uzun?.p).forEach(q => e(n + '.uzun', q[0])); D0(b.uzun?.cikan).forEach(q => e(n + '.cikan', q[1])); e(n + '.fazla', b.uzun?.fazla); D0(b.obek).forEach(q => e(n + '.obek', q[4])); }
  if (g) { D0(g.madde).flat().forEach(q => { e(n + '.gmadde', q[0]); D0(q[4]).forEach(y => e(n + '.gmaddealt', y)); }); D0(g.don).flat().forEach(q => { e(n + '.gdon', q[0]); e(n + '.gdon', q[1]); }); D0(g.bosluk).forEach(q => e(n + '.gbosluk', dol(q.t, q.b.map(y => y[0]))));
    D0(g.ders).forEach(L => L.forEach(a => { const k = n + '.ders'; if (a[0] === 'anlat') D0(a[2]).forEach(o => e(k, o[0])); if (a[0] === 'kesfet' || a[0] === 'ozet') D0(a[2]).forEach(o => e(k, o[0])); if (a[0] === 'sor') e(k, a[1]); if (a[0] === 'durum') e(k, a[2][0][0]); if (a[0] === 'dolasik') e(k, a[4]); if (a[0] === 'kur') { e(k, a[2]); D0(a[4]).forEach(y => e(k, y)); } })); }
  if (m) { D0(m.s).forEach(s => { if (s[0] === '?') D0(s[2]).forEach(a => { e(n + '.macera?', a[0]); e(n + '.macera?', a[3]); }); else if (s[0] !== 'fon' && s[0] !== 'ses') e(n + '.macera', s[1]); }); if (n > 14) D0(m.soru).forEach(q => { e(n + '.msoru', q[0]); D0(q[1]).forEach(y => e(n + '.msoru', y)); }); }
  if (f) { e(n + '.f', f.q?.metin); D0(f.q).forEach?.(q => e(n + '.f', q.metin)); Object.values(f.alt || {}).flat().forEach(y => e(n + '.falt', y)); }
  if (ee) { e(n + '.e', ee.q?.metin); Object.values(ee.donalt || {}).flat().forEach(y => e(n + '.donalt', y)); Object.values(ee.alt || {}).flat().forEach(y => e(n + '.ealt', y)); D0(ee.rolalt).flat().forEach(y => e(n + '.rolalt', y)); }
  if (p) sinav(n + '.p', p);
  if (v) { D0(v.panel?.s).forEach(s => e(n + '.panel', s[1])); D0(v.panel?.kimdi).forEach(q => e(n + '.panel', q[0])); D0(v.panel?.soru).forEach(q => { e(n + '.panel', q[0]); D0(q[1]).forEach(y => e(n + '.panel', y)); }); D0(v.esle?.metin).forEach(q => e(n + '.vesle', q[1])); D0(v.esle?.soru).forEach(q => e(n + '.vesle', q[0])); }
  if (x) { [...D0(x.giris), ...D0(x.cikis)].forEach(q => e(n + '.oda', q[1])); e(n + '.oda', x.motif?.soz); D0(x.esya).forEach(q => { e(n + '.oda', q.m); }); D0(x.kilit).forEach(q => { e(n + '.oda', q.yon); e(n + '.oda', q.c); D0(q.alt).forEach(y => e(n + '.oda', y)); e(n + '.oda', D0(q.cikti)[0]); if (q.tur === 'sira') D0(q.k).forEach(y => e(n + '.oda', y[0])); }); } }
function sinav(k, p) { if (p.secme) e(k + '.secme', dol(p.secme.t, p.secme.b.map(x => x[0]))); if (p.acik) e(k + '.acik', dol(p.acik.t, p.acik.b.map(x => x[0]))); if (p.turet) e(k + '.turet', dol(p.turet.t, p.turet.b.map(x => x[1]))); D0(p.es).forEach(q => { e(k + '.es', q.a); q.c.forEach(y => e(k + '.es', q.b.replace(/_{3,}/, y))); }); }
for (let n = 1; n <= 6; n++) { const t = J(`t${n}.json`), k = 't' + n; if (!t) continue; sinav(k, t); t.uzun.p.forEach(x => e(k + '.uzun', x)); t.uzun.soru.forEach(q => { e(k + '.uzunsoru', q[0]); q[1].forEach(y => e(k + '.uzunsoru', y)); }); t.bosluk.p.forEach(x => e(k + '.bosluk', dol(x, t.bosluk.c))); t.bosluk.c.forEach(x => e(k + '.bosluk', x)); e(k + '.bosluk', t.bosluk.fazla);
  e(k + '.esle', t.esle.giris); t.esle.metin.forEach(x => e(k + '.esle', x[1])); t.esle.soru.forEach(x => e(k + '.esle', x[0])); t.d1.forEach(q => { e(k + '.d1', q.durum); q.s.forEach(s => e(k + '.d1', s[1])); e(k + '.d1', q.soru[0]); q.soru[1].forEach(y => e(k + '.d1', y)); }); e(k + '.d2', t.d2.durum); t.d2.s.forEach(x => e(k + '.d2', x)); t.d2.not.forEach(q => e(k + '.d2', dol2(q)));
  e(k + '.d3', t.d3.durum); t.d3.s.forEach(q => q[1].forEach(x => e(k + '.d3', x))); t.d3.cumle.forEach(x => e(k + '.d3', x)); e(k + '.d4', t.d4.durum); t.d4.s.forEach(x => e(k + '.d4', x[1])); t.d4.soru.forEach(q => { e(k + '.d4', q[0]); q[1].forEach(y => e(k + '.d4', y)); });
  e(k + '.deneme', t.yazma.deneme.ornek); e(k + '.deneme', t.yazma.deneme.soru); t.yazma.secmeli.forEach(q => { e(k + '.secmeli', q.ornek); e(k + '.secmeli', q.soru); }); const K = t.konusma; K.b1.forEach(x => [].concat(x).forEach(y => e(k + '.b1', y))); K.b2.forEach(q => { e(k + '.b2', q.a); e(k + '.b2', q.b); e(k + '.b2', q.soru); e(k + '.b2', q.ornek); }); e(k + '.b3', K.b3.soru); e(k + '.b3', K.b3.karar); K.b3.ornek.forEach(x => e(k + '.b3', x[1])); K.b4.forEach(x => { e(k + '.b4', x[0]); e(k + '.b4', x[1]); }); }
const sat = f => fs.readFileSync(KOK + 'arac/' + f, 'utf8').split('\n').filter(Boolean); sat('doktor_dogru2.txt').forEach(x => e('dogru2', x)); for (const f of ['yazi_derlem1.json', 'yazi_derlem2.json']) JSON.parse(fs.readFileSync(KOK + 'arac/' + f, 'utf8')).dogru.forEach(x => { e(f, x); });

/* Metnin kendisi bilerek kuralsızsa (başkasının yanlışını anlatan ders, gazete başlığı): [anahtarın başı, uyarıda geçen söz, neden] */
const BILEREK = [['83.macera', 'discuss about', 'hikâyede kendi cümlesinden kuşkulanan biri'], ['106.', 'pen the television', 'ders yanlış arkadaşları anlatıyor'], ['106.', 'pened the television', 'aynı ders'], ['106.', 'ccording to me', 'aynı ders'], ['106.', 'make sports', 'aynı ders'], ['106.', 'making sports', 'aynı ders'], ['106.', 'angry to people', 'aynı ders'], ['115.madde', 'in supermarket', 'gazete başlığı']];
let alarm = 0, bilerek = 0; const S = {};
for (const [t, k] of T) for (const u of doktor(t)) { if (BILEREK.some(([a, s]) => k.startsWith(a) && u.includes(s))) { bilerek++; continue; } alarm++; const m = u.split('”: ').pop(), a = u.slice(1, u.indexOf('”')).slice(0, 14), i = Math.max(0, t.replace(/[’‘]/g, "'").toLowerCase().indexOf(a.toLowerCase())); (S[m] = S[m] || []).push(`${k} ${u.split('”: ')[0]}” ← ${t.slice(Math.max(0, i - 45), i + 60).replace(/\n/g, '/')}`); }
console.log(`doğru metin ${T.size}, kelime ${[...T.keys()].reduce((a, t) => a + t.split(/\s+/).length, 0)}, yanlış alarm ${alarm} (bilerek kuralsız ${bilerek})`); for (const m in S) console.log(S[m].length, m, '\n    ', S[m].join('\n     '));

/* ---- 2. alıştırmalardaki yanlış seçenekler (bilgi) ---- */
{ let bul = 0, top = 0; const kac = []; for (let n = 1; n <= 144; n++) { const c = J(`c${iki(n)}.json`), g = J(`g${iki(n)}.json`); for (const x of [...D0(c?.dugum).flatMap(d => D0(d.madde)), ...D0(g?.madde).flat()]) for (const w of D0(x[2])) { const s = x[0].replace(/\[[^\]]+\]/, w); top++; if (doktor(s).length) bul++; else kac.push(s); } }
  console.log(`yanlış seçenek ${top}, yakalanan ${bul} (%${Math.round(bul / top * 100)})`); if (process.argv[2]) console.log(kac.sort(() => Math.random() - .5).slice(0, 60).join('\n')); }

/* ---- 3. kalıcı listeler ---- */
/* B2 yazılarında sık görülen Türk öğrenci yanlışları: hepsi yakalanmalı */
const B2Y = `I used to sat by the window when I was a child.
We used to went to the village every summer.
My grandfather used to told us long stories.
She used to playing the piano in the evenings.
I had been knowing him for ten years.
I have been knowing her since primary school.
She was believing every word of the story.
This house is belonging to my uncle.
They are owning three restaurants in the city.
I am wanting to change my job this year.
We are needing more time for this project.
He was not understanding the question.
I am liking this new neighborhood very much.
One of my cousin lives in Germany.
One of the main reason is money.
One of the biggest problem in our city is traffic.
One of my best friend got married last month.
Our plans depend to the weather.
It depends from the price.
Success depends of hard work.
By the time I arrive, they had left the party.
By the time the police come, the thief had escaped.
When I arrived, they have already left.
I am agree with this opinion.
I'm not agree with you at all.
I am totally agree with the writer.
People are agree that health is important.
I am living here since five years.
I have lived in this city since ten years.
She has been working there since three months.
We know each other since a long time.
Can you explain me the rules?
The teacher explained us the exercise twice.
Could you suggest me a good hotel?
My friend suggested me this film.
She suggested me to buy a new phone.
Despite of the bad weather, we enjoyed the trip.
Despite the weather was bad, we went for a walk.
Although the film was long, but I liked it.
Even though he was tired, but he finished the race.
Although it is expensive, but many people buy it.
I look forward to see you soon.
We are looking forward to hear from you.
I'm used to wake up early.
She is used to live alone.
He got used to drive on the left.
My sister is married with a dentist.
She got married with her neighbor last year.
We made a research about local food.
Scientists made many researches on this topic.
I did a research before I bought the car.
Thank you for the useful informations.
My father gave me many advices.
We bought new furnitures for the living room.
In the other hand, public transportation is cheaper.
On the other hands, some people prefer the bus.
According to me, children should play outside.
According to my opinion, this is a serious problem.
This phone is more better than the old one.
Living in a village is more cheaper than living in a city.
My second visit was more easier.
The most of people use their phones too much.
Most of people don't read the instructions.
The most of my friends live abroad.
I would went there if I had time.
He would bought the house if it was cheaper.
They could saw the mountains from the window.
If I would have known, I would have called you.
If I would have more money, I would travel the world.
If he would come earlier, we could catch the train.
If we would have left on time, we would not have missed the bus.
She suggested to go to the theater.
I suggest to start with the cheaper ideas.
You can to park here after six.
We must to protect the environment.
People should to drink more water.
They might to change their minds.
I enjoy to cook for my friends.
My parents enjoy to travel by train.
You should avoid to eat late at night.
He avoided to answer my question.
We finished to paint the kitchen on Sunday.
I finished to read the book last night.
I can't stand to waiting in line.
He denied to steal the bike.
Have you considered to move to another city?
She is the most beautiful than her sister.
This is the most cheapest shop in town.
He is more taller than his father.
The problem with cars are the noise.
There is many reasons for this.
There are a big difference between the two cities.
Everybody have their own opinion.
Each student have a different idea.
My family and I was very happy that day.
People thinks that money is everything.
The people in my town is very friendly.
Children needs more free time.
This kind of problems are common.
I didn't went to school that day.
He didn't knew the answer.
She doesn't likes crowded places.
Did you saw the news yesterday?
I have went to Rome twice.
She has wrote three books.
I have seen this film last week.
Yesterday I have met an old friend.
When I was a child, I was go to the park every day.
I was very boring during the meeting.
The match was very excited.
I am interesting in old maps.
We discussed about the plan for hours.
The article mentions about climate change.
She entered to the room quietly.
We reached to the top at noon.
He married with my aunt in 1990.
I want that my children learn music.
They made us to wait outside.
My parents let me to stay out late.
I prefer tea than coffee.
You had better to see a doctor.
It is worth to visit this museum.
I spent two hours to clean the kitchen.
I have difficulty to understand him.
Instead of go by car, we took the bus.
She left without say goodbye.
He is good in cooking.
I'm afraid from spiders.
The hotel is famous with its garden.
My room is full with books.
He is responsible from the garden.
It was so beautiful place that we stayed for a week.
It was such beautiful that I cried.
The food was too much expensive.
There were too much people on the beach.
I have few money left, but much friends.
Every people have the same rights.
If it will rain tomorrow, we will stay at home.
I will call you when I will arrive.
I wish I can speak five languages.
I don't know where is the station.
He asked me what was my name.
Tell me what do you want.
This is the man which helped me.
The film who I watched was boring.
I lost my keys, that was really annoying.
Unless you don't hurry, you will be late.
I am here for study English.
I went to Istanbul for visit my aunt.
Because of it was late, we went home.
Because of the train was late, I missed the meeting.
In spite of he was ill, he came to work.
We arrived to the airport very late.
I listened music all evening.
I waited my friend for an hour.
She is looking the photos.
I was born in 5 May 2001.
The accident was happened on Monday.
Nobody didn't help the old man.
I haven't no money.
Turkey have many beautiful beaches.
I would like to thank to my teacher.
He said me that he was busy.
She told that she was tired.
We went to shopping on Saturday.
My mother goes to work with bus.
The news are not good today.
I need an information about the course.
She gave me a good advice.
This is a very good news.
I hope to seeing you soon.
I decided buying a new bike.
He refused helping us.
I will never forget this experiance.
It was a wonderfull day.
Finally, I am strongly believe that reading is important.
Nowadays, peoples are always in a hurry.
In my opinion, is a good idea.
How you can live without music?
She is a engineer in a big company.
He works as teacher in a small school.
We stayed in small hotel near the sea.
I bought it because of it was cheap.
To sum up, I am not agree with this idea.
Firstly, the public transportation are very expensive.
It has became very popular in recent years.
I was used to play football when I was young.
You will can see the castle from here.
I must had left my bag on the bus.
He speaks English very good.
She sings very beautiful.
She has been knowing me since 2010.
One of my neighbour has a big dog.
One of the most important thing is health.
It is depend on the weather.
It's depends on the weather.
By the time he comes, we had finished the cake.
When we get to the station, the train had left.
I live here since 5 years.
I am working here since six months.
Please explain me why you are late.
He explained me how it works.
I will explain you everything.
Can you suggest me a book?
He suggested me going by train.
Despite of being tired, I went out.
Despite it is expensive, I bought it.
Though it was cold, but we swam.
Although I was ill but I went to school.
I'm looking forward to meet you.
I am looking forward to hearing from you, I look forward to meet your family.
I am not used to wake up early.
He isn't used to eat spicy food.
I want to get married with him.
She is married with my brother.
We are making a research about birds.
We made research on this topic.
He made a lot of researches.
In other hand, it is cheap.
On other hand, it is cheap.
According me, it is wrong.
In my opinion it is much more better.
This one is much more cheaper.
Most of people think so.
The most of students work.
He could went home.
I would saw the film if I had time.
If he would have studied, he would have passed.
If you would have told me, I would have come.
If I had have time, I would help you.
If I would be rich, I would travel.
We can to go there tomorrow.
You must to see this film.
You should to see this film.
They enjoyed to play in the garden.
I avoid to use my phone at night.
She finished to write her essay.
He is wanting to buy a car.
I didn't used to like coffee.
I use to go there when I was young.
I am use to waking up early.
She used to went there.
There are less people than before.
I have never went abroad.
He asked me that where I live.
He asked me where do I live.
I wonder what is his name.
Everyone are happy.
Everybody were at the party.
The informations was wrong.
These furnitures are old.
I gave him an advice.
He gave me a very good advice.
We had a great weather.
I have a homework.
I did my homeworks.
I made my homework.
I am studying English since 2020.
I study English since 2020.
It was raining since morning.
I went to home late.
I came to home at five.
He is going to abroad next year.
We visited to my uncle.
She entered to the class.
We talked about about the film.
I have to went.
We must protect the nature.
We should to be careful about the environment.
The book which I read it was good.
This is the house that I grew up in it.
The people which live here are kind.
Because I was late, so I ran.
He runs very fastly.
I am interested with music.
I am interested about music.
He is capable to do it.
Thanks for help me.
Thank you for invite me.
I am writing for apply for the job.
After I will finish school, I will travel.
Until he will come, I will wait here.
Is important to sleep well.
It is importance to sleep well.
He has a success life.
She is a very success woman.
I feel myself tired.
I am boring in this city.
I was exciting about the trip.
The film was very interested.
I met a man which has three houses.
There was too much cars.
How much friends do you have?
I have much friends.
He has few money.
I don't have many time.
We didn't have too much problems.
Every students has a computer.
All student must study.
Each students has a book.
Some peoples are bad.
Childrens like games.
Mans are stronger.
My house is bigger from yours.
Istanbul is more crowded from Ankara.
He is as tall than me.
She is same age with me.
I have the same phone with you.
This is a too difficult question.
He is a so good teacher.
It was a such beautiful day.
What a beautiful weather!`.split('\n');
/* Yanlış ama kural kesin karar veremez (anlam ya da bağlam ister): doktor bunlarda bilerek susar */
const SUSAR = `He suggested that to go early.
She told me that she will come yesterday.
She works hardly every day to pass the exam.
I was so tired that I can't walk.
I think that is better to stay home.
He is the best player of the team than others.
My idea is different than from yours.
He said that he can come yesterday.
The store has been closed from yesterday.
My mother isn't help giving snacks to every visitor.
Tell me exactly what you can to see from the window.
He was so shy that he doesn't speak.`.split('\n');
/* Bunlar doğru; çoğu yukarıdaki yanlışlara çok benzer: hiç uyarı çıkmamalı */
const B2D = `She used to sit by the window when she was a child.
I'm used to waking up early.
She is used to living alone, but her brother isn't.
He soon got used to driving on the left.
This knife is used to cut bread.
The money was used to build a school.
Olive oil is used to make soap.
Knowing him, he will be late again.
I have known him for ten years.
Not knowing the way, we asked a police officer.
Believing the story was easy; proving it was not.
A dog belonging to my neighbor ate my sandwich.
Owning a car is expensive in this city.
I couldn't help wanting to laugh.
Wanting to help is not enough.
The man needing help was my own dentist.
I'm feeling much better, and I'm loving every minute of this trip.
Understanding a joke in another language takes time.
One of my cousins lives in Germany.
One of the most important reasons is money.
One of us has to stay here.
One of the staff showed us the kitchen.
It depends on the weather, and so do our plans.
She depended to a great extent on her sister.
What it depends on is the price.
By the time I arrived, they had left the party.
By the time we get there, they will have left.
By the time I am thirty, I want to own a bakery.
I agree with you, but I am not sure that everyone does.
We are agreed on the price.
I have lived here for five years.
I have lived here since I was five years old.
It is ten years since we last met.
She has worked there since three o'clock this morning.
It has been a long time since we met.
Could you explain the rules to me?
Let me explain. My sister explained everything to us.
Nobody could explain them, so we ignored the signs.
What he suggested to me was a long walk.
She suggested going to the theater.
She suggested that we go to the theater.
He suggested to his boss that they start earlier.
I suggested it to my friends, and they loved it.
Despite the rain, we enjoyed the trip.
In spite of the rain, we enjoyed the trip.
Despite being tired, he finished the race.
Although the film was long, I liked it.
He is strict but fair, although he hides it.
I didn't enjoy the food, but the music was good, although it was loud.
Although small but comfortable rooms are rare, we found one.
I look forward to seeing you soon.
We always looked forward to the summer.
My sister is married to a dentist.
She got married with only two guests in the room.
We did some research on local food.
The research made a big difference to the town.
Thank you for the useful information.
He advises companies, and his advice is always short.
On the other hand, public transportation is cheaper.
I had a coffee in one hand and a map in the other hand.
According to my sister, children should play outside.
According to the report, the river is cleaner now.
This phone is much better than the old one.
I need more, better tools.
We want more older people to join the club.
Most people use their phones too much.
Most of the people in my street know each other.
The most people we ever had here was forty.
Making the most of people's kindness is not polite.
I would go there if I had time.
I wouldn't have gone if you had told me.
If I had known, I would have called you.
If only I had known!
I wonder if he would have come.
I would be grateful if you would send me the list.
If you would like more information, please write to us.
What if they would rather stay at home?
Do whatever you can to help.
I did all I could to help them.
This is the best you can do to protect the environment.
He did everything he could to save the garden.
As soon as I could, I went to see her.
You must, to some extent, trust your team.
I enjoy cooking for my friends.
What I enjoy, to be honest, is silence.
You should avoid eating late at night.
We finished painting the kitchen on Sunday.
We finished to loud applause.
He finished, to my surprise, in second place.
We finished early to catch the last train.
You had better see a doctor.
It is worth visiting this museum.
It would be worth it to me.
I spent two hours cleaning the kitchen.
I have no difficulty in understanding him.
The primary school next to the library is closed.
She teaches at a primary school in Ankara.
If you like silence, you are in good company.
The report is long. It is, however, easy to read.
On the first day, however, we lost the map.
In winter, however, the road is closed.
We expected an evening of live music and good food.
The trash can was full, and the lid had disappeared.
He threw the letter into the trash can and left.
The instructions are strange, and nobody can explain them.
What I did was give him my umbrella.
All we can do is wait.
The only thing she did was smile.
What this city needs is more trees.
Neither do nurses or drivers, who often work at night.
Neither did my parents.
Neither the food nor the service was good.
I like neither of them, or at least not much.
The number of tourists has grown, but a number of shops have closed.
A lot of time is wasted, and a lot of people are angry.
There is a table and four chairs in the kitchen.
Everybody has their own opinion.
What people think is their own business.
The people in my town are very friendly.
The problem with old cars is the noise.
I was bored during the meeting because the speaker was boring.
I am interested in old maps, and this one is very interesting.
We talked about the plan and discussed it for hours.
I would like to thank my teacher.
My parents let me stay out late, but they made me call them.
I was made to wait outside.
I prefer tea to coffee.
I would rather walk than drive.
If it rains tomorrow, we will stay at home.
I will call you when I arrive.
Do you know when he will arrive?
I wish I could speak five languages.
I don't know where the station is.
This is the man who helped me.
The film, which I watched twice, was wonderful.
I lost my keys, which was really annoying.
Unless you hurry, you will be late.
I went to Istanbul to visit my aunt.
Because of the rain, we went home.
He was born on 5 May 2001.
Nobody helped the old man.
She told me that she was tired, and I was told that every week.
He said to me that he was busy.
We went shopping on Saturday.
The news is not good today.
I hope to see you soon.
I decided to buy a new bike.
It has become very popular in recent years.
You will be able to see the castle from here.
I must have left my bag on the bus.
Had I known, I would have stayed.
Not only did we get lost, but we also ran out of water.
Hardly had we sat down when the lights went out.
The more you practice, the easier it gets.
It is high time we cleaned the garage.
She has her hair cut by a neighbor who used to be a gardener.
I had my phone repaired, and it cost less than I had feared.
He is said to have built the house himself.
The house is believed to be two hundred years old.
There is no point in complaining about it.
I recommend this place to anyone who loves good soup.
The film is worth seeing, even if the ending is weak.
To sum up, I believe that both sides have a point.
Some argue that phones make us lazy, while others see them as useful tools.
Taking everything into account, I would choose the smaller theater.
It was not until midnight that the music stopped.
That was the night he told us he was leaving.
The boy sitting next to me kept laughing.
I saw him leave and heard the door close.
We watched them play in the park.
The city should provide more buses rather than build more roads.
What surprised me most was how quiet it was.
The food was good, and so was the service.
She asked me whether I had ever been to Rome.
Whether we like it or not, the shop is closing.
No matter how hard I tried, I couldn't open the window.
The older I get, the less I sleep.
He need not have hurried.
Whoever left this here must be very tired.
The actors were so good that I forgot where I was.
It was such a good film that I watched it twice.
Such films are rare, and such beautiful music is even rarer.
Little did I know that the cat had eaten it.
I can't help thinking that she was right.
Can good design change a city?
Working from home saves time, but it can make people lonely.
The lights went out, and in the night we heard someone singing.
Being able to cook is a useful skill.
Many a student has made this mistake.
The young often know more about it than the old.
Both my brother and my sister are teachers.
Neither my brother nor my sister is a teacher.
My keys, along with my wallet, were in the car.
We had been waiting for an hour when the bus finally came.
The town where I grew up has changed a lot.
There used to be a cinema here; now there is a parking lot.
I would sooner stay at home than go to that party.
Were I you, I would accept the offer.
Tired but happy, we went home.
First of all, a school without homework is not a school without work.
Ideas like this cost little and make a big difference.
A friend of mine works as a guide in the old town.
By working together, we can solve this problem.
Before leaving, she turned off the lights.
The last thing I want is to waste your time.
All in all, it was money well spent.
The hardest part is knowing when to stop.
The secret is wanting less and noticing more.
My biggest problem was believing that I could do it alone.
The best thing about the town is its food.
He was understanding and kind when I told him the truth.
I've been wanting to visit this museum for years.
Her job is understanding what customers really need.
I had been looking forward to this trip since March.
Depending on the season, the lake is blue or gray.
Many families in the valley depend to this day on fishing.
When I arrive, they will already have left.
When I get home, my dog is always waiting at the door.
Before I came here, I had never seen snow.
After we had eaten, we went for a walk.
When the bus finally came, we were cold and hungry.
When I was a child, we had a small garden behind the house.
When she was young, she had to walk to school every day.
By the time he was ten, he had read every book in the library.
By the time the soup is ready, everybody is asleep.
When we met, I had just finished school.
In spite of everything, we had a wonderful day.
Despite what people say, the job is not easy.
Despite the fact that it was late, we stayed.
Despite the noise and the heat, the market is worth a visit.
Research has shown that sleep is important.
The research was done by a small team.
A research project on birds needs volunteers.
He made researchers laugh with his answers.
We carried out some research before the interview.
At first I had a bag in one hand and an umbrella in the other hand.
She held a cup in the other hand.
On the one hand, it is cheap; on the other hand, it is far away.
Some, on the other hand, prefer silence.
The best thing we can do is to listen.
All you must do is sign here.
Everything he could do to help was done.
I would, to be honest, prefer a smaller hotel.
There's nothing you can do to change his mind.
The museum is a must for anyone visiting the city.
As far as I could tell, nobody was at home.
Take as much as you can to your grandmother.
This is all we could afford to buy.
What can we do to protect the environment?
How can you say no to such a face?
What would it take to change your mind?
They finished third, and we finished last.
I avoided the main road to save time.
He enjoyed himself to the very end.
We were finished, to tell the truth, before we began.
I stopped to buy some bread on my way home.
He stopped to smoke a cigarette outside the station.
He stopped smoking two years ago.
She remembered to lock the door, but she doesn't remember locking it.
I tried to open the window, and then I tried pushing it.
We regret to inform you that the concert is canceled.
I would like to suggest a few changes.
May I suggest something?
I suggested to the manager that they open earlier.
The idea she suggested to us was simple.
Can I recommend a book to you?
It was recommended to me by a friend.
Of all the books you recommended to me, this is the best.
Married with two children, she still finds time to paint.
He has been happily married to my cousin for ten years.
Most of my friends live nearby, but some of them have moved.
Most of the time, I read on the bus.
Most of what he says is true.
We should make the most of the good weather.
Of the three sisters, Ella ate the most.
More and more people are choosing to work from home.
The more books I read, the more questions I have.
A bigger, more expensive car is not always better.
We need more experienced teachers.
It's more a feeling than an idea.
It is no more expensive than the old one.
My more talkative sister told the story.
The most interesting thing about him is his hat.
It is easier said than done.
The easiest way to learn is to teach.
If you will follow me, I will show you to your table.
I don't know if he will come.
She asked if we would like some tea.
I'm not sure whether they would have agreed.
Even if I had known, I would not have told you.
Should you need any help, please call us.
If it hadn't been for the rain, we would have won.
If I were you, I wouldn't worry.
If necessary, we can start again.
I wish you had told me earlier.
I wish you would stop doing that.
He behaves as if he were the boss.
It's time we went home.
I'd rather you didn't tell anyone.
The news about the bridge was a surprise.
Bad news travels fast.
Two pieces of advice changed my life.
He gave me a piece of advice that I still remember.
There is little information about the author.
The number of cars in the city is growing.
A number of people have complained.
The majority of students are happy with the change.
Half of the houses are empty.
None of my friends know about it.
Neither of them has called me.
Each of the rooms has its own bathroom.
Every one of the tickets was sold.
Everyone who has seen the film loves it.
Everything that he touches turns to gold.
There are a lot of things that I would change.
There were a few people waiting outside.
There was a man and a dog on the beach.
There is a lot of traffic in the morning.
There seem to be fewer birds this year.
There must have been a mistake.
There has never been a better time to learn.
The children in the photo are my cousins.
The people who live upstairs are quiet.
People from all over the world come here.
What people need is time.
The people I work with are kind.
Children who read a lot do better at school.
The box of old letters was under the bed.
The price of these tickets is too high.
The reason for the delays was never explained.
The problems with this plan are clear.
One of the problems with cars is the noise.
The advantage of old houses is their thick walls.
The quality of the pictures has improved.
This kind of film makes me sleepy.
These kinds of problems are common.
My brother and I were tired.
My parents and I are planning a trip.
I took my camera and I was ready to go.
My family is small, and I am the youngest.
He made me laugh, which was exactly what I needed.
I bought a new phone, one that was much cheaper.
She lost her keys, but that was not the worst part.
He said that that was his seat.
It was my grandmother, not my mother, that made the cake.
The house that was built in 1900 is still standing.
The first house that made me think of home was blue.
What bothers me is that nobody asked.
In the night sky, you could see thousands of stars.
Late in the evening, the lights went out one by one.
The train leaves at midnight and arrives in the morning.
We heard strange noises in the night.
In the middle of the night, somebody knocked on the door.
I sat at a table near the window.
The bus stops in front of the museum.
She works from home and goes to the office on Fridays.
He is in bed with a cold.
She goes to church, and he goes to work.
He went to prison for ten years.
At school, I was good at math but bad at sports.
We went by car, but we came back on foot.
We went in my father's car.
He left the car with his keys in it.
We talked on the phone every night.
She is on vacation until next Monday.
Next summer we're going to travel around Italy.
I saw him the next day.
On the last day of the trip, it rained.
At last we found the house.
I was angry with myself, not with you.
He was too angry to speak.
She was angry at being left behind.
I was impressed by the view and surprised at the price.
It was full of people who were filled with hope.
He is famous for his soup, and he is most famous as a singer.
The town is famous as a center for glass.
She is responsible for the garden.
I'm proud of you and proud to be here.
He is similar to his father, but different from his brother.
It tastes different to everyone.
She is kind to animals and afraid of nothing.
I'm interested to know what you think.
The story is interesting in many ways.
He married young and moved abroad.
She reached for the phone and answered it.
He returned to the village and never left again.
We entered through the back door.
They entered into an agreement.
He entered the room, and everybody stopped talking.
We arrived just in time to see the last act.
I arrived to find an empty house.
They discussed whether to go or stay.
We had a discussion about the plan.
The book is about a girl who can talk to trees.
She told us about her trip and asked us about ours.
He asked for help, and I helped him with his bags.
She answered quietly.
The phone rang, but nobody answered it.
I waited for an hour, and then I waited a little longer.
We listened carefully, but we heard nothing.
She was listening to music, looking at old photos.
You look tired. Look after yourself.
That looks like a good idea.
He looked the same as before.
It looks as if it will rain.
We looked everywhere for the cat.
I can't imagine living anywhere else.
I imagine that you are busy.
She let her hair grow and let the children choose the color.
They made the whole town proud.
He made it clear that he was leaving.
The rain made driving difficult.
It takes me an hour to get to work.
It took us a long time to find the right words.
I spent the money on books.
She spends most of her time reading.
I spend my evenings in the garden.
He has a hard time getting up early.
We have trouble sleeping when it's hot.
It's no use crying about it.
It is hard to say no.
He's easy to talk to.
The man I talked to was the owner.
The house she used to live in has been sold.
This is the bag that I was telling you about.
The people we met were friendly.
The film we saw was too long.
The girl whose bike was stolen lives next door.
The day when we met was a Sunday.
My uncle, who is a doctor, lives in Izmir.
My phone, which is five years old, still works.
The shop, whose owner is my cousin, sells old maps.
Built in 1850, the bridge is still used today.
Sitting by the window, I could see the whole street.
Having finished his work, he went home.
Asked about his age, he smiled.
Not having enough money, we walked.
Generally speaking, small shops are friendlier.
Speaking of food, are you hungry?
Judging by the noise, they are still awake.
He came in singing and left whistling.
There's a bird singing in the garden.
Anyone interested should write to us.
Those wishing to join us are welcome.
The boy, tired and hungry, began to cry.
I was about to leave when the phone rang.
He is supposed to be here by now.
You were supposed to call me yesterday.
The letter was sent yesterday and should arrive tomorrow.
The windows are being cleaned at the moment.
The meeting has been moved to Friday.
My car is being repaired.
I was given a map and told to wait.
He was seen leaving the building.
She was heard to laugh.
It is said that the house is haunted.
It is thought to be the oldest tree in the country.
We got lost, got wet and got home at midnight.
I got my hair cut yesterday.
She got the children to tidy their rooms.
He had his bag stolen on the train.
I'll have him call you back.
I had better go now.
You'd better not be late.
You needn't worry.
You don't have to come if you don't want to.
You mustn't tell anyone.
He can't have seen us.
She may well be right.
They might as well stay.
It could be worse.
We could have been killed.
You should have seen his face.
She would often sit there for hours.
Would you mind opening the window?
Do you mind if I sit here?
Could you tell me where the station is?
Do you have any idea what time it is?
I wonder what she is doing now.
Nobody knows why he left.
Ask her what she wants.
I asked him how old he was.
She wanted to know if I was hungry.
He told us not to touch anything.
He told me to wait there.
She warned us about the dog.
He apologized for being late.
He admitted breaking the window.
She accused him of lying.
They thanked me for helping them.
He insisted on paying.
She insists that he pay for it.
It is important that everyone be on time.
I suggest that he see a doctor.
I demand that she leave at once.
God help us.
So do I. Neither does she.
So am I, and so is my sister.
Not until I got home did I notice the hole in my coat.
Never have I seen such a mess.
Only then did I understand.
Rarely do we agree on anything.
No sooner had I sat down than the phone rang.
Down the street came a man with a goose.
Here comes the bus.
There goes our last chance.
What a beautiful day it is!
How kind you are!
Such a pity!
What a waste of time!
The bigger the city, the lonelier the people.
The sooner the better.
He is as tall as his father.
She is not as old as she looks.
It's the same as mine.
It cost twice as much as I had expected.
He's by far the best player in the team.
This is one of the best books I have ever read.
It is the first time I have been here.
That was the first time I had flown.
It was the first thing I noticed.
Little by little, he got better.
Few people know this, but a few of them are my friends.
I have very little time and very few ideas.
Plenty of people live alone.
The rich get richer, and the poor get poorer.
The young need the advice of the old.
The French love cheese.
The Netherlands is smaller than Turkey.
The United States has fifty states.
The police are looking for him.
The team are playing well.
My family are all early risers.
Athletics is popular here.
Ten years is a long time.
Twenty dollars is too much for a sandwich.
Fish and chips is my favorite meal.
The writer and director was there.
Bread and butter is enough for me.
My glasses are on the table.
These jeans are too small.
A pair of scissors is all you need.
The staff were helpful and the food was fresh.
Everybody was there except him.
Everyone but me knew the answer.
All I want is a quiet evening.
All of us were tired.
Both of the films were good.
Either answer is correct.
You can have either soup or salad.
Neither soup nor salad was on the menu.
He neither smiled nor spoke.
She not only sings but also writes her own songs.
As well as being cheap, it is healthy.
Instead of complaining, do something.
Instead of rest, he chose more work.
Apart from the price, it's perfect.
Thanks to my teacher, I passed the exam.
Due to the storm, the ferry was canceled.
Owing to a mistake, we had no tickets.
As a result, we missed the show.
In addition, the rooms are small.
Furthermore, it is far from the center.
To begin with, homework takes too much time.
For instance, many museums are free on Sundays.
In conclusion, both sides are right.
In other words, we have to wait.
As far as I'm concerned, the plan is good.
In my opinion, it is a good idea.
From my point of view, the city needs more trees.
It goes without saying that safety comes first.
It is often said that money can't buy happiness.
It is true that phones are useful; however, they can be a problem.
Phones are useful. However, they can be a problem.
The hotel was, however, too expensive for us.
We tried hard. We failed, though.
Even so, I liked it.
Even though it rained, we had fun.
Even my father laughed.
While I agree with some of this, I am not convinced.
Whereas my brother likes cities, I prefer villages.
Provided that you are careful, you can use it.
As long as you are happy, I don't mind.
Now that you are here, we can start.
Since you ask, I didn't like it.
As it was late, we took a taxi.
In case it rains, take an umbrella.
We left early so that we could avoid the traffic.
He spoke so quietly that nobody heard him.
It was such bad weather that we stayed at home.
There was so much noise that I couldn't sleep.
There were so many people that we couldn't move.
It was too hot to sleep.
He isn't old enough to drive.
There isn't enough time to do everything.
We have enough good reasons to stay.
I haven't got any money.
I haven't a clue.
I have yet to meet a person who dislikes it.
He has nothing to lose.
I don't think so.
I hope not.
I'm afraid so.
Let's not argue.
Let him go.
Come and see us soon.
Go and get your coat.
Try and be on time.
Wait and see.
Wait a minute, I am coming.
Best wishes from everyone here.
Thank you for your letter, which arrived yesterday.
I am writing to complain about the service.
I am writing with regard to your advertisement.
I would be grateful if you could send me more details.
I look forward to your reply.
Please find my photos attached.
Give my love to your parents.
It would be great to see you again.
How about going to the cinema on Saturday?
Why don't we meet at the station?
Why not try something new?
What about your sister?
Guess what happened next.
You won't believe what I found.
The plot is simple but full of surprises.
The main character is played by a young actor.
The film is set in Paris in the 1920s.
It is based on a true story.
The soundtrack is beautiful, and the acting is even better.
What I liked most was the ending.
I would definitely recommend it to anyone who likes history.
The only thing I didn't like was the music.
The service was slow, the soup was cold and the waiter was rude.
On the whole, it was worth the money.
It's well worth a visit.
The water reached to my knees.
He reached to touch the painting.
I arrived to catch the last train.
The team arrived to repair the bridge.
He entered to loud applause.
Many children are born in this hospital every year.
Good ideas are born in quiet rooms.
Most new car owners read the manual.
Most small town shops close at noon.
How do mistakes help us?
Do mistakes teach us anything?
The school made homework optional.
Exercise makes homework easier to face.
How did the party go?
What did the party look like?
The music made the party special.
She lost the train ticket.
The film is based on 1984.
They only play quiet and slow songs.
She writes easy and difficult texts for students.
He hoped to write something good and useful.
My regular visits to the dentist are expensive.
Her visits to the village became rare.
On every day of the trip, it rained.
He looked at Istanbul from the plane.
The bridge broke under the pressure.
She shouted at the radio.
He pointed at the television.
You are mistaken to think that it is easy.
Since yesterday we have had no water.
Until yesterday I had never been here.
The café is famous with tourists.
He is the less famous of the two.
This watch belonged for years to my grandfather.
She was accepted to study medicine.
The mistake mentioned on page four is still there.
The old kitchen is joined to the new building.
He called to her from the window.
The story was told to me by my aunt.
It is a story told to us by our grandmother.
You have been a great help to me.
They were of no help to us.
The group helped about forty people.
He looked the judge in the eye.
That is how the street looks these days.
The police searched hotel rooms.
Those who care the most say the least.
They look to us for help.
I love dance and theater.
It's history now, so forget it.
You can come with us, unless you don't want to.
In my opinion, what makes a good teacher is patience.
However, what was most surprising was the price.
Tell me, what was the problem?
So, what makes you laugh?
We never know how much good it does.
They stood in front of television cameras.
She is interested in cinema.
He has worked in theater for years.
The mayor was removed from office.
I felt down on Sunday evening.
The same thing happened to my brother two years before.
Istanbul and Ankara are big cities.
Most people in Turkey have a phone.
The streets of Istanbul are full of cats.
Trains in Germany are often late.
I told my father he was right.
When I met my husband he was a student.
The school was started to help poor children.
You don't have to finish it until Friday.
I won't finish the report until next week.
The hut stands at 2000 meters.
We heard it rain all night.
The difference is 20 years.
Is she 12 years old?
Was he twenty years old at the time?
Her first role on stage was a tree.
They chose rest instead of work.
I need a walk instead of sleep.
It can cause them harm.
The noise caused us endless trouble.
For me, cooking is not work.
We walked for a half hour.
A half hour of reading is enough.
It was as quiet a place as I had ever seen.
In her job as manager, she travels a lot.
The city is busiest on Saturdays.
It is easiest to go by bus.
The lake is coldest in March.
What I think is important is honesty.
The part I think is best is the ending.
I need practice.
You need practice with irregular verbs.
Research shows that effects of noise are serious.
I want to be more healthy.
We talked about life, work and love.
The next of these problems is harder.
During ten years of marriage, they never argued.
There is nothing good on television.
I regret to see that nothing has changed.
Take care, my friend.
He says he is happy, and I think he is.
They say it's the best soup in town.
I hope it works.
She thinks it helps.
What she says makes sense.
What he does is his own business.
My sister and I share a room.
My mother and father were teachers.
Reading books and watching films are my hobbies.
Playing games is fun.
Eating vegetables is good for you.
Washing the dishes is my brother's job.
Learning languages takes time.
Three of my colleagues are from Izmir.
Two and two is four.
One hundred years is nothing for an olive tree.
More than one person was hurt.
A lot has changed since then.
Since then, I have never been late.
I haven't seen her since.
It has been raining since we got up.
How long have you been living here?
I have been here twice this week.
Have you ever eaten snails?
I had never thought about it.
She had had enough.
The problem he had had nothing to do with money.
I do like it.
He did call, but nobody answered.
Do come in!
Does he work here or live here?
Did you use to live here?
Didn't you see the sign?
Who told you that?
Who did you tell?
Which one do you want?
What happened to the cat?
How many people came?
How much did it cost?
How much does it cost to rent a bike?
The dress cost a lot.
He put the book on the table and shut the door.
She hurt her leg and cut her finger.
He read the letter twice yesterday.
Yesterday I read a letter from 1920.
Last week he let me drive his car.
Two years ago I hurt my back.
My mother let me go, and my father set the alarm.
The company set a new record last year.
That summer, everything seemed possible.
One day she simply stopped calling.
Every morning my neighbor sweeps the street and sings.
A few minutes later, the door opened.
All at once, the room went dark.
From then on, he always locked the door.
To my surprise, nobody complained.
Believe it or not, it worked.
To tell the truth, I was scared.
Strangely enough, the dog was asleep.
Sure enough, he was late again.
Oddly, no one asked.
Afraid of the dark, she left the light on.
Unable to sleep, he got up.
A teacher himself, he knows the problem.
Being a doctor, she knew what to do.
Seen from above, the town looks like a toy.
With the lights off, the room looked bigger.
With so many people waiting, we left.
Without a word, he left.
Without him, we would be lost.
He left without saying a word.
On hearing the news, she cried.
In doing so, he broke the law.
The idea of living alone scares me.
I'm tired of hearing the same story.
There's a chance of rain.
There's a chance that it will rain.
The fact that he came is important.
The question is whether we can afford it.
The truth is that nobody knows.
The trouble is, I forgot his name.
All that remains is to thank everyone.
All that is left is one chair.
It's not that I don't care.
It's not what you say, it's how you say it.
It's you who should apologize.
It's my sister who plays the violin.
It was here that they met.
It is people like you that make this place special.
People like him are rare.
Somebody like her deserves better.
Something like that happened to me once.
Nobody but him knew.
Nothing is as good as home cooking.
Nothing would make me happier.
There was nothing we could do.
Whatever you do, don't look down.
However hard I tried, I failed.
Wherever he goes, he makes friends.
Whenever it rains, the roof leaks.
The way he talks makes me laugh.
The way I see it, we have two choices.
That's the way it is.
That's why I like it.
This is because prices are rising.
This is how we do it.
That is what friends are for.
There you are!
Here is what I found.
Now is the time to act.
Some say yes, others say no.
Some of the money is missing.
Some of the coins are missing.
The rest of the group is waiting.
The rest of us are waiting.
A third of the students were absent.
Ninety percent of the water is salty.
Two thirds of the houses were empty.
The more expensive of the two is better.
The first two weeks were hard.
The last few days have been busy.
Another two weeks passed.
In the past few years, prices have doubled.
In the last ten years, the city has changed a lot.
Over the years, he became quieter.
At the age of six, she started school.
He is a six-year-old boy with a huge smile.
It is a ten-minute walk.
A two-hour film is long enough.
The five-star hotel was closed.
He is over eighty years old.
She is in her thirties.
I was born and raised here.
He was born in 1990 in a small village.
I live on the third floor of an old building.
She lives at 24 Rose Street.
See you on Monday at eight o'clock.
We met on a cold evening in January.
On the morning of the wedding, it snowed.
On Christmas morning we stayed in bed.
At Christmas we visit my aunt.
At the weekend we do nothing.
In the end, we stayed.
At the end of the film, everyone cried.
By the end of the day, I was exhausted.
By next year, I will have finished school.
I'll be there by Friday.
I will wait until Friday.
The shop is open until nine.
We have to be there before nine.
It opens at nine and closes at five.
He has the will to win.
She lost the will to live after the accident.
There is no political will to change the law.
He did everything he could to help me.
Is knowing grammar enough?
The hardest thing was needing help and not asking for it.
I have two brothers; neither smokes or drinks.
Neither knew whether to stay or leave.
Do whatever you can to see her again.
The trick is knowing where to look.
Success is knowing what you want.
We're live from Izmir.
My graduation certificate.
Before it gets worse, he had better call the doctor.
Before he leaves, he had better lock the door.
It's getting late, and it depends on you.
She's gone, and he's made up his mind.
In other hands, this story would be boring.
On the other hand, it was cheap.
According to him, the film is bad.
They acted according to the rules.
I would be happy if you would have dinner with us.
If you had told me, I would have come.
She had to have an operation.
The pen I use to write letters is blue.
I use it to open boxes.
We use to-do lists every day.
He asked me what I wanted.
She asked if I was hungry, and I asked how old she was.
It has been raining since morning.
He is feeling better since the operation.
It was the coldest winter since 1950.
This is the house that I grew up in.
This is the friend that I told you about, and I trust him.
Thank you for helping me and for your help.
Thanks for the invitation, and thank you for coming.
We need more time for practice and rest.
It is of great importance to the town.
Success stories are often boring.
There is little money left, but we have a few coins.
There are few music schools in the town.
The view is better from the roof.
It looks smaller from here.
You can see more from the top.
The castle is more beautiful from the sea.
He is as good as his brother, and better than me.
There were as many as twenty people.
Twice as many people as last year came.
We share the same room with two students.
I did the same exercise with my friends.
The soup was a little too hot.
The box was too heavy a load for one person.
Such a day is rare.
What a beautiful day!
What beautiful weather!
What a news story!
What a music lesson that was!
He hardly works at all.
She worked hard, but she hardly slept.
He works hardly at all these days.
Each of the students has a book.
Each student has a book.
They each have a bike.
We can see each other's houses.
All day must have an end.
All work and no play is dull.
All languages change.
Is it important to sleep well?
Is good advice always free?
Important as it is, money is not everything.
He isn't used to eating spicy food.
This word isn't used to describe people.
These boxes aren't used to store food.
Explain it to me.
We described the man to the police.
He is known for his kindness and for making people laugh.
My mother is the person I call when I need advice.
Someone is always singing since the bar opened.
Few people know how little time we have.
A few time zones away, it was already morning.
One of my neighbours has a dog.
Clever ads are used to put pressure on parents, and children are used to sell toys.
You deserved better from me.
The results were better from Monday on.
The story follows three sisters who inherit a bakery none of them wants.
The acting, especially from the younger cast, is outstanding.
Set in a small fishing town, the novel tells the story of a woman who refuses to leave.
If you are a fan of slow, quiet films, this one is for you.
I would give it four stars out of five.
The menu is short, but everything on it is made with care.
The portions are generous and the prices are fair.
My only complaint is that the tables are too close together.
Whether you are looking for a quick lunch or a long dinner, this place will not disappoint you.
To be fair, we had arrived on the busiest night of the year.
Some people claim that zoos are cruel, while others argue that they protect rare animals.
It cannot be denied that tourism brings money.
However, the money rarely reaches the people who need it most.
One argument in favor of this idea is that it would reduce traffic.
Another point worth mentioning is safety.
Those who oppose the plan say that it is too expensive.
There is no doubt that children need more time outdoors.
Taking everything into consideration, I feel that the advantages outweigh the disadvantages.
Not everyone would agree, though.
What is more, public transportation is better for the environment.
Schools should teach students how to cook, how to save money and how to repair things.
Homework helps some students, but it leaves others exhausted.
Spending time alone is not the same as being lonely.
Living in a big city means living with noise.
Cities are growing faster than ever.
Fewer cars would mean cleaner air.
Governments need to act before it is too late.
The government has promised to build more parks.
The council plans to close the library.
The library is where I learned to read.
Nobody had expected the lights to go out.
My heart was beating so loudly that I was sure he could hear it.
The door creaked open, and a cold wind blew in.
Suddenly there was a loud bang.
She froze. Was somebody there?
He held his breath and listened.
At that moment, I realized that I had left my phone at home.
I could hear footsteps coming closer and closer.
Without thinking, I grabbed the umbrella and ran.
It turned out to be the neighbor's cat.
We both burst out laughing.
Looking back, I still can't believe how lucky we were.
That day taught me never to judge a book by its cover.
I will never forget the look on her face.
From that day on, we were friends.
As soon as she saw the letter, she knew who had written it.
The letter had been lying there for weeks.
He must have dropped it on his way out.
Somebody had been sleeping in my bed.
I had no choice but to tell the truth.
Mark, who had never been late in his life, was late.
Neither of us said a word.
The old man smiled and handed me the key.
"You must be tired," she said.
"Where have you been?" asked my mother.
"I have no idea," he replied, "but I like it."
He asked whether I could keep a secret.
She told me she had lived there all her life.
I had hoped to see you there.
I am sorry to hear that you were ill.
Congratulations on your new job!
How are things with you?
It was lovely to hear from you after such a long time.
You asked me about restaurants in my town.
If I were you, I would try the one by the river.
Let me know when you are coming.
I can pick you up from the airport.
Don't forget to bring warm clothes, because it gets cold at night.
By the way, have you finished the book I lent you?
Anyway, I have to go now.
Give me a call when you get here.
Take care and write soon.
I saw your advertisement on your website.
I have two years of experience in working with children.
I am available from June to September.
I consider myself a patient person.
I would be happy to answer any questions you may have.
Please let me know if you need any further information.
I am writing to express my disappointment with the service I received.
When I complained, the waiter simply walked away.
Not only was the food cold, but it was also the wrong order.
I would like a full refund.
The purpose of this report is to describe the current situation.
Most of those asked said that they were satisfied.
Only a small number of students use the cafeteria.
It is recommended that the opening hours be extended.
More seats should be provided in the waiting area.
The main problem is lack of space.
A lack of sleep can make us ill.
Too much sugar is bad for your teeth.
Too many cooks spoil the soup.
People used to write letters; now they send messages.
Technology has changed the way we live.
Phones keep us connected, yet many of us feel alone.
Children as young as five have their own phones.
Being online all day leaves little time for real life.
It is easier to click than to think.
The internet gives us access to information that used to be hard to find.
Not all of the information we find online is true.
We tend to believe what we want to believe.
Learning to say no is an important skill.
Money may not buy happiness, but it buys time.
Would you rather be rich or famous?
Which would you choose, and why?
I'd have to think about that.
I couldn't agree more.
I see what you mean, but I'm not sure that would work.
That's a good point.
What do you think about building a playground instead?
Shall we move on to the next picture?
In the first picture, two men are repairing a roof.
The woman on the left seems to be enjoying herself.
They might be waiting for a train.
Both pictures show people working together.
The second picture, on the other hand, shows someone working alone.
It looks as though they have been walking for hours.
He seems tired, whereas she looks full of energy.
My grandmother, now ninety, still swims every day.
Her hands were small, brown and never still.
The smell of fresh bread always takes me back to her kitchen.
She taught us to waste nothing.
Every object in the house had its own story.
The clock on the wall had stopped at ten past four.
Dinner was at seven, and nobody dared to be late.
The dog, old and nearly blind, followed her everywhere.
Years later, I found the recipe in a book.
It didn't taste the same.
Some things cannot be written down.
The band played on, even after half the audience had left.
The match ended in a draw.
Our team has won twice and lost once.
She came first in the race, and he came last.
He has been training hard since the summer.
Swimming is good for people with bad backs.
Running every day keeps me fit.
Doctors recommend walking for at least half an hour a day.
You should drink plenty of water and get enough sleep.
Eating less meat is good for the planet.
Farmers here grow olives, grapes and figs.
The harvest was poor because there had been no rain.
Bees do most of the work.
Without bees, there would be no apples.
The island can only be reached by boat.
The ferry takes forty minutes and runs twice a day.
Once there, you can rent a bike or simply walk.
There are no cars, no traffic lights and no noise.
You won't find a better place to do nothing.`.split('\n');
const YN = [...sat('doktor_yanlis.txt'), ...B2Y], DG = [...sat('doktor_dogru.txt'), ...B2D], kc = YN.filter(x => !doktor(x).length), ya = DG.filter(x => doktor(x).length), sy = SUSAR.filter(x => doktor(x).length);
console.log(`öğrenci yanlışları ${YN.length}, yakalanan ${YN.length - kc.length}${kc.length ? '; kaçanlar:\n  ' + kc.join('\n  ') : ''}\nöğrenci doğruları ${DG.length}, yanlış alarm ${ya.length}${ya.length ? ':' : ''}`); ya.forEach(x => console.log('  ', x, '→', doktor(x).join(' | ')));
console.log(`bilerek susulan yanlışlar ${SUSAR.length}${sy.length ? `, artık yakalanan ${sy.length} (B2Y listesine taşı): ${sy.join(' | ')}` : ''}`);

/* ---- 4. açıklamaların biçimi: 120 karakteri geçmez, tire noktalama olarak kullanılmaz ---- */
const AC = new Set([...YN, ...Object.values(S).flat()].flatMap(x => doktor(x)).map(u => u.split('”: ').slice(1).join('”: '))), kotu = [...AC].filter(a => a.length > 120 || /[–—]| - /.test(a) || (a.match(/“/g) || []).length !== (a.match(/”/g) || []).length);
console.log(`açıklama ${AC.size}, biçimi bozuk ${kotu.length}${kotu.length ? ': ' + kotu.join(' | ') : ''}`);
if (alarm || kc.length || ya.length || kotu.length) process.exitCode = 1;
