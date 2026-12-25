'use strict';
/* Soru türleri ve mini oyunlar. Hepsi {ok} ya da sonuç listesi döndürür. */
const alan = $('#alan'); let EV = null, KOMBO = 0, SINAV = false, SEVT = false;
const ev = () => EV || alan;
/* çift dokunuş: yeni ekran ya da cevap bandı açılır açılmaz gelen ikinci dokunuş okunmadan geçirmesin */
let SONK = 0, SONT = 0; const cizildi = () => { SONK = performance.now(); };
document.addEventListener('click', e => { if (BOT || !e.isTrusted || !e.target.closest) return; const t = performance.now(); if (e.target.closest('#alan .dgm,#alan .s,#bant .dgm') && t - SONK < 380 && t - SONT < 520) { e.stopPropagation(); e.preventDefault(); return; } SONT = t; }, true);
function kap(h, s = '') { SONK = performance.now(); const e = ev(); if (e === alan) alan._soz = null; e.classList.remove('tam'); e.innerHTML = `<div class="kap ${s}">${h}</div>`; if (e === alan) alan.scrollTop = 0; return e.firstElementChild; }
let ILM = 0; function ilmek(p) { ILM = p; const v = $('#ilmek'), g = v.clientWidth || 220; v.setAttribute('viewBox', `0 0 ${g} 36`); const y = v.firstElementChild; y.setAttribute('d', ipYolu(g, 20, Math.min(1, p), 9, 15)); y.setAttribute('stroke', 'var(--ip)'); }
function kombo(ok) { KOMBO = ok ? KOMBO + 1 : 0; const k = $('#kombo'); k.classList.toggle('var', KOMBO > 2 && !SINAV); k.textContent = KOMBO + ' seri'; if (ok) { S.para += KOMBO && KOMBO % 5 === 0 ? 3 : 1; S.say.dogru++; gorev('c'); if (KOMBO > 2) oyna(k, [{ scale: 1.35 }, { scale: 1 }], { duration: 200 }); } S.say.soru++; }
const OVGU = ['Çözüldü', 'Düğüm açıldı', 'Tam isabet', 'Aferin sana', 'İp gibi düzgün', 'Harika'], TES = ['Biraz dolaştı', 'Az kaldı', 'Bir ilmek kaçtı'];
const boya = s => kac(s).replace(/\[([^\]]+)\]/, '<mark>$1</mark>'), cipla = s => s.replace(/[\[\]]/g, ''), hedef = s => /\[([^\]]+)\]/.exec(s)[1];
/* boşluğun ardından gelen noktalama alt satıra düşmesin */
const bosl = (s, d) => kac(s).replace(/\[([^\]]+)\]([.,!?;:]*)/, (_, a, n) => `${n ? '<span class="tk2">' : ''}${d ? `<span class="bos dolu">${kac(d)}</span>` : '<span class="bos"></span>'}${n}${n ? '</span>' : ''}`);

/* cevap bandı: "Devam" denene kadar bekler */
function bant(ok, o = {}) {
  const b = $('#bant'); if (SINAV) return dur(ok ? 260 : 380); $('#tost').hidden = true;
  b.className = ok ? '' : 'yan'; b.innerHTML = `<div class="ic"><div class="st"><div><h3>${ok ? sec1(OVGU) : sec1(TES)}</h3></div>${o.ses ? sesD(o.ses) + yavasD(o.ses) : ''}</div>${o.cevap ? `<p class="cv en">${o.cevap}</p>` : ''}${o.tr ? `<p class="tr">${kac(o.tr)}</p>` : ''}${o.neden && (!ok || o.hep) ? `<p class="nd">${o.hep ? metinTr(o.neden) : tireli(kac(o.neden))}</p>` : ''}<button class="dgm">Devam</button></div>`; b.hidden = false; SONK = performance.now();
  const d = $('.dgm', b); setTimeout(() => d.focus({ preventScroll: true }), 30); const oto = ok && !o.hep && S.oto && !BOT; const e = ev().querySelector('.d'); if (e && e.scrollIntoView) e.scrollIntoView({ block: 'nearest' });
  return bekle(t => { let z = 0; const f = () => { clearInterval(z); b.hidden = true; sus(); t(); }; d.onclick = f; if (BOT) setTimeout(f, 5);
    /* doğru cevapta cümle okunup bitince kendiliğinden geçer; banda dokunmak bunu durdurur */
    if (oto) { const t0 = performance.now(), enaz = Math.min(9000, 1100 + $('.ic', b).textContent.length * 38); let bos = 0; d.classList.add('oto'); z = setInterval(() => { if (!d.isConnected) return clearInterval(z); const g = performance.now() - t0; bos = calan || YUK && g < 3500 ? 0 : bos + 1; if (g > (S.ses ? 900 : enaz) && bos >= 4 || g > 12000) f(); }, 100); b.onpointerdown = e => { if (e.target.closest('.dgm') !== d) { clearInterval(z); d.classList.remove('oto'); } }; } else b.onpointerdown = null; });
}
const sonra = (ok, e) => { kombo(ok); if (SINAV) return; ok ? (fxs.dogru(KOMBO), e && sac(...orta(e), 12)) : (fxs.yanlis(), e && e.classList.add('titre')); };
const botla = f => { if (BOT) setTimeout(f, 12); }, botY = () => BOT && Math.random() < (window.HATA || 0);

/* iki kelime dizisinin ortak iskeleti (en uzun ortak alt dizi): Y içinde yeri doğru olanların sıraları */
function hizala(T, Y) { const n = T.length, m = Y.length, L = Array.from({ length: n + 1 }, () => new Uint8Array(m + 1)); for (let i = n - 1; i >= 0; i--) for (let j = m - 1; j >= 0; j--) L[i][j] = T[i] === Y[j] ? L[i + 1][j + 1] + 1 : Math.max(L[i + 1][j], L[i][j + 1]); const y = new Set(), t = new Set(); let i = 0, j = 0; while (i < n && j < m) if (T[i] === Y[j]) { t.add(i); y.add(j); i++; j++; } else if (L[i + 1][j] >= L[i][j + 1]) i++; else j++; return { y, t }; }
/* yanlış cümlede neyin yanlış olduğunu bir cümleyle söyler */
function teshis(dogru, yaz) {
  const T0 = cipla(dogru).replace(/[.,!?;:“”"]/g, '').split(/\s+/).filter(Boolean), T = T0.map(w => duz(w)), Y = duz(yaz).split(' ').filter(Boolean); if (!Y.length || Y.length > T.length + 6) return ''; const h = hizala(T, Y), eks = T0.filter((_, i) => !h.t.has(i)), faz = Y.filter((_, j) => !h.y.has(j)), e2 = eks.map(w => duz(w));
  const yer3 = faz.filter(w => e2.includes(w)), ek2 = eks.filter(w => !faz.includes(duz(w))), fz2 = faz.filter(w => !e2.includes(w)); if (ek2.length + fz2.length > 4) return '';
  if (!ek2.length && !fz2.length && yer3.length) {
    /* iki cümle ters sıradaysa */
    const C = cipla(dogru).split(/(?<=[.!?])\s+/); if (C.length > 1) { const k = duz(C[0]).split(' ').length; if ([...T.slice(k), ...T.slice(0, k)].join(' ') === Y.join(' ')) return `Cümlelerin sırası ters. Önce “${C[0]}” denir.`; }
  }
  if (yer3.length) {
    /* yerinden oynayan parça bütün hâlde söylenir; yanındaki kelime zaten doğruysa öbür yanı gösterilir */
    const L = []; T.forEach((w, i) => { if (h.t.has(i) || !yer3.includes(w)) return; const s = L[L.length - 1]; s && s[1] === i - 1 ? s[1] = i : L.push([i, i]); }); if (!L.length || L.length > 1 && yer3.length > 3) return '';
    const [i, j] = L[0], P = T0.slice(i, j + 1).join(' '), s = T0[j + 1], o = T0[i - 1], y = Y.findIndex((_, q) => T.slice(i, j + 1).every((w, z) => Y[q + z] === w)); if (y < 0) return '';
    const sD = s && Y[y + j - i + 1] === duz(s), oD = o && Y[y - 1] === duz(o); if (!i) return `“${P}” cümlenin başına gelir.`; if (s && !sD) return `“${P}” burada “${s}” sözünden hemen önce gelir.`; if (o && !oD) return `“${P}” burada “${o}” sözünden hemen sonra gelir.`; return '';
  }
  /* yan yana olmayan kelimeler ayrı tırnakta */
  const obek = (H0, L, K) => { const r = []; H0.forEach((w, i) => { if (L.has(i)) return; const s = r[r.length - 1]; s && s[1] === i - 1 ? (s[0] += ' ' + w, s[1] = i) : r.push([w, i]); }); return r.map(x => `“${x[0]}”`).join(', '); }, eS = obek(T0, h.t), fS = obek(Y, h.y);
  if (ek2.length === 1 && fz2.length === 1) return `“${fz2[0]}” değil, “${ek2[0]}”.`; if (ek2.length && !fz2.length) return `Eksik kalan: ${eS}.`; if (fz2.length && !ek2.length) return `Fazla olan: ${fS}.`; if (ek2.length < 4 && fz2.length < 4) return `Sen ${fS} yazdın, burada ${eS} gerekiyor.`; return '';
}
/* verilen cevaba en çok benzeyen doğru cümle: teşhis ve renkler ona göre yapılır (yarıları ters kurmak hata sayılmasın) */
function enYakin(en, alt, y) { const T = cipla(en).split(/\s+/), Y = duz(y).split(' '), L = [cipla(en), ...(alt || []).map(cipla)]; for (let k = 2; k < T.length - 1; k++) { const r = [...T.slice(k), ...T.slice(0, k)].join(' '); if (dondur(cipla(en), r)) L.push(r.replace(/[.,]/g, '')); } let e = L[0], p = -1; L.forEach((c, i) => { const h = hizala(duz(c).split(' '), Y).t.size - i * .01; if (h > p + .02) { p = h; e = c; } }); return e; }
const nedenle = (a, b) => [a, b].filter(Boolean).join(' ');

/* ----- seçmeli soru ----- */
async function secmeli({ yon, ust, sec, d, iki, bant: B, ses, acilis }) {
  const k = kap(`<p class="yon">${yon}</p>${ust}<div class="sec ${iki ? 'iki' : ''}">${kar(sec).map(x => `<button class="s">${kac(x)}</button>`).join('')}</div>${SEVT ? '<div class="altd"><button class="dgm beyaz kucuk" id="blmz">Bilmiyorum</button></div>' : ''}`);
  if (acilis) setTimeout(() => soyle(acilis), 250); const L = $$('.sec .s', k);
  const e = await bekle(t => { L.forEach(b => b.onclick = () => t(b)); if ($('#blmz', k)) $('#blmz', k).onclick = ev2 => t(ev2.currentTarget); botla(() => { const z = botY(); t(L.find(b => (b.textContent === d) !== z) || L[0]); }); });
  const ok = e.textContent === d; L.forEach(b => { b.disabled = true; if (!SINAV) b.classList.add(b.textContent === d ? 'd' : b === e ? 'y' : 'sol'); else if (b === e) b.classList.add('sol'); });
  sonra(ok, e); if (B && B.doldur && !SINAV) { const s = $('.cm', k); if (s) s.innerHTML = B.doldur; } if (ses && !SINAV) soyle(ses); await bant(ok, B || {}); return { ok };
}
/* yanlış Türkçe / İngilizce seçenekler: aynı türden, anlamı farklı; ortak bir karşılığı bile olan kelime seçeneğe girmez */
const anlar = tr => tr.toLocaleLowerCase('tr').replace(/\([^)]*\)/g, '').split(/[,;/]/).map(x => x.trim()).filter(Boolean), esAnlam = (a, b) => { const A = anlar(a); return anlar(b).some(x => A.includes(x)); };
function celdir(k, havuz, n, al2) { const v = al2(k), g = new Set([v.toLowerCase()]), r = []; for (const x of [...kar(havuz.filter(x => x.tip === k.tip)), ...kar(havuz.filter(x => x.tip !== k.tip))]) { const y = al2(x); if (x.id === k.id || g.has(y.toLowerCase()) || x.en === k.en || (k.x && k.x.includes(x.en)) || (x.x && x.x.includes(k.en)) || esAnlam(x.tr, k.tr)) continue; g.add(y.toLowerCase()); r.push(y); if (r.length === n) break; } return r; }
const okunus = k => k.ok ? `<span class="ok">${k.ok}</span>` : '', emo = k => k.em ? `<div class="em">${k.em}</div>` : '';
const wS = k => `${k.sh}.w${k.j}`, wC = k => `${k.sh}.c${k.j}`, kB = k => ({ cevap: `${kac(k.en)}: ${kac(k.tr)}`, tr: '', ses: wS(k) });
const qSesAnlam = (k, h) => !S.ses && !BOT ? qAnlam(k, h) : secmeli({ yon: 'Dinle. Hangisini söyledi?', ust: `<div class="pano">${sesD(wS(k), 'buyuk')}</div>`, sec: [k.tr, ...celdir(k, h, 3, x => x.tr)], d: k.tr, acilis: wS(k), bant: kB(k) });
const qAnlam = (k, h) => secmeli({ yon: 'Bu ne demek?', ust: `<div class="pano"><div class="bs en">${kac(k.en)}</div>${okunus(k)}</div>`, sec: [k.tr, ...celdir(k, h, 3, x => x.tr)], d: k.tr, ses: wS(k), bant: { cevap: `${kac(k.en)}: ${kac(k.tr)}`, ses: wS(k) } });
const qTers = (k, h) => secmeli({ yon: 'İngilizcesi hangisi?', ust: `<div class="pano">${emo(k)}<div class="bs">${kac(k.tr)}</div></div>`, sec: [k.en, ...celdir(k, h, 3, x => x.en)], d: k.en, ses: wS(k), bant: kB(k) });
/* boşluk seçenekleri: şehrin aynı türden iki kelimesi (Türkçesi görünür, karışabilecekler x listesinde elenir) ve bir uzak kelime */
const boslukSec = (k, h) => { const d = hedef(k.c); if (d.toLowerCase() !== k.en.toLowerCase() || !h) return [d, ...k.y]; const b = d[0] !== k.en[0], A = celdir({ ...k, tip: k.tip }, h.filter(x => x.tip === k.tip && x.sh === k.sh), 2, x => x.en).map(w => b ? w[0].toUpperCase() + w.slice(1) : w), L = [...A]; for (const w of kar(k.y)) if (L.length < 3 && !L.some(q => q.toLowerCase() === w.toLowerCase())) L.push(w); return [d, ...L]; };
/* B1 ve B2'de cümlenin Türkçesi istenirse açılır */
const trG = (tr, i) => bol(+i) > 1 && !SINAV ? `<p class="kt" hidden>${kac(tr)}</p><button class="trac">Türkçesine bak</button>` : `<p class="kt">${kac(tr)}</p>`;
document.addEventListener('click', e => { const b = e.target.closest('.trac'); if (b) { b.previousElementSibling.hidden = false; b.remove(); } });
const qBosluk = (k, h) => { const d = hedef(k.c); return secmeli({ yon: 'Eksik kelimeyi seç', ust: `<div class="pano"><p class="cm en">${bosl(k.c)}</p><p class="kt">${kac(k.ct)}</p></div>`, sec: boslukSec(k, h || (IC_[k.sh] || {}).kel), d, iki: 1, ses: wC(k), bant: { cevap: boya(k.c), tr: `${k.en}: ${k.tr}`, ses: wC(k), doldur: bosl(k.c, d) } }); };

/* ----- harf ilmeği: kelimeyi harflerden diz ----- */
async function qHarf(k, dinle) {
  if (!S.ses && !BOT) dinle = false;
  const w = k.en, uz = w.replace(/[^a-zA-Z]/g, '').length, par = [], tok = [];
  if (uz <= 9) [...w].forEach(c => tok.push(c)); else { let b = ''; [...w].forEach((c, i) => { if (/[a-z]/i.test(c)) { b += c; if (b.length === (uz > 14 ? 3 : 2)) { tok.push(b); b = ''; } } else { if (b) tok.push(b); b = ''; tok.push(c); } }); if (b) tok.push(b); }
  const H = tok.filter(t => /[a-z]/i.test(t)), ek = uz <= 9 ? kar([...'aeioutrnslm'].filter(c => !w.toLowerCase().includes(c))).slice(0, uz < 5 ? 2 : 1) : [];
  const E = kap(`<p class="yon">${dinle ? 'Dinle ve harfleri ipe diz' : 'İngilizcesini harf harf diz'}</p><div class="pano">${dinle ? sesD(wS(k), 'buyuk') : `${emo(k)}<div class="bs or">${kac(k.tr)}</div>`}</div><div class="dizi harf bosken" data-b="${H.length} ${uz > 9 ? 'parça' : 'harf'}"></div><div class="torba harf">${kar([...H, ...ek]).map(c => `<button class="bon">${c}</button>`).join('')}</div><div class="altd"><button class="dgm beyaz kucuk" id="bilmem">${SINAV ? 'Bilmiyorum, geç' : 'Hatırlamadım, göster'}</button></div>`);
  if (dinle) setTimeout(() => soyle(wS(k)), 250); const D = $('.dizi', E), dz = []; let hata = false;
  const sabit = () => { while (dz.length < tok.length && !/[a-z]/i.test(tok[dz.length])) { const s = document.createElement('span'); s.style.width = '16px'; s.textContent = tok[dz.length] === ' ' ? '' : tok[dz.length]; D.append(s); dz.push(null); } };
  const son = await bekle(t => {
    const bas = b => { sabit(); const i = dz.length; if (i >= tok.length) return; D.classList.remove('bosken'); if (b.textContent.toLowerCase() === tok[i].toLowerCase()) { fxs.tik(i); const c = document.createElement('span'); c.className = 'bon'; c.textContent = b.textContent; D.append(c); dz.push(1); b.classList.add('gitti'); b.disabled = true; sabit(); if (dz.length >= tok.length) t(1); } else { hata = (hata || 0) + 1; fxs.geri(); b.classList.remove('titre'); void b.offsetWidth; b.classList.add('titre'); if (hata >= 3) t(0); } };
    $$('.torba .bon', E).forEach(b => b.onclick = () => bas(b)); $('#bilmem', E).onclick = () => t(0);
    const tus = e => { if (!E.isConnected) return removeEventListener('keydown', tus); if (e.key.length === 1) { const b = $$('.torba .bon:not(.gitti)', E).find(b => b.textContent.toLowerCase() === e.key.toLowerCase()); if (b) bas(b); } }; addEventListener('keydown', tus);
    botla(() => { if (botY()) return t(0); let n = 0; const g = () => { sabit(); if (n++ > 40 || dz.length >= tok.length) return; const b = $$('.torba .bon:not(.gitti)', E).find(b => b.textContent.toLowerCase() === tok[dz.length].toLowerCase()); if (b) bas(b); setTimeout(g, 1); }; g(); });
  });
  const ok = !!son && !(hata > 1); sonra(ok, D); soyle(wS(k)); await bant(ok, { cevap: `${kac(w)}: ${kac(k.tr)}`, ses: wS(k), neden: son ? 'Birkaç harf karıştı. Birazdan bir daha soracağım.' : '' }); return { ok };
}

/* ----- cümle dizme ----- */
/* “X ile başla” denmişse cevap gerçekten öyle başlamalı */
const basUy = (b, y) => !b || (' ' + ac1(y) + ' ').startsWith(' ' + ac1(b) + ' ') || duz(y).startsWith(duz(b)), basIste = y => { const m = /“([^”]+)” ile başla/.exec(y || ''); return m && /^[A-Za-z' ,-]+$/.test(m[1]) ? m[1].replace(/[,…]/g, '').trim() : ''; };
/* dikte: başka bir doğru cümle kurulduysa İngilizcesi yanlış denmez */
const kayitta = (y, en, L) => L.some(a => duz(cipla(a)) === duz(y)) || L.length && dondur(cipla(en), y) ? 'Bu da doğru İngilizce, ama kayıtta yukarıdaki gibi söyleniyor. Bir daha dinle.' : '';
const OZEL = new Set(SOZEL);
const parcala = s => { const t = cipla(s).replace(/\s+/g, ' ').trim().split(' '); return t.map((w, i) => { let x = w.replace(/[.!?;:]+$/, '').replace(/,$/, ''); if (i === 0 && !/^I('|$)/.test(x) && !OZEL.has(x.replace(/'s$/, ''))) x = x[0].toLowerCase() + x.slice(1); return x; }).filter(Boolean); };
async function dizme({ yon, ust, en, alt = [], ek = [], ses, acilis, tr, neden, esnek, yan = [], kayit = [], basla = '' }) {
  const T = parcala(en), H = new Set(T.map(x => x.toLowerCase())), E2 = SINAV && !acilis ? [] : kar([...new Set(ek.map(x => /^I('|$)/.test(x) || OZEL.has(x.replace(/'s$/, '')) ? x : x[0].toLowerCase() + x.slice(1)))]).filter(x => !H.has(x.toLowerCase())).slice(0, T.length > 9 ? 1 : 2);
  const E = kap(`<p class="yon">${yon}</p>${ust}<div class="dizi bosken" data-b="${T.length} kelimelik cümle. Kelimelere dokun, ipe dizilsin."></div><div class="torba">${kar([...T, ...E2]).map((w, i) => `<button class="bon en" data-n="${i}">${kac(w)}</button>`).join('')}</div><div class="altd"><button class="dgm" id="bak" disabled>Kontrol et</button></div>`);
  const D = $('.dizi', E), bak = $('#bak', E); if (acilis) setTimeout(() => soyle(acilis), 250);
  const koy = b => { const c = document.createElement('button'); c.className = 'bon en'; c.textContent = b.textContent; c.onclick = () => { fxs.geri(); c.remove(); b.classList.remove('gitti'); b.disabled = false; gun(); }; D.append(c); b.classList.add('gitti'); b.disabled = true; fxs.tik(D.children.length); gun(); }, gun = () => { D.classList.toggle('bosken', !D.children.length); bak.disabled = D.children.length < Math.min(2, T.length); };
  $$('.torba .bon', E).forEach(b => b.onclick = () => koy(b));
  /* Türkçesinden dizerken fazladan verilen kelimeyle başka bir doğru cümle de kurulabilir; bilinen bir hata değilse bir kez yumuşak uyarı verilir */
  let y, ok; for (let k = 0; ; k++) {
    await bekle(t => { bak.onclick = t; botla(() => { $$('.bon', D).forEach(b => b.click()); const L = botY() ? kar(T) : T; L.forEach(w => { const b = $$('.torba .bon:not(.gitti)', E).find(b => b.textContent === w); if (b) koy(b); }); setTimeout(t, 5); }); });
    y = $$('.bon', D).map(b => b.textContent).join(' '); ok = [en, ...alt].some(a => duz(cipla(a)) === duz(y) || ac1(cipla(a)) === ac1(y)) || !!esnek && basUy(basla, y) && [en, ...alt].some(a => dondurY(cipla(a), y) || esnek > 1 && thatsiz(cipla(a)).some(q => ayni(q, y))); if (ok || k || SINAV || acilis || BOT || yan.some(q => duz(q) === duz(y))) break;
    const fz = $$('.bon', D).map(b => b.textContent).filter(w => !H.has(w.toLowerCase())), n = $$('.bon', D).length; if (!fz.length && n === T.length) break;
    fxs.geri(); D.classList.add('titre'); setTimeout(() => D.classList.remove('titre'), 350); tost(fz.length ? `Bu cümlede “${fz[0]}” kelimesine gerek yok. Bir daha bak.` : `Cümle ${T.length} kelimelik, sen ${n} kelime dizdin.`);
  }
  const yk = $$('.bon', D), en2 = ok || acilis ? cipla(en) : enYakin(en, alt, y), hz = hizala(parcala(en2).map(w => w.toLowerCase()), yk.map(b => b.textContent.toLowerCase())).y; yk.forEach((b, i) => { b.onclick = null; if (!SINAV) b.classList.add(ok || hz.has(i) ? 'd' : 'y'); }); bak.disabled = true;
  sonra(ok, D); if (ses && !SINAV) soyle(ses); const baska = ok && !SINAV && !acilis && duz(cipla(en)).split(' ').sort().join(' ') !== duz(y).split(' ').sort().join(' '); await bant(ok, { cevap: boya(en), tr, ses, hep: baska ? 1 : 0, neden: baska ? `Senin cümlen de doğru: “${nokta(y, [en, ...alt])}” Bu derste alıştırdığımız biçim yukarıdaki.` : ok ? neden : !basUy(basla, y) ? nedenle(`“${basla}” ile başlaman isteniyordu.`, neden) : kayitta(y, en, kayit) || nedenle(teshis(en2, y), en2 === cipla(en) || !teshis(en2, y) ? neden : '') }); return { ok };
}
/* oyuncunun cümlesi, eşleştiği doğru cevabın noktalamasıyla yazılır */
const nokta = (y, L) => { const u = L.map(cipla).find(a => duz(a) === duz(y) || ac1(a) === ac1(y)) || y; const z = u[0].toUpperCase() + u.slice(1); return /[.!?]$/.test(z) ? z : z + '.'; };
/* düğüm maddesi: {i şehir, k düğüm, j sıra, s, tr, w, n, alt} */
const madde = (c, k, j) => { const m = c.d[k].m[j]; return { i: c.no, k, j, id: `${c.no}.${k}`, s: m[0], tr: m[1], w: m[2], n: m[3], alt: m[4] || [] }; };
const mSes = m => `${m.i}.m${m.k}.${m.j}`, mP = m => `<div class="pano"><p class="cm en">${bosl(m.s)}</p><p class="kt">${kac(m.tr)}</p></div>`;
const mBasi = m => /^\[/.test(m.s), mSecenek = m => { const d = hedef(m.s); return [d, ...m.w.map(w => mBasi(m) ? w[0].toUpperCase() + w.slice(1) : w)]; };
const mSec = m => { const L = mSecenek(m), d = L[0]; return secmeli({ yon: 'Düğümü doğru ilmekle bağla', ust: mP(m), sec: L, d, iki: Math.max(...L.map(x => x.length)) < 17, ses: mSes(m), bant: { cevap: boya(m.s), tr: m.tr, neden: m.n, ses: mSes(m), doldur: bosl(m.s, d) } }); };
const ekler = m => [...new Set(m.w.flatMap(w => w.split(' ')))].filter(x => x.length > 1);
const mDiz = m => ikiCumle(m.s) ? mSec(m) : dizme({ yon: 'Türkçesine bak, cümleyi diz', ust: `<div class="pano"><p class="cm">${kac(m.tr)}</p></div>`, en: m.s, alt: m.alt, ek: ekler(m), ses: mSes(m), tr: m.tr, neden: m.n, esnek: 2, yan: m.w.map(w => m.s.replace(/\[[^\]]+\]/, w)) });
const mDikte = m => !S.ses && !BOT ? mDiz(m) : ikiCumle(m.s) ? mYaz(m) : dizme({ yon: 'Dinle, duyduğun cümleyi diz', ust: `<div class="pano">${sesD(mSes(m), 'buyuk')}<div class="sesd">${yavasD(mSes(m))}</div></div>`, en: m.s, ek: ekler(m), ses: mSes(m), acilis: mSes(m), tr: m.tr, neden: m.n, kayit: [m.s, ...m.alt] });
const kDikte = k => !S.ses && !BOT ? kYaz(k) : dizme({ yon: 'Dinle, duyduğun cümleyi diz', ust: `<div class="pano">${sesD(wC(k), 'buyuk')}<div class="sesd">${yavasD(wC(k))}</div></div>`, en: k.c, ek: k.y, ses: wC(k), acilis: wC(k), tr: k.ct });

/* ----- hata avı: dolaşık parçaya dokun, sonra doğrusunu seç ----- */
async function mAv(m) {
  const L = mSecenek(m), y = sec1(L.slice(1)), [a, b] = m.s.split(/\[[^\]]+\]/), t0 = a.trim().split(/\s+/).filter(Boolean), t1 = y.split(' '), t2 = b.trim().split(/\s+/).filter(Boolean); if (/^[.,!?;:]/.test(b)) { t1[t1.length - 1] += t2.shift(); }
  const E = kap(`<p class="yon">Dolaşık bu cümlede bir yeri bozdu. Bozuk yere dokun.</p><div class="pano"><p class="kt" style="margin:0">${kac(m.tr)}</p></div><div class="torba" style="padding:8px 0">${[...t0.map(w => [w, 0]), ...t1.map(w => [w, 1]), ...t2.map(w => [w, 0])].map(([w, h]) => `<button class="bon en" ${BOT ? `data-h="${h}"` : ''}>${kac(w)}</button>`).join('')}</div>`);
  const B = $$('.torba .bon', E), n0 = t0.length, ort = hizala(L[0].toLowerCase().split(' '), t1.map(w => duz(w))).y, D0 = L[0].toLowerCase().split(' '), Y0 = t1.map(w => duz(w)), ayniK = [...D0].sort().join(' ') === [...Y0].sort().join(' '), fark = ayniK ? t1.map((_, i) => i) : t1.map((_, i) => i).filter(i => !ort.has(i)), eksik = !fark.length ? D0.filter(w => !Y0.includes(w)).join(' ') : '';
  /* yalnız kelime eksikse eksiğin iki yanı da doğru sayılır */
  const kom = []; if (eksik) { const z = D0.findIndex(w => !Y0.includes(w)); kom.push(n0 + z - 1, n0 + z); } const hd = new Set((fark.length ? fark.map(i => n0 + i) : kom).map(i => B[i]).filter(Boolean)); if (!hd.size) t1.forEach((_, i) => hd.add(B[n0 + i]));
  const e = await bekle(t => { B.forEach(b => b.onclick = () => t(b)); botla(() => t(botY() && t0.length ? B[0] : [...hd][0])); }), bul = hd.has(e) || !eksik && t1.length > 1 && B.indexOf(e) >= n0 && B.indexOf(e) < n0 + t1.length; B.forEach(b => { b.onclick = null; if (hd.has(b)) b.classList.add('y'); });
  bul ? fxs.kes() : fxs.yanlis(); await dur(bul ? 350 : 700);
  const s2 = await bekle(t => { const d = document.createElement('div'); d.innerHTML = `<p class="yon" style="margin-bottom:10px">${eksik ? (bul ? 'Buldun, burada bir kelime eksik. Doğrusu hangisi?' : 'Kırmızı kelimelerin arasında bir kelime eksik. Doğrusu hangisi?') : bul ? 'Buldun. Doğrusu hangisi?' : 'Bozuk yer kırmızı olan. Doğrusu hangisi?'}</p><div class="sec">${kar(L.filter(x => x !== y)).map(x => `<button class="s en">${kac(x)}</button>`).join('')}</div>`; E.append(d); d.scrollIntoView({ block: 'nearest' }); $$('.s', d).forEach(b => b.onclick = () => t(b)); botla(() => t($$('.s', d).find(b => b.textContent === L[0]))); });
  const ok = bul && s2.textContent === L[0]; $$('.sec .s', E).forEach(b => { b.disabled = true; if (!SINAV) b.classList.add(b.textContent === L[0] ? 'd' : b === s2 ? 'y' : 'sol'); }); sonra(ok, s2); if (!SINAV) soyle(mSes(m)); await bant(ok, { cevap: boya(m.s), tr: m.tr, neden: m.n, ses: mSes(m) }); return { ok };
}

/* ----- yazma: eksik parçayı ya da cümleyi klavyeyle yaz ----- */
const BAGLAC = 'however|nevertheless|nonetheless|therefore|moreover|furthermore|on the other hand|as a result|consequently|in contrast|even so|in addition';
const virgulHata = (d, v) => { const r = new RegExp(`[.;]\\s*(${BAGLAC})\\b`, 'i').exec(d); if (!r) return ''; const w = r[1].toLowerCase(), t = v.toLowerCase(); return t.includes(w) && t.indexOf(w) > 3 && !new RegExp(`[.;!?]\\s*${w}`).test(t) ? w : ''; };
const ISLEV = new Set('a an the in on at to of for from by is are was were be been am do does did has have had he she it they we you i his her its their my your our this that these those than then as so who whom whose which what where when not no and or but if'.split(' '));
/* z yazılan, h doğru: fark yalnız harf hatasıysa true; ek, tanımlık, zamir ya da başka bir gerçek kelimeyse dilbilgisi hatasıdır */
function yazimHatasi(z, h, yan = []) { if (yan.some(x => duz(x) === z)) return false; const a = z.split(' '), b = h.split(' '); if (a.length !== b.length) return a.join('') === b.join(''); const g = w => w.replace(/(ing|ied|ies|ed|es|er|est|ly|s|d)$/, ''); for (let i = 0; i < a.length; i++) { if (a[i] === b[i]) continue; if (ISLEV.has(a[i]) || g(a[i]) === g(b[i]) || g(a[i]) === b[i] || a[i] === g(b[i]) || SOZ && (SOZ.k[a[i]] || SOZ.b[a[i]])) return false; } return true; }
/* tek başına yazılan kısaltma: “'s” = is */
const KIS = { "'s": 'is|has', "'re": 'are', "'m": 'am', "'ll": 'will', "'ve": 'have', "'d": 'would|had' }, gercekMi = v => duz(v).split(' ').every(w => ISLEV.has(w) || w.length < 2 || SOZ && !!anlam(w));
async function yazdir({ yon, ust, d, alt = [], ses, acilis, tr, neden, tam, cevap, yardim, yan = [], sade, uyar, basla = '', kayit, that, dinle }) {
  const E = kap(`<p class="yon">${yon}</p>${ust}<textarea class="giris en tekst" rows="1" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="done" aria-label="Cevabın" placeholder="Buraya yaz"></textarea><p class="yon ustyazi" id="ipucu" hidden></p><div class="altd">${yardim ? '<button class="dgm beyaz kucuk" id="yrd">Kelimeleri ver, ben dizeyim</button>' : ''}<button class="dgm" id="bak">Kontrol et</button></div>`);
  const g = $('.giris', E), boy = () => { g.style.height = 'auto'; g.style.height = g.scrollHeight + 'px'; }, dg = () => { const v = sayiYaz(sade ? sade(g.value) : g.value); return [d, ...alt].some(a => ayni(a, v) || KIS[duz(v)] && KIS[duz(v)].split('|').includes(duz(a)) || basUy(basla, v) && (dondurY(a, v) || that && thatsiz(a).some(q => ayni(q, v)))); }; if (acilis) setTimeout(() => soyle(acilis), 250); if (matchMedia('(hover:hover)').matches) g.focus(); let yakin = false, r, vir = 0, uy = 0; g.oninput = () => { if (/\n/.test(g.value)) g.value = g.value.replace(/\s*\n\s*/g, ' '); boy(); };
  for (;;) {
    r = await bekle(t => { $('#bak', E).onclick = () => g.value.trim() && t(1); g.onkeydown = e => { if (e.key === 'Enter') { e.preventDefault(); if (g.value.trim()) t(1); } }; if (yardim) $('#yrd', E).onclick = () => t(2); botla(() => { g.value = botY() ? 'zzz zzz' : d; t(1); }); });
    if (r === 2) return yardim(); const vh = virgulHata(d, g.value), ok = dg() && !(vh && vir); if (vh && dg() && !vir++) { const p = $('#ipucu', E); p.hidden = false; p.textContent = `“${vh}” iki cümleyi virgülle bağlayamaz. Önüne nokta ya da noktalı virgül koy.`; g.classList.add('titre'); setTimeout(() => g.classList.remove('titre'), 350); continue; } if (ok) break;
    if (uyar && !uy && !BOT) { const u = uyar(sade ? sade(g.value) : g.value); if (u) { uy = 1; const p = $('#ipucu', E); p.hidden = false; p.textContent = u; g.classList.add('titre'); setTimeout(() => g.classList.remove('titre'), 350); continue; } }
    const z = duz(sade ? sade(g.value) : g.value), h = duz(d); if (!yakin && !SINAV && z !== h && h.length > 1 && uzak(z, h) <= (h.length > 14 ? 2 : 1) && yazimHatasi(z, h, yan)) { yakin = true; const p = $('#ipucu', E); p.hidden = false; p.textContent = 'Çok yaklaştın. Yazımına bir daha bak.'; g.classList.add('titre'); setTimeout(() => g.classList.remove('titre'), 350); continue; } break;
  }
  const ok = dg() && !virgulHata(d, g.value); $('#ipucu', E).hidden = true; g.blur(); g.disabled = true; g.style.boxShadow = `inset 0 0 0 3px var(--${SINAV ? 'vurgu' : ok ? 'dogru' : 'yanlis'})`; sonra(ok, g); if (ses && !SINAV) soyle(ses); await bant(ok, { cevap: cevap || kac(d), tr, neden: ok ? neden : !basUy(basla, g.value) ? nedenle(`“${basla}” ile başlaman isteniyordu.`, neden) : kayit && kayit(g.value) || nedenle(dinle && gercekMi(g.value) ? `Kayıtta “${d}” deniyor.` : d.split(' ').length > 3 ? teshis(enYakin(d, alt, sade ? sade(g.value) : g.value), sade ? sade(g.value) : g.value) : teshis(d, sade ? sade(g.value) : g.value), typeof neden === 'function' ? neden(g.value) : neden), ses }); return { ok };
}
/* sesi kapalı oynayan için kayıt yoktur: maddenin öbür doğru biçimleri de geçer */
const mAltH = m => { const [a, b] = m.s.split(/\[[^\]]+\]/).map(x => duz(x)); return (m.alt || []).map(x => duz(cipla(x))).filter(x => x.startsWith(a) && x.endsWith(b) && x.length > a.length + b.length).map(x => x.slice(a.length, x.length - b.length).trim()).filter(Boolean); };
const mYaz = m => !S.ses && !BOT ? yazdir({ yon: 'Türkçesine bak, eksik parçayı yaz', ust: `<div class="pano"><p class="cm en">${bosl(m.s)}</p><p class="kt">${kac(m.tr)}</p></div>`, d: hedef(m.s), alt: mAltH(m), tr: m.tr, neden: m.n, cevap: boya(m.s), yan: m.w }) : yazdir({ dinle: 1, yon: 'Dinle, eksik parçayı yaz', ust: `<div class="pano"><p class="cm en">${bosl(m.s)}</p><p class="kt">${kac(m.tr)}</p><div class="sesd">${sesD(mSes(m))}${yavasD(mSes(m))}</div></div>`, d: hedef(m.s), ses: mSes(m), acilis: mSes(m), tr: m.tr, neden: m.n, cevap: boya(m.s), yan: m.w, kayit: v => m.alt.some(a => duz(cipla(a)) === duz(m.s.replace(/\[[^\]]+\]/, v))) ? 'Bu da doğru İngilizce, ama kayıtta yukarıdaki gibi söyleniyor. Bir daha dinle.' : '' });
const kYaz = k => yazdir({ yon: 'Eksik kelimeyi yaz', ust: `<div class="pano"><p class="cm en">${bosl(k.c)}</p><p class="kt">${kac(k.ct)}</p><p class="ok">“${kac(hedef(k.c)[0])}” ile başlıyor, ${hedef(k.c).includes(' ') ? hedef(k.c).split(' ').length + ' kelime, ' : ''}${hedef(k.c).replace(/[^a-z]/gi, '').length} harf</p></div>`, d: hedef(k.c), ses: wC(k), tr: `${k.en}: ${k.tr}`, cevap: boya(k.c) });
/* dönüştürme: B1 ve üstünde yazarak (istenirse dizerek), öncesinde dizerek */
function donustur(c, k, j) {
  const [a, b, y, alt = [], nd = ''] = c.d[k].x[j], ses = `${c.no}.t${k}.${j}`, ust = `<div class="pano"><p class="cm en">${kac(a)}</p><p class="kt"><b>${kac(y)}</b></p></div>`, basla = basUy(basIste(y), b) ? basIste(y) : '', diz = () => dizme({ yon: 'Cümleyi istenen biçimde yeniden diz', ust, en: b, alt, ek: parcala(a), ses, tr: y, neden: nd, esnek: /\bthat\b/i.test(y) ? 1 : 2, basla });
  return bol(c.no) < 2 ? diz() : yazdir({ yon: 'Aynı cümleyi istenen biçimde yaz', ust, d: b, alt, ses, tr: y, neden: nd, yardim: diz, basla, that: !/\bthat\b/i.test(y) });
}

/* ===== kuyruk: yanlış olan, iki kez doğru bilinene kadar geri gelir; aynı soru arka arkaya iki kez sorulmaz ===== */
async function kuyruk(L, bas = 0, pay = 1) { return blok(b => kuyruk0(L, bas, pay, b), bas + pay); }
/* soru anahtarı: yarım kalan bölümde cevaplanmış soruyu tanımak için */
const soruAd = (x, i, cift) => x.m && x.m.j !== undefined ? `m${x.m.k}.${x.m.j}` : x.id && !cift.has(x.id) ? 'i' + x.id : 'n' + i;
async function kuyruk0(L, bas, pay, b) {
  const say = {}, cift = new Set(); L.forEach(x => { if (x.id) { say[x.id] = (say[x.id] || 0) + 1; if (say[x.id] > 1) cift.add(x.id); } }); const K = b !== undefined && S.yar[YK], ara = K && K.a && K.a.b === b ? K.a.d : {}, S0 = [], q = []; if (K) K.a = { b, d: ara };
  L.forEach((x, i) => { const y = { ...x, borc: 1, ad: soruAd(x, i, cift) }; const e = ara[y.ad]; if (e !== undefined) { y.ilk = Array.isArray(e) ? !!e[0] : !!e; S0.push({ x: y, ok: y.ilk }); if (Array.isArray(e) && e[1] > 0) { y.borc = e[1]; q.push(y); } } else q.push(y); }); const n = L.length; let bitti2 = n - q.length; ilmek(bas + pay * bitti2 / n);
  while (q.length) { const x = q.shift(), { ok } = await x.f(); if (x.ilk === undefined) { x.ilk = ok; S0.push({ x, ok }); x.son && x.son(ok); }
    /* yanlışta soru önce başka biçimde, sonra ilk biçimiyle döner */
    if (ok) x.borc = q.length ? x.borc - 1 : 0; else x.borc = x.tek || q.length < 3 ? 1 : 2; if (x.borc > 0) { if (x.f2) [x.f, x.f2] = [x.f2, x.f]; q.splice(Math.min(q.length, (ok ? 5 : 3) + (Math.random() * 2 | 0)), 0, x); } else bitti2++; if (K) ara[x.ad] = [x.ilk ? 1 : 0, Math.max(0, x.borc)]; ilmek(bas + pay * bitti2 / n); kaydet(); }
  return S0;
}
/* ===== yarım kalan durak: biten bölümler ve cevaplanan sorular saklanır, dönünce oradan sürer =====
   S.yar = { "31.d1": { s: [[{ok, id, m}…]…], a: {b: bölüm, d: {soru: 1}}, …durağın kendi notu } } en çok 8 durak */
let OYUNDA = false, YK = '', YB = 0, YC = null, YILK = 1;
const yarimDolu = K => !!K && (K.s.length > 0 || !!K.a && Object.keys(K.a.d).length > 0 || !!K.m || !!K.v || !!K.z || !!K.y || !!K.x && !!K.x.a);
function yarimAc(c, k) { YK = k; YB = 0; YC = c; for (const q of Object.keys(S.yar)) if (q !== k && !yarimDolu(S.yar[q])) delete S.yar[q]; const L = Object.keys(S.yar).filter(q => q !== k); while (L.length > 7) delete S.yar[L.shift()]; const K = S.yar[k] || { s: [] }; delete S.yar[k]; S.yar[k] = K; YILK = yarimDolu(K) ? 1 : 0; }
async function blok(f, p) {
  if (!YK) return f(); const j = YB++, K = S.yar[YK]; if (K && j < K.s.length) { if (p) ilmek(p); return K.s[j].map(q => ({ ok: !!q.o, id: q.i, bos: q.b, eski: 1, x: { id: q.i, m: q.m ? madde(YC, q.m[0], q.m[1]) : undefined } })); }
  OYUNDA = !/=> kuyruk0\(/.test(f.toString()); let r; try { r = await f(j); } finally { OYUNDA = false; } if (K && Array.isArray(r)) { K.s[j] = r.map(q => { const m = q.x && q.x.m, id = q.id !== undefined ? q.id : q.x && q.x.id; return { o: q.ok ? 1 : 0, ...(id !== undefined ? { i: id } : {}), ...(m && m.j !== undefined ? { m: [m.k, m.j] } : {}), ...(q.bos ? { b: 1 } : {}) }; }); K.a = null; kaydet(); } return r;
}

/* mini oyun ilk kez açılınca nasıl oynandığını gösterir */
const NASIL = { kosu: ['Kapı koşusu', 'Yukarıdaki soruyu oku. Doğru cevap hangi kapıdaysa yolun o tarafına dokun, Bavi oraya koşar.'], ucan: ['Uçan yumaklar', 'Yumaklar havaya fırlayacak. Doğru cevabı taşıyan yumağa dokun.'], balik: ['Balık avı', 'Doğru cevabı taşıyan balığa dokun, olta onu yakalasın.'], kule: ['Kule', 'Doğru bloğu seç, kule bir kat yükselsin. Yanlış blok kuleyi sallar.'], tren: ['Cümle treni', 'Vagonlara cümledeki sırayla dokun. Hepsi lokomotifin arkasına dizilsin.'], tirman: ['Halata tırman', 'Cümle doğru mu, yanlış mı? Bildikçe Bavi tepeye yaklaşır.'], ayikla: ['Ayıkla', 'Karttaki söz hangi sepetin? Sepete dokun ya da kartı oraya sürükle.'], bagla: ['İp bağla', 'Önce İngilizcesine, sonra Türkçesine dokun. Aralarına ip gerilsin.'], avla: ['Kelime avı', 'Aşağıdaki Türkçelerin İngilizcesi tabloda gizli. Harflerin üstünden parmağınla geç.'], bulmaca: ['Çengel bulmaca', 'Türkçesini oku, İngilizcesini kutulara yaz. Kesişen harfler sana yardım eder.'], hafiza: ['Hafıza kartları', 'Her seferinde iki kart çevir. İngilizcesiyle Türkçesini aynı anda bul.'] };
async function nasil(t) { if (BOT || EV || S.ipuc[t]) return; const [a, b] = NASIL[t]; kap(`${bavi('dans', takim())}<h2>${a}</h2><p>${b}</p>${dgmI('Anladım, başla')}`, 'sonuc'); await ileri(); S.ipuc[t] = 1; kaydet(); }
/* oyun bitince kısa bir kutlama */
async function oyunSonu(s = 'Tamamdır!') { if (BOT) return; fxs.bayram(); konfeti(); tost(s); await dur(900); }

/* ===== ip bağla: İngilizce ile Türkçeyi ipliklerle eşleştir ===== */
const uzn = s => Math.max(...s.split(/[\s-]+/).map(w => w.length)) > 11 ? 'uzn' : '';
async function bagla(K, sesli = true) {
  await nasil('bagla');
  const E = kap(`<p class="yon">Önce İngilizcesine, sonra Türkçesine dokun</p><div class="bagla"><svg aria-hidden="true"></svg></div>`), B = $('.bagla', E), svg = $('svg', B), a = kar(K), b = kar(K), hata = new Set(); let s = null, n = 0;
  K.forEach((_, i) => { B.insertAdjacentHTML('beforeend', `<button class="s en ${uzn(a[i].en)}" data-y="0" data-i="${a[i].id}">${kac(a[i].en)}</button><button class="s ${uzn(b[i].tr)}" data-y="1" data-i="${b[i].id}">${kac(b[i].tr)}</button>`); });
  const ciz = (p, q, c, gec) => { const r = B.getBoundingClientRect(), x = p.getBoundingClientRect(), y = q.getBoundingClientRect(), x1 = x.right - r.left - 3, y1 = x.top + x.height / 2 - r.top, x2 = y.left - r.left + 3, y2 = y.top + y.height / 2 - r.top, o = document.createElementNS('http://www.w3.org/2000/svg', 'path'); o.setAttribute('d', `M${x1} ${y1}C${x1 + 44} ${y1 + 18} ${x2 - 44} ${y2 - 18} ${x2} ${y2}`); o.setAttribute('stroke', c); svg.append(o); const u = o.getTotalLength(); if (!RM) oyna(o, [{ strokeDasharray: `0 ${u}` }, { strokeDasharray: `${u} 0` }], { duration: 220 }); if (gec) setTimeout(() => o.remove(), 420); };
  await bekle(t => {
    const bas = e => { if (e.classList.contains('ok2')) return; if (sesli && e.dataset.y === '0') { const k = K.find(k => k.id === e.dataset.i); soyle(wS(k)); } if (!s || s.dataset.y === e.dataset.y) { if (s) s.classList.remove('sc'); s = e; e.classList.add('sc'); fxs.tik(1); return; }
      const [p, q] = s.dataset.y === '0' ? [s, e] : [e, s]; s.classList.remove('sc'); s = null; if (p.dataset.i === q.dataset.i) { ciz(p, q, YUN[n % 5]); p.classList.add('ok2'); q.classList.add('ok2'); kombo(true); fxs.dogru(KOMBO); sac(...orta(q), 8); if (++n === K.length) setTimeout(t, BOT ? 5 : 650); } else { hata.add(p.dataset.i); hata.add(q.dataset.i); kombo(false); fxs.yanlis(); ciz(p, q, '#d0342f', 1);[p, q].forEach(x => { x.classList.remove('titre'); void x.offsetWidth; x.classList.add('titre'); }); } };
    $$('.s', B).forEach(e => e.onclick = () => bas(e)); botla(() => { a.forEach(k => { bas($(`[data-y="0"][data-i="${k.id}"]`, B)); bas($(`[data-y="1"][data-i="${k.id}"]`, B)); }); });
  });
  return K.map(k => ({ id: k.id, ok: !hata.has(k.id) }));
}

/* ===== hızlı oyunların ortak soru biçimi: {id, ust (html), ses, d, y:[…], son} ===== */
const hKelime = (k, h, tur) => { const t = !S.ses && !BOT ? 'tr' : tur || sec1(['tr', 'ses', 'tr']); return t === 'ses' ? { id: k.id, ust: `<button class="yine" data-ses="${wS(k)}">${IK.ses} Yeniden dinle</button>`, ses: wS(k), d: k.tr, y: celdir(k, h, 3, x => x.tr), son: `${k.en}: ${k.tr}` } : { id: k.id, ust: `<div class="bs or">${k.em ? k.em + ' ' : ''}${kac(k.tr)}</div>`, sonses: wS(k), d: k.en, y: celdir(k, h, 3, x => x.en), son: `${k.en}: ${k.tr}` }; };
const hMadde = m => { const L = mSecenek(m); return { id: m.id + '.' + m.j, ust: `<p class="cm en" style="font-size:19px">${bosl(m.s)}</p><p class="kt" style="font-size:15.5px;margin-top:3px">${kac(m.tr)}</p>`, sonses: mSes(m), d: L[0], y: kar(L.slice(1)), son: cipla(m.s), uzun: 1 }; };
const hizliBant = async (ok, x) => { if (ok) return; tost(x.son); await dur(1500); };

/* ===== kapı koşusu: üç şeritli kumaş yolda doğru kapıdan geç ===== */
async function kosu(L, o = {}) {
  await nasil('kosu');
  alan.classList.add('tam'); alan.innerHTML = `<div class="kosu"><canvas></canvas><div class="bavk">${bavi('uz', takim())}</div><div class="seritler"><button aria-label="Sol"></button><button aria-label="Orta"></button><button aria-label="Sağ"></button></div><div class="hedef"><div class="pano"></div></div>${o.skor ? `<div class="skor">0 ${'♥'.repeat(o.can || 3)}</div>` : ''}</div>`;
  const kt = $('.kosu'), cv = $('canvas', kt), c = cv.getContext('2d'), bv = $('.bavk', kt), pn = $('.pano', kt); let G, Y; const bo = () => { const d = Math.min(2, devicePixelRatio || 1); G = kt.clientWidth; Y = kt.clientHeight; cv.width = G * d; cv.height = Y * d; c.setTransform(d, 0, 0, d, 0, 0); }; bo();
  const st = getComputedStyle(document.body), R = { k: st.getPropertyValue('--kumas'), k2: st.getPropertyValue('--kumas2'), ip: st.getPropertyValue('--ip'), v: st.getPropertyValue('--vurgu') }, KR = ['#0b7d70', '#b05f00', '#8a3fa0'];
  let serit = 1, bx = 1, t = 0, z = -1, kapi = null, hiz = 1, sars = 0, acik2 = 0; const HY = () => Math.max(150, Y * .33), YG = () => Math.min(G * .94, 520), yy = z => HY() + (Y * 1.02 - HY()) * Math.pow(z, 2.1), ol = z => .1 + .9 * Math.pow(z, 2.1);
  const git = i => { if (i < 0 || i > 2 || i === serit) return; serit = i; fxs.gec(); }; $$('.seritler button', kt).forEach((b, i) => b.onclick = () => git(i));
  let dx = null; kt.addEventListener('touchstart', e => dx = e.touches[0].clientX, { passive: true }); kt.addEventListener('touchend', e => { if (dx === null) return; const f = e.changedTouches[0].clientX - dx; if (Math.abs(f) > 46) { git(serit + (f > 0 ? 1 : -1)); e.preventDefault(); } dx = null; });
  const tus = e => { if (!kt.isConnected) return removeEventListener('keydown', tus); if (e.key === 'ArrowLeft') git(serit - 1); if (e.key === 'ArrowRight') git(serit + 1); if ('123'.includes(e.key)) git(+e.key - 1); }; addEventListener('keydown', tus);
  const sar = (s, g, f) => { c.font = `700 ${f}px Andika,sans-serif`; const r = []; let l = ''; for (const w of s.split(' ')) { if (l && c.measureText(l + ' ' + w).width > g) { r.push(l); l = w; } else l = l ? l + ' ' + w : w; } r.push(l); return r; };
  const kutu = (x, y, g, h, r) => { c.beginPath(); c.roundRect ? c.roundRect(x, y, g, h, r) : c.rect(x, y, g, h); };
  const ciz = dt => {
    t += dt * hiz; bx += (serit - bx) * Math.min(1, dt * 11); if (kapi) z += dt / kapi.T * (z > .82 ? 1.6 : 1); const hy = HY(), mx = G / 2 + (sars > 0 ? Math.sin(t * 60) * 5 * sars : 0); sars = Math.max(0, sars - dt * 3);
    const gk = c.createLinearGradient(0, 0, 0, hy); gk.addColorStop(0, R.k2); gk.addColorStop(1, R.k); c.fillStyle = gk; c.fillRect(0, 0, G, hy + 2);
    c.fillStyle = '#ffffff55'; for (let i = 0; i < 3; i++) { const x = ((i * 190 + 40 - t * 7) % (G + 160) + G + 160) % (G + 160) - 80; c.beginPath(); c.ellipse(x, hy - 60 - i * 26, 54, 17, 0, 0, 7); c.ellipse(x + 26, hy - 70 - i * 26, 30, 17, 0, 0, 7); c.fill(); }
    c.fillStyle = R.k2; c.beginPath(); c.moveTo(0, hy); for (let x = 0; x <= G; x += 16) c.lineTo(x, hy - 18 - 16 * Math.sin(x / 74 + 1) - 7 * Math.sin(x / 31)); c.lineTo(G, hy); c.fill(); c.fillStyle = R.k; c.fillRect(0, hy, G, Y - hy);
    for (let i = 0; i < 12; i++) { const q = ((i / 12 + t * .16) % 1), y = yy(q), s = ol(q); c.globalAlpha = .5; c.fillStyle = i % 2 ? R.k2 : '#fff'; c.fillRect(0, y, G, 5 * s + 1); c.globalAlpha = 1; }
    const w0 = YG() * ol(0) / 2, w1 = YG() * ol(1) / 2; c.fillStyle = '#fff'; c.beginPath(); c.moveTo(mx - w0, hy); c.lineTo(mx + w0, hy); c.lineTo(mx + w1, Y * 1.02); c.lineTo(mx - w1, Y * 1.02); c.fill();
    [-1, 1].forEach(k => { c.strokeStyle = R.ip; c.lineWidth = 5; c.beginPath(); c.moveTo(mx + k * w0 * .96, hy); c.lineTo(mx + k * w1 * .96, Y * 1.02); c.stroke(); });
    for (let i = 0; i < 14; i++) { const q = ((i / 14 + t * .22) % 1), y = yy(q), s = ol(q), y2 = yy(Math.min(1, q + .03)); c.strokeStyle = R.k2; c.lineWidth = 6 * s; [-1, 1].forEach(k => { c.beginPath(); c.moveTo(mx + k * YG() * s / 6, y); c.lineTo(mx + k * YG() * ol(Math.min(1, q + .03)) / 6, y2); c.stroke(); }); }
    for (let i = 0; i < 5; i++) { const q = ((i / 5 + t * .19) % 1), y = yy(q), s = ol(q);[-1, 1].forEach(k => { const x = mx + k * (YG() * s / 2 + 46 * s); c.fillStyle = YUN[(i * 2 + (k > 0 ? 1 : 0)) % 5]; c.beginPath(); c.arc(x, y - 17 * s, 20 * s, 0, 7); c.fill(); c.strokeStyle = '#22243d44'; c.lineWidth = 2 * s; for (let j = -1; j < 2; j++) { c.beginPath(); c.arc(x + j * 7 * s, y - 17 * s, 19 * s, -.9, .9); c.stroke(); } }); }
    if (kapi && z > 0) { const q = Math.min(1.05, z), y = yy(q), s = ol(q), lw = YG() * s / 3; kapi.L.forEach((m, i) => { const x = mx + (i - 1) * lw, g = lw * .93, h = 116 * s, ac = kapi.sonuc !== undefined && m === kapi.x.d, yn = kapi.sonuc === false && i === kapi.sec; c.globalAlpha = kapi.sonuc !== undefined && !ac && !yn ? .35 : 1; c.fillStyle = '#22243d33'; c.fillRect(x - g / 2, y, g, 5 * s); c.fillStyle = KR[i]; c.fillRect(x - g / 2, y - h * 1.35, 9 * s, h * 1.35); c.fillRect(x + g / 2 - 9 * s, y - h * 1.35, 9 * s, h * 1.35); c.fillStyle = ac ? '#17935a' : yn ? '#d0342f' : KR[i]; kutu(x - g / 2, y - h * 1.45, g, h, 14 * s); c.fill(); let f = 21 * s, r = sar(m, g - 14 * s, f); while ((r.length * f * 1.15 > h - 12 * s || r.some(u => c.measureText(u).width > g - 10 * s)) && f > 8 * s) { f *= .92; r = sar(m, g - 14 * s, f); } c.fillStyle = '#fff'; c.textAlign = 'center'; c.textBaseline = 'middle'; r.forEach((u, j) => c.fillText(u, x, y - h * .95 + (j - (r.length - 1) / 2) * f * 1.15)); c.globalAlpha = 1; }); }
    const by = Y - (Y < 560 ? 96 : 150), s2 = ol(.8); bv.style.transform = `translate(${mx + (bx - 1) * YG() * .27}px,${by - 80 + Math.abs(Math.sin(t * 11)) * -9}px) rotate(${(serit - bx) * 9}deg)`;
  };
  const biter = dongu(ciz), q = [...L], S1 = []; let can = o.can || 99, sk = 0; if (!o.skor) ilmek(o.bas || 0); const n = L.length; let bt = 0; addEventListener('resize', bo);
  try {
    while (q.length && can > 0) { $('#tost').hidden = true; const x = q.shift(), y3 = kar([x.d, ...x.y.slice(0, 2)]); kapi = { x, L: y3, T: Math.max(x.uzun ? 4.2 : 2.7, (x.uzun ? 7 : 4.6) / hiz) * (S.sure ? 1 : 1.7) * (BOT ? .05 : 1) }; z = 0; pn.innerHTML = x.ust + `<div class="kapilar">${y3.map((m, i) => `<span class="${x.ses ? '' : 'en'}" style="background:${KR[i]}">${kac(m)}</span>`).join('')}</div>`; oyna(pn, [{ transform: 'translateY(-16px)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 180 }); if (x.ses) soyle(x.ses);
      if (BOT) serit = botY() ? (y3.indexOf(x.d) + 1) % 3 : y3.indexOf(x.d);
      await bekle(t => { const g = setInterval(() => { if (z >= .84 || !kt.isConnected) { clearInterval(g); t(); } }, 12); });
      const ok = y3[serit] === x.d; kapi.sonuc = ok; kapi.sec = serit; kombo(ok); if (x.i2 === undefined) { x.i2 = 1; S1.push({ id: x.id, ok }); }
      if (ok) { fxs.dogru(KOMBO); sac(G / 2 + (serit - 1) * YG() * .27, Y - 170, 16); hiz = Math.min(o.skor ? 2.3 : 1.7, hiz + (o.skor ? .055 : .045)); bt++; sk += 10 + Math.min(KOMBO, 10) * 2; if (o.skor) $('.skor', kt).textContent = `${sk} ${'♥'.repeat(can)}`; else ilmek((o.bas || 0) + (o.pay || 1) * bt / n); if (x.sonses) soyle(x.sonses); await dur(420); }
      else { fxs.yanlis(); sars = 1; hiz = Math.max(1, hiz - .25); can--; if (!o.skor) q.splice(Math.min(2, q.length), 0, x); if (x.sonses) soyle(x.sonses); await hizliBant(false, x); if (o.skor) $('.skor', kt).textContent = `${sk} ${'♥'.repeat(can)}${'♡'.repeat(Math.max(0, (o.can || 3) - can))}`; }
      kapi = null; if (o.devam && q.length < 3) q.push(...o.devam()); await dur(120); }
  } finally { biter(); removeEventListener('resize', bo); alan.classList.remove('tam'); }
  return o.skor ? { S: S1, skor: sk } : S1;
}

/* ===== uçan yumaklar: doğru yumağı havadayken yakala ===== */
async function ucan(L, o = {}) {
  await nasil('ucan');
  alan.classList.add('tam'); alan.innerHTML = `<div class="hava"><div class="hedef"><div class="pano"></div></div>${o.sure ? '<div class="hedef" style="top:auto;bottom:16px"><div class="sure"><i></i></div></div><div class="skor">0</div>' : ''}</div>`;
  const kt = $('.hava'), pn = $('.pano', kt), S1 = [], q = [...L], n = L.length; let U = [], bt = 0, sk = 0, bitti3 = false; const G = () => kt.clientWidth, Y = () => kt.clientHeight, YG = 900;
  const firlat = u => { const g = G(), y = Y(), ust = Math.max(200, y * .3) + Math.random() * y * .12; u.y = y + 70; u.vy = -Math.sqrt(2 * YG * .62 * (u.y - ust)); const s = 2 * -u.vy / (YG * .62), x0 = g * (.16 + .68 * (u.no + .5) / u.kac), x1 = Math.max(66, Math.min(g - 66, x0 + (Math.random() - .5) * g * .22)); u.x = x0; u.vx = (x1 - x0) / s; u.a = 0; u.va = (Math.random() - .5) * 60; u.bek = u.no * .42 + Math.random() * .12; u.on = true; };
  const biter = dongu(dt => { for (const u of U) { if (u.dur) continue; if (u.bek > 0) { u.bek -= dt; continue; } const h = S.sure ? 1 : .72; u.vy += YG * .62 * dt * h; u.x += u.vx * dt * h; u.y += u.vy * dt * h; u.a += u.va * dt; if (u.y > Y() + 74 && u.vy > 0) firlat(u); u.e.style.transform = `translate(${u.x}px,${u.y}px)`; u.e.firstElementChild.style.transform = `rotate(${u.a}deg)`; } });
  let bas0 = performance.now(); const sureZ = o.sure ? setInterval(() => { const k = 1 - (performance.now() - bas0) / (o.sure * 1000); const i = $('.sure i', kt); if (i) i.style.transform = `scaleX(${Math.max(0, k)})`; if (k <= 0) bitti3 = true; }, 100) : 0; if (!o.sure) ilmek(o.bas || 0);
  try {
    while (q.length && !bitti3) { $('#tost').hidden = true; const x = q.shift(), M = kar([x.d, ...x.y.slice(0, G() < 340 || Math.max(x.d.length, ...x.y.map(q => q.length)) > 9 ? 2 : 3)]); pn.innerHTML = x.ust; if (x.ses) soyle(x.ses); let yn = false;
      U.forEach(u => u.e.remove()); U = M.map((m, i) => { const e = document.createElement('button'); e.className = 'uc'; e.innerHTML = yumak(i + bt) + `<span class="${x.ses ? '' : 'en'}" ${Math.max(...m.split(/[ -]/).map(z => z.length)) > 11 ? 'style="font-size:14px"' : ''}>${kac(m)}</span>`; kt.append(e); const u = { e, m, no: i, kac: M.length }; firlat(u); return u; });
      await bekle(t => { const z = o.sure ? setInterval(() => { if (bitti3) { clearInterval(z); t(); } }, 80) : 0; U.forEach(u => u.e.onpointerdown = ev2 => { ev2.preventDefault(); if (u.dur) return; if (u.m === x.d) { if (z) clearInterval(z); U.forEach(v => v.dur = true); fxs.kes(); kombo(true); fxs.dogru(KOMBO); const r = kt.getBoundingClientRect(); sac(r.left + u.x, r.top + u.y, 22, 320); oyna(u.e, [{ opacity: 1 }, { opacity: 0, scale: 1.7 }], { duration: 220 }).onfinish = () => u.e.remove(); t(); } else { yn = true; kombo(false); fxs.yanlis(); u.dur = true; u.e.style.opacity = .35; u.e.firstElementChild.classList.add('titre'); } });
        U.forEach(u => u.e.onclick = () => u.e.onpointerdown({ preventDefault() {} })); botla(() => { if (botY()) U.find(u => u.m !== x.d).e.onclick(); U.find(u => u.m === x.d).e.onclick(); }); });
      if (x.i2 === undefined) { x.i2 = 1; S1.push({ id: x.id, ok: !yn }); } if (yn) { tost(x.son); if (!o.sure) q.splice(Math.min(2, q.length), 0, x); } else { bt++; sk += 10 + Math.min(KOMBO, 10) * 2; if (o.sure) $('.skor', kt).textContent = sk; if (!o.sure) ilmek((o.bas || 0) + (o.pay || 1) * bt / n); } if (x.sonses) soyle(x.sonses); await dur(yn ? 1100 : 380); if (o.devam && q.length < 3) q.push(...o.devam()); }
    if (!o.sure) await oyunSonu('Bütün yumaklar toplandı!');
  } finally { biter(); clearInterval(sureZ); alan.classList.remove('tam'); }
  return o.sure ? { S: S1, skor: sk, n: bt } : S1;
}

/* ===== halat tırmanışı: cümle doğru mu, dolaşık mı? ===== */
async function tirman(M, bas = 0, pay = 1) {
  await nasil('tirman');
  const L = kar(M).map((m, i) => { const D = mSecenek(m), dg = i % 2 === 0; return { m, dg, s: dg ? cipla(m.s) : m.s.replace(/\[[^\]]+\]/, sec1(D.slice(1))) }; }), S1 = []; let yuk = 0; const n = L.length, q = kar(L);
  const E = kap(`<div class="pano" style="padding:15px 16px"><p class="cm en" style="font-size:20px"></p><p class="kt"></p></div><div class="sure"><i></i></div><div class="tirman"><div class="halat"></div><div class="tepe">${IK.yildiz.replace('class="yl"', 'class="yl" style="width:66px;height:66px"')}</div><div class="bavk">${bavi('uz', takim())}</div></div><div class="sec iki"><button class="s" data-c="1">Cümle doğru</button><button class="s" data-c="0">Dolaşık, yanlış</button></div>`), bv = $('.bavk', E), sc = $('.tirman', E); let bt = 0; ilmek(bas);
  while (q.length) { const x = q.shift(); $('.cm', E).textContent = x.s; $('.kt', E).textContent = x.m.tr; $$('.sec .s', E).forEach(b => { b.className = 's'; b.disabled = false; }); const T = 7000 + x.s.length * 75, i = $('.sure i', E); $('.sure', E).style.visibility = S.sure ? '' : 'hidden'; const an = S.sure && !BOT ? i.animate([{ transform: 'scaleX(1)' }, { transform: 'scaleX(0)' }], { duration: T }) : null;
    const c = await bekle(t => { const z = an ? setTimeout(() => t(null), T) : 0; $$('.sec .s', E).forEach(b => b.onclick = () => { clearTimeout(z); t(b); }); botla(() => t($(`[data-c="${+(x.dg !== botY())}"]`, E))); }); if (an) an.pause(); const ok = !!c && (c.dataset.c === '1') === x.dg; $$('.sec .s', E).forEach(b => { b.disabled = true; b.classList.add((b.dataset.c === '1') === x.dg ? 'd' : b === c ? 'y' : 'sol'); });
    sonra(ok, c); if (x.i2 === undefined) { x.i2 = 1; S1.push({ id: x.m.id, ok }); } if (ok) { yuk = Math.min(1, yuk + 1 / n); bt++; } else { yuk = Math.max(0, yuk - .5 / n); q.splice(Math.min(2, q.length), 0, x); } bv.style.transform = `translateY(${-yuk * Math.max(60, sc.clientHeight - 168)}px)`; ilmek(bas + pay * bt / n); soyle(mSes(x.m)); if (ok) await dur(750); else await bant(false, { cevap: boya(x.m.s), tr: x.m.tr, neden: c ? x.m.n : 'Süre bitti. ' + x.m.n, ses: mSes(x.m) }); }
  await oyunSonu('Bavi tepeye ulaştı!'); return S1;
}
const takim = () => ({ sapka: S.sapka, gozluk: S.gozluk, renk: S.renk });
