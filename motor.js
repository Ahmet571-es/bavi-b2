'use strict';
/* Çekirdek: kayıt, hatırlama takvimi, içerik ve ses yükleme, akış, küçük efektler */
const $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)];
const RM = matchMedia('(prefers-reduced-motion:reduce)').matches, BOT = /bot/.test(location.hash);
const kar = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.random() * (i + 1) | 0; [a[i], a[j]] = [a[j], a[i]]; } return a; };
const sec1 = a => a[Math.random() * a.length | 0], kac = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
const NS = SEHIR.length, LV = ['A1', 'A2', 'B1', 'B2.1', 'B2.2', 'B2.3'], NB = LV.length, BOL = LV.map((_, b) => SEHIR.map((x, i) => [x, i]).filter(([x]) => x.bl === b).map(([, i]) => i));
const bol = i => SEHIR[i].bl, SONU = BOL.map(b => b[b.length - 1]);
const BAD = ['Keten Kıyısı', 'Pamuk Ovası', 'Yün Yaylası', 'İpek Yolu', 'Kaşmir Dağları', 'Sırma Yolu'];
const bugun = () => { const d = new Date(); return Math.floor((d.getTime() - d.getTimezoneOffset() * 6e4) / 864e5); };

/* ===== kayıt ===== */
const KEY = 'bavi-b2-1';
const BOS = { v: 1, w: {}, g: {}, s: {}, kp: {}, atla: 0, para: 0, sapka: '', gozluk: '', renk: '', mal: [], gun: 0, seri: 0, enseri: 0, ses: true, sure: true, mikrofon: true, yazi: 1, hik: 0, ad: '', gv: null, ktr: 0, not: {}, rek: { kosu: 0, ucan: 0, bagla: 0, balik: 0, kule: 0 }, oto: true, ipuc: {}, yar: {}, tk: null, sn: null, pt: null, dr: {}, bs: {}, koy: null, mt: {}, yr: null, lig: null, den: {}, say: { dogru: 0, soru: 0, dk: 0 }, son: 0, konus: 0, gorulen: 0 };
let S = JSON.parse(JSON.stringify(BOS)), kayitVar = true;
const birlesik = x => { const r = { ...JSON.parse(JSON.stringify(BOS)), ...x }; r.rek = { ...BOS.rek, ...x.rek }; r.say = { ...BOS.say, ...x.say }; const y = x.yar; r.yar = !y ? {} : y.k && Array.isArray(y.s) ? (y.s.length ? { [y.k]: { s: y.s } } : {}) : y; return r; };
try { const x = JSON.parse(localStorage.getItem(KEY) || 'null'); if (x && x.v) S = birlesik(x); } catch (e) { kayitVar = false; }
const kaydet = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { kayitVar = false; } };

/* ===== hatırlama takvimi =====
   S.w["31.5"] = [basamak, gün]  kelime;  S.g["31.0"] = [basamak, gün, doğru, soru]  düğüm */
const ARA = [0, 1, 3, 7, 16, 35, 80];
function hatirla(tab, id, ok) { const k = tab[id] || (tab[id] = tab === S.g ? [0, 0, 0, 0] : [0, 0]); k[0] = ok ? Math.min(6, k[0] + 1) : Math.max(1, k[0] - 2); k[1] = bugun() + (ok ? ARA[k[0]] : 1); }
/* aynı gün içinde defalarca bilmek basamağı şişirmesin: yalnız günü gelen ya da yeni olan yükselir */
function kelimeSonuc(id, ok) { const k = S.w[id]; if (!k) { S.w[id] = ok ? [1, bugun() + 1] : [0, bugun() + 1]; return; } if (!ok) hatirla(S.w, id, false); else if (k[1] <= bugun()) hatirla(S.w, id, true); }
function dugumSonuc(id, ok) { const k = S.g[id] || (S.g[id] = [0, 0, 0, 0]); k[3]++; if (ok) k[2]++; }
function dugumKapat(id, oran) { const k = S.g[id] || (S.g[id] = [0, 0, 0, 0]); if (k[0] && k[1] > bugun() && oran >= .8) return; const x = [k[2], k[3]]; hatirla(S.g, id, oran >= .8); S.g[id][2] = x[0]; S.g[id][3] = x[1]; }
const vakti = tab => Object.keys(tab).filter(k => tab[k][1] <= bugun() && tab[k][0] < 7).sort((a, b) => tab[a][1] - tab[b][1] || tab[a][0] - tab[b][0]);
const ogrenilen = () => Object.keys(S.w).length;
const TOPK = SEHIR.reduce((t, x) => t + (x.kn || 40), 0), TOPD = NS * 2;
function gunIsle() { const b = bugun(); if (S.gun === b) return; S.seri = S.gun === b - 1 ? S.seri + 1 : 1; S.enseri = Math.max(S.enseri, S.seri); S.gun = b; }
/* şehir durakları */
/* durak sırası şehirden şehre değişir: ders düğümden, düğüm antrenmandan önce gelir; hikâye iki dersten sonra */
const AKIS = [['k1 l1 d1 k2 a1 n k3 l2 d2 m k4 a2 s r o y p', 'k1 l1 d1 k2 l2 d2 m k3 a1 s k4 a2 n r o y p', 'k1 k2 l1 d1 n a1 l2 d2 k3 o m k4 a2 s r y p', 'l1 d1 k1 a1 k2 l2 d2 k3 m a2 s k4 n o r y p'], ['k1 l1 d1 k2 a1 k5 l2 d2 m k3 n a2 k6 s r u k4 o k7 w y p', 'k1 l1 d1 k5 l2 d2 m k2 a1 u k3 a2 n k6 s r k4 k7 o y w p', 'k1 k2 l1 d1 n a1 k5 l2 d2 k3 m a2 u k6 s k4 r o k7 w y p', 'l1 d1 k1 a1 k2 l2 d2 k5 m k3 n a2 k4 s k6 u r o k7 y w p']].map(L => L.map(x => x.split(' ')));
const AKIS2 = AKIS[1].map(L => [...L.slice(0, -1), 'e', 'p']), 
  /* 85 ve sonrası: kırk kelime, daha çok dinleme ve okuma; her üçüncü şehirde hikâyenin ardından kaçış odası. Son şehirde hikâye ve oda en sona kalır */
  AKIS3 = ['k1 l1 d1 k2 n a1 l2 d2 k3 m u q k4 a2 s f r o e w y p', 'k1 l1 d1 k2 l2 d2 m q k3 a1 u r k4 n a2 o f s e y w p', 'k1 k2 l1 d1 q a1 l2 d2 k3 m n u a2 k4 r f s w o e y p', 'l1 d1 k1 u k2 l2 d2 k3 m a1 n k4 f a2 q r s y o e w p'].map(x => x.split(' ')), AKSON = 'k1 l1 d1 k2 n a1 l2 d2 k3 u q k4 a2 s f r o e w y m x p'.split(' '),
  durakl = i => bol(i) < 4 ? (bol(i) === 3 ? AKIS2 : AKIS[bol(i) > 1 ? 1 : 0])[i % 4] : i === NS - 1 && SEHIR[i].x ? AKSON : SEHIR[i].x ? AKIS3[i % 4].flatMap(d => d === 'm' ? ['m', 'x'] : [d]) : AKIS3[i % 4];
const DAD = { k1: 'İlk on kelime', k2: 'İkinci on kelime', k3: 'Üçüncü on kelime', k4: 'Son on kelime', d1: 'Birinci düğüm', d2: 'İkinci düğüm', s: 'Konuşma', o: 'Okuma', y: 'Bavi\'nin günlüğü', p: 'Halat çekme', l1: 'Bavi\'nin dersi', l2: 'Bavi\'nin ikinci dersi', a1: 'Ustalık antrenmanı', a2: 'İkinci antrenman', m: 'Macera', n: 'Kulak ver', r: 'Sahne senin', u: 'Uzun okuma', w: 'Uzun yazı', k5: 'Ek kelimeler', k6: 'Ek kelimeler, ikinci', k7: 'Ek kelimeler, son', e: 'Sınav provası', q: 'Kalabalık sohbet', f: 'Dört metin', x: 'Kaçış odası' };
const DIK = { k: 'kelime', d: 'dugum', s: 'konusma', o: 'okuma', y: 'yazma', p: 'duello', l: 'ders', a: 'guc', m: 'macera', n: 'kulak', r: 'mik', u: 'okuma', w: 'yazma', e: 'tamam', q: 'kulak', f: 'okuma', x: 'kilit' };
const sd = i => S.s[i] || {}, bitti = i => !!sd(i).p, siradaki = i => durakl(i).find(d => !sd(i)[d]);
const kapiVar = b => !!S.kp[b] || (b < NB - 1 && S.atla > SONU[b]);
/* açık olan en ileri şehir: öncekiler bitmiş (ya da seviye testiyle atlanmış) ve bölge kapıları geçilmiş olmalı */
function konum() { for (let i = 0; i < NS; i++) { if (i >= S.atla && !bitti(i)) return { sehir: i }; const b = bol(i); if (i === SONU[b] && !kapiVar(b)) return { kapi: b }; } return { son: 1 }; }
/* oyuncunun bulunduğu şehir; kapıda bekliyorsa o bölgenin son şehri */
const nerede = () => { const k = konum(); return k.sehir !== undefined ? k.sehir : k.kapi !== undefined ? SONU[k.kapi] : NS - 1; };
const acik = i => { if (i <= S.atla || bitti(i)) return true; const k = konum(); return k.son || (k.sehir !== undefined ? i <= k.sehir : i <= SONU[k.kapi]); };

/* ===== içerik ===== */
const IC = {}, IC_ = {}; let SOZ = null;
const al = u => fetch(u).then(r => { if (!r.ok) throw { ag: 1, u }; return r; }, () => { throw { ag: 1, u }; });
function sehir(i) { return IC[i] || (IC[i] = al(`v/c${i}.json?${SURUM}`).then(r => r.json()).then(c => { c.no = i; c.kel = c.k.map((k, j) => ({ id: i + '.' + j, sh: i, j, en: k[0], tr: k[1], tip: k[2], em: k[3], ok: k[4], c: k[5], ct: k[6], y: k[7], x: k[8] || [], ek: j >= 40 })); return IC_[i] = c; }).catch(e => { delete IC[i]; throw e; })); }
const sozluk = () => SOZ ? Promise.resolve(SOZ) : al(`v/sozluk.json?${SURUM}`).then(r => r.json()).then(x => SOZ = x);
const kelime = async id => { const [a, b] = id.split('.'); return (await sehir(+a)).kel[+b]; };
/* metindeki bir kelimenin Türkçesi: önce parçanın kendi sözlüğü, sonra oyunun bütün kelimeleri; çekim ekleri soyulur */
function anlam(w, ek = {}) {
  const ham = w.toLowerCase().replace(/’/g, "'"), E = {}; for (const k in ek) E[k.toLowerCase()] = ek[k]; if (E[ham]) return [ham, E[ham]]; if (SOZ && SOZ.k[ham]) return [ham, SOZ.k[ham]];
  w = ham.replace(/'s$|'$/, ''); if (E[w]) return [w, E[w]]; if (SOZ && SOZ.k[w]) return [w, SOZ.k[w]]; if (SOZ && SOZ.b[w]) return [SOZ.b[w], SOZ.k[SOZ.b[w]] || ''];
  const d = []; const ekle = (r, y) => { if (r.test(w)) d.push(w.replace(r, y)); };
  ekle(/ies$/, 'y'); ekle(/es$/, ''); ekle(/s$/, ''); ekle(/ied$/, 'y'); ekle(/ed$/, ''); ekle(/ed$/, 'e'); ekle(/(.)\1ed$/, '$1'); ekle(/ing$/, ''); ekle(/ing$/, 'e'); ekle(/(.)\1ing$/, '$1'); ekle(/ily$/, 'y'); ekle(/ly$/, ''); ekle(/er$/, ''); ekle(/r$/, ''); ekle(/est$/, ''); ekle(/iest$/, 'y'); ekle(/ier$/, 'y');
  d.sort((x, y) => y.length - x.length); for (const k of d) if (E[k]) return [k, E[k]];
  if (SOZ) for (const k of d) { if (SOZ.k[k]) return [k, SOZ.k[k]]; if (SOZ.b[k]) return [SOZ.b[k], SOZ.k[SOZ.b[k]] || '']; }
  return null;
}

/* ===== ses =====
   s/kN.bin: 40 kelime + 40 cümle; s/dN.bin: düğüm örnekleri, maddeler, konuşma, okuma. Uzunluklar şehir dosyasındaki ix içinde. */
let AC = null, calan = null; const BUF = new Map(), PK = {};
function ac() { if (!AC) { try { if (navigator.audioSession) navigator.audioSession.type = 'playback'; AC = new (window.AudioContext || window.webkitAudioContext)(); } catch (e) { return null; } } if (AC.state !== 'running') AC.resume().catch(() => {}); return AC; }
addEventListener('pointerdown', ac, true); addEventListener('keydown', ac, true);
const paket = (t, i) => PK[t + i] || (PK[t + i] = Promise.all([sehir(i), al(`s/${t}${i}.bin?${SESV[t + i] || ''}`).then(r => r.arrayBuffer())]).then(([c, b]) => { const o = [0]; (t === 'e' ? c.ix.el : t === 'q' ? c.ix.ql : c.ix[t]).forEach(x => o.push(o[o.length - 1] + x)); return { b, o }; }).catch(e => { delete PK[t + i]; throw e; }));
/* ses adı: "31.w5" kelime, "31.c5" cümle, "31.m0.4" düğüm maddesi, "31.x0.2" kart örneği, "31.t0.1" dönüştürme, "31.s3" konuşma satırı, "31.o1" paragraf */
function yer(c, a) {
  if (c.ix.e && c.ix.e[a] !== undefined) return ['e', c.ix.e[a]]; if (c.ix.q && c.ix.q[a] !== undefined) return ['q', c.ix.q[a]];
  const m = /^([a-z])(\d+)(?:\.(\d+))?$/.exec(a), x = +m[2], y = +(m[3] || 0); if (m[1] === 'w') return ['k', x]; if (m[1] === 'c') return ['k', 40 + x];
  let n = 0; for (let k = 0; k < 2; k++) { const d = c.d[k], ko = d.c.reduce((s, q) => s + q.o.length, 0); if (m[1] === 'x' && k === x) return ['d', n + y]; n += ko; if (m[1] === 'm' && k === x) return ['d', n + y]; n += 16; if (m[1] === 't' && k === x) return ['d', n + y]; n += 3; }
  if (m[1] === 's') return ['d', n + x]; n += c.s.s.length; return ['d', n + x];
}
/* deneme sınavlarının sesleri: "T2.a3.1" ikinci denemenin klibi */
const DNM = {}; const denemeAl = z => DNM[z] || (DNM[z] = al(`v/t${z}.json?${SURUM}`).then(r => r.json()).catch(e => { delete DNM[z]; throw e; }));
const denPaket = z => PK['T' + z] || (PK['T' + z] = Promise.all([denemeAl(z), al(`s/t${z}.bin?${SESV['t' + z] || ''}`).then(r => r.arrayBuffer())]).then(([c, b]) => { const o = [0]; c.ix.el.forEach(x => o.push(o[o.length - 1] + x)); return { b, o, e: c.ix.e }; }).catch(e => { delete PK['T' + z]; throw e; }));
async function sesHam(ad) { if (ad[0] === 'T') { const n = ad.indexOf('.'), p = await denPaket(+ad.slice(1, n)), j = p.e[ad.slice(n + 1)]; return p.b.slice(p.o[j], p.o[j + 1]); } const k = ad.indexOf('.'), i = +ad.slice(0, k), c = await sehir(i), [t, n] = yer(c, ad.slice(k + 1)), p = await paket(t, i); return p.b.slice(p.o[n], p.o[n + 1]); }
async function sesAl(ad) { if (BUF.has(ad)) return BUF.get(ad); const a = ac(); if (!a) throw 0; const h = await sesHam(ad), b = await new Promise((t, x) => a.decodeAudioData(h, t, x)); BUF.set(ad, b); if (BUF.size > 60) BUF.delete(BUF.keys().next().value); return b; }
/* SNX: son istenen ses; yüklenirken vazgeçilen ses sonradan çalmasın. YUK: yüklenmekte olan ses sayısı */
let SNX = 0, YUK = 0; const sus = () => { SNX++; kes2(); }, kes2 = () => { if (calan) { const c = calan; calan = null; try { c.stop ? c.stop() : (c.pause(), c.bitir && c.bitir()); } catch (e) {} } };
async function soyle(ad, yavas) {
  if (!S.ses || BOT) return; const isa = $$(`[data-ses="${ad}"]`), no = ++SNX; let benim = null;
  try {
    if (yavas) { YUK++; let hm; try { hm = await sesHam(ad); } finally { YUK--; } if (no !== SNX) return; const u = URL.createObjectURL(new Blob([hm], { type: 'audio/mpeg' })); kes2(); const e = calan = benim = new Audio(u); e.preservesPitch = true; e.playbackRate = .72; await e.play(); await new Promise(t => { e.onended = t; e.bitir = t; }); URL.revokeObjectURL(u); return; }
    YUK++; let b; try { b = await sesAl(ad); } finally { YUK--; } if (no !== SNX) return; kes2(); const n = calan = benim = AC.createBufferSource(), g = AC.createGain(); g.gain.value = 1.2; n.buffer = b; n.connect(g).connect(AC.destination); n.start(); isa.forEach(x => x.classList.add('cal'));
    await Promise.race([new Promise(t => n.onended = t), new Promise(t => setTimeout(t, b.duration * 1000 + 250))]);
  } catch (e) {} finally { if (benim && calan === benim) calan = null; isa.forEach(x => x.classList.remove('cal')); }
}
const sesD = (ad, s = '') => `<button class="ses ${s}" data-ses="${ad}" aria-label="Dinle">${IK.ses}</button>`, yavasD = ad => `<button class="ses ikinci" data-yavas="${ad}" aria-label="Yavaş dinle">${IK.yavas}</button>`;
document.addEventListener('click', e => { const b = e.target.closest('[data-ses],[data-yavas]'); if (b) { e.stopPropagation(); if (!S.ses) return tost('Ses kapalı. Ayarlar\'dan açabilirsin.'); soyle(b.dataset.ses || b.dataset.yavas, !b.dataset.ses); } });
function ton(f, t = 0, d = .12, tip = 'triangle', v = .13, f2 = 0) { if (!S.ses || !AC || AC.state !== 'running') return; const z = AC.currentTime + t, o = AC.createOscillator(), g = AC.createGain(); o.type = tip; o.frequency.setValueAtTime(f, z); if (f2) o.frequency.exponentialRampToValueAtTime(f2, z + d); g.gain.setValueAtTime(.0001, z); g.gain.exponentialRampToValueAtTime(v, z + .012); g.gain.exponentialRampToValueAtTime(.0001, z + d); o.connect(g).connect(AC.destination); o.start(z); o.stop(z + d + .02); }
const NOTA = [523, 587, 659, 784, 880, 1047, 1175, 1319];
const fxs = {
  dogru: k => { const n = NOTA[Math.min(k, 7)]; ton(n, 0, .11); ton(n * 1.5, .08, .2); }, yanlis: () => { ton(230, 0, .16, 'sawtooth', .05, 150); ton(170, .13, .22, 'sawtooth', .045, 110); },
  tik: i => ton(420 + (i || 0) * 45, 0, .07, 'triangle', .11), geri: () => ton(380, 0, .07, 'triangle', .09, 260), kes: () => { ton(1700, 0, .08, 'square', .045, 500); ton(300, .05, .12, 'sine', .15, 90); }, gec: () => ton(520, 0, .14, 'sine', .1, 900),
  cek: () => { ton(150, 0, .2, 'sine', .22, 70); ton(620, .02, .12, 'square', .03, 300); }, bayram: () => [523, 659, 784, 1047, 784, 1047, 1319].forEach((f, i) => ton(f, i * .11, .22, 'triangle', .13)), gul: () => [300, 260, 300, 260, 220].forEach((f, i) => ton(f, i * .1, .09, 'square', .035)), para: () => { ton(988, 0, .07, 'square', .045); ton(1319, .07, .2, 'square', .045); },
};

/* ===== akış: ekrandan çıkınca bekleyen her şey durur ===== */
let NO = 0; const iptal = new Set(), IPTAL = { iptal: 1 };
const bekle = f => new Promise((t, x) => { const n = NO; iptal.add(x); f(v => { iptal.delete(x); if (n === NO) t(v); }); });
const dur = ms => bekle(t => setTimeout(t, BOT ? Math.min(ms, 30) : ms));
const durdur = () => { NO++; sus(); const a = [...iptal]; iptal.clear(); a.forEach(x => x(IPTAL)); };
function dongu(f) { const n = NO; let bit = false, o = performance.now(); const g = t => { if (bit || n !== NO) return; f(Math.min(.05, (t - o) / 1000)); o = t; requestAnimationFrame(g); }; requestAnimationFrame(g); return () => { bit = true; }; }
const oyna = (e, k, o) => e.animate(k, { easing: 'ease-out', ...o, duration: RM ? 1 : o.duration });

/* ===== parçacıklar (iplik kırpıntıları) ===== */
const fx = $('#fx'), cx = fx.getContext('2d'); let P = [], fxA = false;
function boyFx() { const d = Math.min(2, devicePixelRatio || 1); fx.width = innerWidth * d; fx.height = innerHeight * d; cx.setTransform(d, 0, 0, d, 0, 0); }
function sac(x, y, n = 14, h = 260, c = YUN) { if (RM) return; for (let i = 0; i < n; i++) { const a = Math.random() * 6.28, v = h * (.35 + Math.random() * .8); P.push({ x, y, u: Math.cos(a) * v, v: Math.sin(a) * v - h * .4, r: 6 + Math.random() * 9, c: sec1(c), o: 1, k: Math.random() * 6 }); } fxBas(); }
function konfeti() { if (RM) return; for (let i = 0; i < 90; i++) P.push({ x: Math.random() * innerWidth, y: -20 - Math.random() * innerHeight * .5, u: (Math.random() - .5) * 60, v: 120 + Math.random() * 160, r: 8 + Math.random() * 9, c: YUN[i % 5], o: 2.4, k: Math.random() * 6, hafif: 1 }); fxBas(); }
function fxBas() { if (fxA) return; fxA = true; let o = performance.now(); const g = t => { const d = Math.min(.04, (t - o) / 1000); o = t; cx.clearRect(0, 0, innerWidth, innerHeight); P = P.filter(p => (p.o -= d * 1.25) > 0 && p.y < innerHeight + 30); cx.lineCap = 'round'; cx.lineWidth = 3.5;
  for (const p of P) { p.x += p.u * d; p.y += p.v * d; if (!p.hafif) p.v += 620 * d; p.k += d * 6; cx.save(); cx.globalAlpha = Math.min(1, p.o); cx.translate(p.x, p.y); cx.rotate(p.k); cx.strokeStyle = p.c; cx.beginPath(); cx.arc(0, 0, p.r, 0, 2.3); cx.stroke(); cx.restore(); }
  if (P.length) requestAnimationFrame(g); else { fxA = false; cx.clearRect(0, 0, innerWidth, innerHeight); } }; requestAnimationFrame(g); }
const orta = e => { const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; };
let tostZ; function tost(m, ms = 2800) { const t = $('#tost'); t.textContent = m; t.hidden = false; clearTimeout(tostZ); tostZ = setTimeout(() => t.hidden = true, ms); }

/* ===== İngilizce cevap karşılaştırma ===== */
const duz = s => s.replace(/İ/g, 'I').replace(/ı/g, 'i').toLowerCase().replace(/[’‘`´]/g, "'").replace(/[.,!?;:"“”…]/g, ' ').replace(/\s+-\s+/g, ' ').replace(/\s+/g, ' ').trim();
const ACIK = [[/\bcan't\b/g, 'can not'], [/\bcannot\b/g, 'can not'], [/\bwon't\b/g, 'will not'], [/\bshan't\b/g, 'shall not'], [/n't\b/g, ' not'], [/\bi'm\b/g, 'i am'], [/'re\b/g, ' are'], [/'ve\b/g, ' have'], [/'ll\b/g, ' will'], [/\blet's\b/g, 'let us'], [/\b(it|he|she|that|there|here|what|where|who|how|when)'s\b/g, '$1 is'], [/\bgonna\b/g, 'going to']];
const ac1 = s => { s = duz(s); for (const [a, b] of ACIK) s = s.replace(a, b); return s; };
/* İngiltere yazımı, eş sözcükler ve saat yazımı tek biçime iner; iki yana da uygulandığı için doğru cevabı bozmaz */
const TEKB = [[/\b(col|fav|neighb|behavi|hon|lab|hum|flav|rum|harb|endeav|sav|glam|arm|od|vap|sple?nd)our/g, '$1or'], [/\b(real|organ|recogn|apolog|critic|memor|emphas|summar|special|minim|maxim|general|modern|civil|author|util|symbol|final|visual|normal|local|global|priorit|stabil|energ|fertil|character|social|standard|custom|optim|hospital|ideal|harmon|categor|theor|popular|revolution|jeopard|immun|vandal|digit|monopol|privat|industrial|formal|equal|familiar|sympath|fantas|central|neutral|capital|mobil|polar|computer|moral|material)is(e[sdr]?|ers|ing|ation|ations)\b/g, '$1iz$2'], [/\b(disorgan|unrecogn|reorgan)is(e[sd]?|ing|able)\b/g, '$1iz$2'], [/\b(anal|paral|catal)ys(e[sd]?|ing)\b/g, '$1yz$2'], [/\b(cent|theat|lit|met|kilomet|centimet|millimet|fib|calib|spect|somb)re(s?)\b/g, '$1er$2'], [/\b(travel|cancel|model|label|signal|level|marvel|quarrel|fuel|dial|counsel|channel)l(ed|ing|er|ers)\b/g, '$1$2'], [/\b(def|off|lic|pret)ence(s?)\b/g, '$1ense$2'], [/\bpractis(e[sd]?|ing)\b/g, 'practic$1'], [/\b(catal|dial|anal|monol)ogue(s?)\b/g, '$1og$2'], [/\bjewellery\b/g, 'jewelry'], [/\bgrey/g, 'gray'], [/\bprogrammes?\b/g, x => x.replace('mme', 'm')], [/\b(learn|dream|burn|spell|spoil|lean|leap|spill|kneel)t\b/g, '$1ed'], [/\bspelt\b/g, 'spelled'], [/\bspilt\b/g, 'spilled'], [/\b(skil|wil)ful\b/g, '$1lful'], [/\bfulfil\b/g, 'fulfill'], [/\benrol\b/g, 'enroll'], [/\b(toward|afterward|backward|forward|upward|downward)s\b/g, '$1'], [/\bwhilst\b/g, 'while'], [/\bamongst\b/g, 'among'], [/\bjudgement/g, 'judgment'], [/\bageing\b/g, 'aging'], [/\bmum(my)?\b/g, 'mom$1'], [/\bpyjamas\b/g, 'pajamas'], [/\bsceptic/g, 'skeptic'], [/\bcosy\b/g, 'cozy'], [/\bcheques?\b/g, x => x.replace('que', 'ck')], [/\btyre/g, 'tire'], [/\baeroplane/g, 'airplane'], [/\bmoustache/g, 'mustache'],
  [/\bgot to\b/g, 'got to'], [/\beverybody\b/g, 'everyone'], [/\bsomebody\b/g, 'someone'], [/\banybody\b/g, 'anyone'], [/\bno one\b/g, 'nobody'], [/\bfilm(s?)\b/g, 'movie$1'], [/\bo'clock\b/g, ''], [/\b(\w+) ([ap]) m\b/g, (x, a, b) => /^(\d+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirty|fifteen|forty|fifty)$/.test(a) ? `${a} ${b}m` : x], [/\bok\b/g, 'okay'], [/-/g, ' '], [/\s+/g, ' ']];
const tekBic = s => { for (const [a, b] of TEKB) s = s.replace(a, b); return s.trim(); };
/* 's is/has, 'd would/had olabilir: iki açılım da denenir; soru devrikliği (isn't she = is she not) kısaltılmış haliyle zaten eşleşir */
const cok = (s, yaz) => { const a = tekBic(ac1(s)); return new Set([tekBic(duz(s)), a, a.replace(/\b(it|he|she|that|there|who|what|where) is (been|got|\w+ed|gone|done|had|made|taken|written|seen|become|begun|come|given|known|left|lost|met|paid|put|read|run|said|sent|set|sold|told|thought|won)\b/g, '$1 has $2'), a.replace(/\b([a-z]+)'s (?=(been|got|gone|had)\b)/g, '$1 has '), a.replace(/\b([a-z]+)'s (?=(a|an|the|not|very|so|too|going|here|there|my|your|his|her|our|\w+ing|\w+ed|said|thought|known|made|done|born|late|good|bad|happy|sad|great|important|difficult|easy)\b)/g, '$1 is '), a.replace(/'d\b/g, ' would'), a.replace(/'d\b/g, ' had'), a.replace(/^'s\b/, 'is'), a.replace(/^'s\b/, 'has'), ...(yaz ? [a.replace(/'s\b/g, ' is'), a.replace(/'s\b/g, ' has')] : [])].map(x => x.trim())); };
/* a doğru cevap, b yazılan */
const ayni = (a, b) => { const x = cok(a); for (const y of cok(b, 1)) if (x.has(y)) return true; return false; };
/* “that” düşebilir: say (that), sure (that), so hot (that)… özne olan “that” (that is, that makes) düşmez */
const THATO = /(?:\b(?:say|says|said|think|thinks|thought|know|knows|knew|known|believe[sd]?|argue[sd]?|claim(?:s|ed)?|hope[sd]?|feels?|felt|sure|afraid|sorry|glad|happy|certain|clear|true|means?|meant|is|was|be|seems?|appears?|(?:tell|told|inform(?:ed)?|remind(?:s|ed)?|warn(?:s|ed)?|show(?:s|ed)?|convince[sd]?|promise[sd]?) \w+|notice[sd]?|reali[sz]e[sd]?|explain(?:s|ed)?|suggest(?:s|ed)?|insist(?:s|ed)?|agree[sd]?|admit(?:s|ted)?|den(?:y|ies|ied)|warn(?:s|ed)?|remember(?:s|ed)?|forg[eo]ts?|see|saw|hears?|heard|guess(?:ed)?|doubts?|imagine[sd]?|wish(?:es)?|recommend(?:s|ed)?|so [a-z]+|such an? [a-z]+(?: [a-z]+)?|assum(?:e|ed|ing)|provided|providing|surprised|convinced|worried|proud|possible|likely|obvious|the moment|the way|the first time|the last time|the only \w+|the \w+est \w+) )that (?!is\b|are\b|was\b|were\b|has\b|have\b|had\b|can\b|could\b|will\b|would\b|may\b|might\b|must\b|should\b|does\b|do\b|did\b)/gi;
const thatsiz = s => { const r = []; let m; const x = duz(s); THATO.lastIndex = 0; while ((m = THATO.exec(x))) r.push(x.slice(0, m.index + m[0].length - 5) + x.slice(m.index + m[0].length)); return r; };
/* zaman, yer ya da yan cümle parçasının başa (sondan) alınması da doğru sayılır: "I went home at six" = "At six I went home" */
const TASI = new Set('throughout in on at by from after before during since for until every last next this yesterday today tomorrow tonight now when while whenever if unless because although though even as once with without despite sometimes usually near behind under whereas beside between across inside outside above below around through against among'.split(' ')), VAKIT = new Set('morning afternoon evening night week month year summer winter spring autumn fall time weekend day moment monday tuesday wednesday thursday friday saturday sunday january february march april may june july august september october november december hour minute century season'.split(' ')),
  /* taşınan parça gerçekten bir zaman, yer ya da yan cümle mi? “this job”, “when does” değildir */
  TASIM = L => { const [a, b] = L; if (/^(this|every|last|next)$/.test(a)) return VAKIT.has(b) || /^(two|three|four|five|ten|other|single|few)$/.test(b || ''); if (/^(when|while|whenever|if|unless|because|although|though|as|once|whereas|even|since|until|before|after)$/.test(a) && L.length > 1) return !/^(do|does|did|is|are|was|were|can|could|will|would|should|has|have|had)$/.test(b); return true; }, TASO = /^(owing to|because of|on account of|much as|no matter|so that|as soon|as long|rather than|instead of|due to|thanks to|according to|just as|the moment|by the) /;
const ZARF = new Set('yesterday today tomorrow tonight now sometimes usually'.split(' ')), OZNE = new Set("i you he she it we they the a an my your his her our their its this that these those there i'm i've i'd i'll you're you've he's she's it's we're we've they're they've there's let's nobody everybody somebody everyone someone no both all many most some people children do does did is are was were am will can could would should may might must have has had don't doesn't didn't isn't aren't wasn't weren't won't can't couldn't wouldn't shouldn't haven't hasn't hadn't what where who when why how which whose please never always not only".split(' '));
const ISIM0 = new Set('it them me him her us you this that then so not up down in out on off to do does did is are was were be been go come went came'.split(' '));
const IKIC = /[;:.!?]["”’)]*\s+\S|,\s+(so|but|yet)\s|,\s+(and|or)\s+(i|you|he|she|it|we|they|the|a|an|my|your|his|her|our|their|there|nobody|somebody|everybody|no|this|that|these|those)\b/i;
/* zaman, yer ya da bağlaç öbeği bütün hâlde başa veya sona taşınmışsa aynı cümle sayılır */
function dondur(a, b) {
  const x = tekBic(ac1(a)).split(' '), y = tekBic(ac1(b)).split(' '), n = x.length; if (n !== y.length || n < 4) return false;
  /* “sad and surprised” = “surprised and sad”: yalnız cümle ya da parça sonunda, tek kelimelik iki sıfat ya da isim */
  for (let i = 1; i < n - 1; i++) if ((x[i] === 'and' || x[i] === 'or') && (i + 2 === n || new RegExp(`\\b${x[i + 1]}[.,!?;]`, 'i').test(a)) && !ISIM0.has(x[i - 1]) && !ISIM0.has(x[i + 1])) { const z = [...x]; z[i - 1] = x[i + 1]; z[i + 1] = x[i - 1]; if (z.join(' ') === y.join(' ')) return true; }
  const vir = []; { let t = 0; const P = a.split(','); for (let i = 0; i < P.length - 1; i++) { const q = ac1(P[i]); t += q ? q.split(' ').length : 0; vir.push(t); } }
  /* iki ayrı cümleden oluşuyorsa parça bir yarıdan öbürüne taşınamaz; yarı içindeki taşımaya dondurY bakar */
  if (ikiC(a)) return false;
  const tek = (w, m) => m > 1 || ZARF.has(w);
  const soru = /\?\s*$/.test(a);
  for (let k = 1; k < n; k++) {
    if ([...x.slice(k), ...x.slice(0, k)].join(' ') !== y.join(' ')) continue;
    if (/^(am|is|are|was|were|be|isn't|aren't|wasn't|weren't|not|i'm|he's|she's|it's|we're|you're|they're)$/.test(x[k - 1])) continue; if (!soru && k >= 2 && n - k <= 9 && (TASI.has(x[k]) && tek(x[k], n - k) && TASIM(x.slice(k)) || TASO.test(x.slice(k).join(' ')))) return true;
    if (n - k >= 2 && (!soru || vir.includes(k)) && (TASI.has(x[0]) && tek(x[0], k) && TASIM(x.slice(0, k)) || TASO.test(x.join(' '))) && (vir.length ? vir.includes(k) : OZNE.has(x[k]) || /[A-Z]/.test((a.replace(/[,]/g, ' ').trim().split(/\s+/)[k] || '')[0] || ''))) return true;
  }
  return false;
}
/* iki yarısı olan cümlede (; : . ya da “, so / but / and”) taşınan öbek kendi yarısında kalmışsa da doğrudur */
/* iki ayrı cümle mi? “a, b, and c” sıralaması değilse virgüllü and da cümle ayırır */
const ikiC = s => { s = s.replace(/\b(Mr|Mrs|Ms|Dr|St)\./g, '$1'); if (IKIC.test(s)) return true; const i = s.search(/,\s+(and|or)\s/i); return i > 0 && !s.slice(0, i).includes(','); };
/* “Please sit down” = “Sit down, please”: please başta, sonda ya da “could you”dan sonra durabilir */
const lutfen = (a, b) => { if (ikiC(a)) return null; const p = /(^| )please(?= |$)/g, x = duz(a), y = duz(b); if ((x.match(p) || []).length !== 1 || (y.match(p) || []).length !== 1 || !/^please | please$|^(could|can|would|will|may) (you|i|we) please /.test(y)) return null; return [cipla(a).replace(/,?\s*\bplease\b,?/i, '').trim(), y.replace(/(^| )please(?= |$)/, '').trim()]; };
function dondurY(a, b) {
  { const l = lutfen(a, b); if (l && (ayni(l[0], l[1]) || dondurY(l[0], l[1]))) return true; }
  if (dondur(a, b)) return true; const say = s => { const q = tekBic(ac1(s)); return q ? q.split(' ') : []; }, Y = say(b), r = /[;:.!?]["”’]?\s+|,\s+(?=(?:so|but|and|or|because|while|whereas)\b)/g; let m;
  while ((m = r.exec(a))) { const p = a.slice(0, m.index + 1), q = a.slice(m.index + m[0].length), n = say(p).length, bg = /^(so|but|and|or)\s+/i.exec(q); if (!n || Y.length !== n + say(q).length) continue; let y1 = Y.slice(0, n).join(' '), y2 = Y.slice(n).join(' '), q2 = q; if (bg) { if (!y2.startsWith(bg[1].toLowerCase() + ' ')) continue; y2 = y2.slice(bg[0].length); q2 = q.slice(bg[0].length); } const u = (k, y) => say(k).join(' ') === y || dondur(k.replace(/[,;:]$/, '.'), y); if (u(p, y1) && u(q2, y2)) return true; }
  return false;
}
const katla = s => s.toLocaleLowerCase('tr').replace(/ı/g, 'i').replace(/[âà]/g, 'a').replace(/î/g, 'i').replace(/û/g, 'u').replace(/i̇/g, 'i').replace(/[’‘]/g, "'").replace(/\s+/g, ' ').trim();
function uzak(a, b) { const d = Array.from({ length: a.length + 1 }, (_, i) => [i]); for (let j = 1; j <= b.length; j++) d[0][j] = j; for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1), i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1] ? d[i - 2][j - 2] + 1 : 99); return d[a.length][b.length]; }

/* ===== yedek ===== */
async function sikistir(s) { const b = new TextEncoder().encode(s); if (!window.CompressionStream) return 'D' + btoa(String.fromCharCode(...b)); const r = new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new CompressionStream('deflate-raw'))).arrayBuffer()); let o = ''; for (let i = 0; i < r.length; i += 8192) o += String.fromCharCode(...r.subarray(i, i + 8192)); return 'Z' + btoa(o); }
async function ac2(k) { const h = Uint8Array.from(atob(k.slice(1)), c => c.charCodeAt(0)); if (k[0] === 'D') return new TextDecoder().decode(h); return new Response(new Blob([h]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).text(); }
const yedekAl = async () => { const y = { ...S }; return 'BB2-' + await sikistir(JSON.stringify(y)); };
async function yedekVer(k) { k = k.replace(/\s+/g, ''); if (!k.startsWith('BB2-')) throw 0; const x = JSON.parse(await ac2(k.slice(4))); if (!x || x.v !== 1 || typeof x.w !== 'object') throw 0; S = birlesik(x); kaydet(); }
