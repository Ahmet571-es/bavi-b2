/* Yazı doktorunu oyunun kendi doğru metinlerinde (0 uyarı beklenir) ve bilerek yanlış seçeneklerde dener */
const fs = require('fs'), { doktor, yukle } = require('/home/claude/b2/oyun/doktor.js'), B = '/home/claude/b2/icerik/', T = [];
yukle(JSON.parse(fs.readFileSync('/home/claude/b2/veri_dil.json', 'utf8')));
const J = f => JSON.parse(fs.readFileSync(B + f, 'utf8')), iki = n => String(n).padStart(2, '0');
for (let n = 1; n <= 84; n++) { const c = J(`c${iki(n)}.json`), b = J(`b${iki(n)}.json`), g = J(`g${iki(n)}.json`), m = J(`m${iki(n)}.json`), e = (k, x) => x && T.push([`${n}.${k}`, x]);
  e('yazma', c.yazma.ornek); c.okuma.p.forEach(p => e('okuma', p[0])); c.konusma.s.forEach(s => e('konusma', s[1])); b.dinleme.s.forEach(s => e('dinleme', s[1])); b.rol.s.forEach(s => { e('rol', s[0]); e('rol', s[3]); }); if (b.rol.uzun) e('dakika', b.rol.uzun.ornek); if (b.uzunyazi) e('uzunyazi', b.uzunyazi.ornek); if (b.uzun) b.uzun.p.forEach(p => e('uzun', p[0]));
  [...c.dugum.flatMap(d => d.madde), ...g.madde.flat()].forEach(x => e('madde', x[0].replace(/[\[\]]/g, ''))); c.kelime.forEach(k => e('kelime', k[4].replace(/[\[\]]/g, ''))); m.s.forEach(s => s[1] && s[0] !== 'fon' && s[0] !== 'ses' && s[0] !== '?' && e('macera', s[1])); }
let y = 0; const S = {}; for (const [k, t] of T) for (const u of doktor(t)) { y++; const m = u.split('”: ').pop(); (S[m] = S[m] || []).push(k + ' ' + u.split('”: ')[0] + '” ← ' + t.slice(Math.max(0, t.indexOf(u.slice(1, 6)) - 35), t.indexOf(u.slice(1, 6)) + 45)); }
console.log('doğru metin', T.length, 'yanlış alarm', y); for (const m in S) console.log(S[m].length, m, '\n    ', S[m].slice(0, 9).join(' | '));
let bul = 0, top = 0; const kac = []; for (let n = 1; n <= 84; n++) { const c = J(`c${iki(n)}.json`), g = J(`g${iki(n)}.json`); for (const x of [...c.dugum.flatMap(d => d.madde), ...g.madde.flat()]) for (const w of x[2]) { const s = x[0].replace(/\[[^\]]+\]/, w); top++; if (doktor(s).length) bul++; else if (n < 40) kac.push(s); } }
console.log('yanlış seçenek', top, 'yakalanan', bul, Math.round(bul / top * 100) + '%'); if (process.argv[2]) console.log(kac.sort(() => Math.random() - .5).slice(0, 60).join('\n'));

const sat = f => fs.readFileSync('/home/claude/b2/arac/' + f, 'utf8').split('\n').filter(Boolean), YN = sat('doktor_yanlis.txt'), DG = sat('doktor_dogru.txt'), kc = YN.filter(x => !doktor(x).length), ya = DG.filter(x => doktor(x).length);
console.log(`\nöğrenci yanlışları ${YN.length}, yakalanan ${YN.length - kc.length}; kaçanlar:\n  ${kc.join('\n  ')}\nöğrenci doğruları ${DG.length}, yanlış alarm ${ya.length}:`); ya.forEach(x => console.log('  ', x, '→', doktor(x).join(' | ')));
