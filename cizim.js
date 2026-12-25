'use strict';
/* Elle çizilen karakterler, kumaşlar ve simgeler. Hepsi SVG metni döndürür. */
let SNO = 0;

/* ===== Bavi: canlı bavul (ilk oyundaki karakterin aynısı) ===== */
function bavi(sinif = '', takim = {}) {
  const n = ++SNO, r = { mavi: ['#7cc0ff', '#2f86e6', '#1b5bb0'], nane: ['#8fe8bd', '#2fb57f', '#1a8059'], mor: ['#c7a4ff', '#8c5be0', '#5f37a8'], altin: ['#ffe889', '#f7bd25', '#c08506'], pembe: ['#ffb3d1', '#ef5d97', '#b8336b'] }[takim.renk] || ['#ff8f70', '#f8583c', '#cf3a26'];
  const [a, b, c] = r;
  return `<svg class="bavi ${sinif}" viewBox="0 -46 220 286" aria-hidden="true">
  <defs><linearGradient id="bv${n}" x1="0" y1="0" x2=".5" y2="1"><stop stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient>
  <clipPath id="bg${n}"><rect x="24" y="112" width="172" height="98" rx="26"/></clipPath><clipPath id="bk${n}"><rect x="24" y="42" width="172" height="80" rx="28"/></clipPath></defs>
  <ellipse cx="110" cy="230" rx="82" ry="9" fill="#22243d" opacity=".2"/>
  <g class="bacak"><path d="M76 200v22M144 200v22" stroke="#7a3b22" stroke-width="15" stroke-linecap="round"/><path d="M60 228c0-9 8-13 18-13s14 6 14 13zM128 228c0-9 5-13 15-13s18 6 18 13z" fill="#22243d"/></g>
  <path class="kol" d="M30 150c-18 2-26 14-22 30M190 150c18 2 26 14 22 30" stroke="${c}" stroke-width="13" stroke-linecap="round" fill="none"/><circle cx="8" cy="182" r="10" fill="#ffe1c4"/><circle cx="212" cy="182" r="10" fill="#ffe1c4"/>
  <rect x="34" y="66" width="152" height="80" rx="20" fill="#5a1026"/><path d="M62 146c6-26 90-26 96 0z" fill="#ff7f96"/>
  <rect x="24" y="112" width="172" height="98" rx="26" fill="url(#bv${n})"/>
  <g clip-path="url(#bg${n})"><path d="M160 100h50v120H40c70 0 120-40 120-120z" fill="${c}" opacity=".5"/><rect x="24" y="112" width="172" height="8" fill="#fff" opacity=".28"/>
   <rect x="50" y="108" width="17" height="110" fill="#ffd043"/><rect x="153" y="108" width="17" height="110" fill="#e6ae22"/><path d="M20 178l34 36H20zM200 178l-34 36h34z" fill="#8a4a2b"/></g>
  <rect x="96" y="112" width="28" height="24" rx="6" fill="#ffd043"/><rect x="96" y="128" width="28" height="8" rx="4" fill="#d99a12"/><circle cx="110" cy="122" r="4" fill="#7a3b22"/>
  <g class="kapak" style="transform-origin:110px 118px"><path d="M82 46c0-26 8-34 28-34s28 8 28 34" fill="none" stroke="#7a3b22" stroke-width="12" stroke-linecap="round"/>
   <rect x="24" y="42" width="172" height="80" rx="28" fill="url(#bv${n})"/>
   <g clip-path="url(#bk${n})"><path d="M172 30h40v100h-70c22-20 34-60 30-100z" fill="${c}" opacity=".45"/><rect x="50" y="36" width="17" height="90" fill="#ffd043"/><rect x="153" y="36" width="17" height="90" fill="#e6ae22"/><path d="M34 60c6-9 16-11 34-11h50" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".45" fill="none"/></g>
   <path d="M78 121h16v7c0 5-3 8-8 8s-8-3-8-8zM126 121h16v7c0 5-3 8-8 8s-8-3-8-8z" fill="#fff"/>
   <g class="goz"><circle cx="82" cy="84" r="21" fill="#fff"/><circle cx="138" cy="84" r="21" fill="#fff"/><circle cx="86" cy="87" r="12" fill="#22243d"/><circle cx="134" cy="87" r="12" fill="#22243d"/><circle cx="90" cy="82" r="4.500" fill="#fff"/><circle cx="138" cy="82" r="4.500" fill="#fff"/></g>
   <ellipse cx="54" cy="106" rx="10" ry="6" fill="#ff9fb0" opacity=".9"/><ellipse cx="166" cy="106" rx="10" ry="6" fill="#ff9fb0" opacity=".9"/>
   ${takim.gozluk ? `<image href="i/${takim.gozluk}.webp" x="50" y="${takim.gozluk === 'g1' ? 26 : 24}" width="120" height="120"/>` : ''}${takim.sapka ? `<image href="i/${takim.sapka}.webp" x="58" y="${takim.sapka === 'h6' ? -34 : -44}" width="104" height="104"/>` : ''}
  </g></svg>`;
}

/* ===== Dolaşık: dünyanın bütün cümlelerinden sarılmış huysuz yumak ===== */
const YUN = ['#ff4f8b', '#19b8a6', '#ffbf2e', '#ff7a3d', '#5b8cff'];
function sarim(r, renkler, n) {
  const ac = [0, 62, 118, 33, 150, 90]; let s = '';
  ac.forEach((a, i) => {
    const c = renkler[i % renkler.length]; s += `<g transform="rotate(${a})" stroke="${c}" fill="none" stroke-width="${r * .085}" stroke-linecap="round">`;
    const k = i < 2 ? 9 : 5, ort = (i * 37 % 60 - 30) / 100 * r;
    for (let j = 0; j < k; j++) { const y = ort + (j - (k - 1) / 2) * r * .118; s += `<path d="M${-r * 1.05} ${y}Q0 ${y + r * .34} ${r * 1.05} ${y}"/>`; }
    s += '</g>';
  });
  return `<clipPath id="ym${n}"><circle r="${r}"/></clipPath><circle r="${r}" fill="#3d1a4d"/><g clip-path="url(#ym${n})">${s}<circle cx="${r * .3}" cy="${r * .35}" r="${r * 1.12}" fill="none" stroke="#2a0f38" stroke-width="${r * .5}" opacity=".32"/><ellipse cx="${-r * .38}" cy="${-r * .5}" rx="${r * .36}" ry="${r * .2}" transform="rotate(-32 ${-r * .38} ${-r * .5})" fill="#fff" opacity=".28"/></g>`;
}
function dolasik(sinif = '') {
  const n = ++SNO;
  return `<svg class="dol ${sinif}" viewBox="-130 -112 260 230" aria-hidden="true"><ellipse cx="0" cy="106" rx="78" ry="8" fill="#22243d" opacity=".2"/>
  <path class="kuyruk" d="M58 74c30 26 58 14 52-6s-34-10-24 10 40 22 44 6" fill="none" stroke="#ff4f8b" stroke-width="7" stroke-linecap="round"/>
  <g class="kolu"><path d="M-82 14c-22 4-14 26-30 24s-12-22 2-20" fill="none" stroke="#19b8a6" stroke-width="8" stroke-linecap="round"/><path d="M82 8c22-2 16-26 32-22s8 24-6 20" fill="none" stroke="#ffbf2e" stroke-width="8" stroke-linecap="round"/></g>
  <path d="M-34 92v12M34 92v12" stroke="#ff7a3d" stroke-width="9" stroke-linecap="round"/><path d="M-50 108c0-8 8-11 17-11s14 5 14 11zM19 108c0-6 5-11 14-11s17 3 17 11z" fill="#22243d"/>
  <g class="govde">${sarim(92, YUN, n)}
  <g class="yuz"><circle cx="-31" cy="-12" r="24" fill="#fff"/><circle cx="31" cy="-12" r="24" fill="#fff"/><circle class="gbb" cx="-26" cy="-7" r="11" fill="#22243d"/><circle class="gbb" cx="26" cy="-7" r="11" fill="#22243d"/><circle cx="-22" cy="-11" r="4" fill="#fff"/><circle cx="30" cy="-11" r="4" fill="#fff"/>
  <path class="kas" d="M-60 -44L-12 -26M60 -44L12 -26" stroke="#22243d" stroke-width="11" stroke-linecap="round"/>
  <path class="agiz1" d="M-24 40c12-15 36-15 48 0" fill="none" stroke="#22243d" stroke-width="8" stroke-linecap="round"/>
  <path class="agiz2" d="M-26 26h52c0 22-11 32-26 32S-26 48-26 26z" fill="#22243d"/><path class="agiz2" d="M-13 50c4-8 22-8 26 0-3 5-8 8-13 8s-10-3-13-8z" fill="#ff7f96"/></g></g></svg>`;
}
/* küçük yün yumağı: renk sırası i */
function yumak(i, sinif = '') { const n = ++SNO, a = YUN[i % 5], k = { '#ff4f8b': '#d42a68', '#19b8a6': '#0d8b7d', '#ffbf2e': '#dd9707', '#ff7a3d': '#dd5716', '#5b8cff': '#345fd0' }[a]; let s = ''; [18, 78, 140].forEach((r, q) => { s += `<g transform="rotate(${r + i * 31})">`; for (let j = -4; j < 5; j++) s += `<path d="M-52 ${j * 11}Q0 ${j * 11 + 17} 52 ${j * 11}"/>`; s += '</g>'; }); return `<svg class="yumak ${sinif}" viewBox="-52 -52 104 104" aria-hidden="true"><clipPath id="yk${n}"><circle r="49"/></clipPath><circle r="49" fill="${a}"/><g clip-path="url(#yk${n})" fill="none" stroke="${k}" stroke-width="2.200" opacity=".75">${s}</g><ellipse cx="-18" cy="-25" rx="17" ry="9" transform="rotate(-32 -18 -25)" fill="#fff" opacity=".35"/></svg>`; }

/* ===== konuşan insanlar ===== */
/* oz: "yasli cocuk gozluk polis asci kaptan baret hasir kasket" gibi işaretler; duygu: gul uz kiz kork sas */
const SAPKA = { polis: '<path d="M26 34c0-18 14-28 34-28s34 10 34 28c-20-7-48-7-68 0z" fill="#23376e"/><path d="M28 33c18-7 46-7 64 0l4 7c-22-8-50-8-72 0z" fill="#141f42"/><path d="M60 12l3 6 6 1-4 5 1 6-6-3-6 3 1-6-4-5 6-1z" fill="#ffc531"/>', asci: '<path d="M36 34V20C22 20 22 2 38 4c4-10 40-10 44 0 16-2 16 16 2 16v14c-14-5-34-5-48 0z" fill="#fff" stroke="#d5d8e6" stroke-width="2"/>', kaptan: '<path d="M28 26c4-14 16-20 32-20s28 6 32 20l-4 10c-18-6-38-6-56 0z" fill="#fff" stroke="#d5d8e6" stroke-width="2"/><path d="M31 30c18-7 40-7 58 0l3 8c-20-8-44-8-64 0z" fill="#1d2b57"/><circle cx="60" cy="21" r="5" fill="#ffc531"/>', baret: '<path d="M28 36c0-20 14-30 32-30s32 10 32 30z" fill="#ffbf2e"/><path d="M54 7h12v29H54z" fill="#e09a00"/><path d="M22 34h76v6H22z" fill="#e09a00"/>', hasir: '<ellipse cx="60" cy="33" rx="52" ry="9" fill="#e3b96a"/><path d="M34 32c0-18 10-27 26-27s26 9 26 27z" fill="#f1cf8a"/><path d="M34 26h52v7H34z" fill="#c4452f"/>', kasket: '<path d="M30 36c0-19 13-28 30-28s30 9 30 28z" fill="#c4452f"/><path d="M58 30h46c2 5-1 8-6 8H58z" fill="#9a2f1f"/>' };
const AGIZ = { gul: '<path class="agz" d="M47 71c3 16 23 16 26 0z" fill="#7a2e2e"/>', uz: '<path class="agz" d="M50 80c5-7 15-7 20 0" fill="none" stroke="#7a2e2e" stroke-width="3.400" stroke-linecap="round"/>', kiz: '<path class="agz" d="M50 78c5-4 15-4 20 0" fill="none" stroke="#7a2e2e" stroke-width="3.600" stroke-linecap="round"/><path d="M41 47l14 5M79 47l-14 5" stroke="#22243d" stroke-width="3.600" stroke-linecap="round"/>', kork: '<ellipse class="agz" cx="60" cy="78" rx="7" ry="5" fill="#7a2e2e"/><path d="M42 49l12-4M78 49l-12-4" stroke="#22243d" stroke-width="3" stroke-linecap="round"/>', sas: '<ellipse class="agz" cx="60" cy="78" rx="6" ry="7.500" fill="#7a2e2e"/><path d="M42 47c4-4 9-4 12-2M78 47c-4-4-9-4-12-2" fill="none" stroke="#22243d" stroke-width="3" stroke-linecap="round"/>' };
/* ada yakışan yüz: ten, saç ve örtü ada göre seçilir; aynı sahnede iki kişi birbirine benzemesin diye kıyafet renkleri ayrılır */
const YZ_K = new Set('Ama Juma Ousmane Abena Adeyemi Amadou Amaka Awa Abara Abebe Bereket Blessing Boateng Chidi Chinwe Curtis Dapo Dayo Dele Delroy Desmond Esther Femi Folake Grace Halima Hirut Idris Imani Kamau Kemi Kofi Kojo Kombo Kwame Lucille Malik Marcus Marlon Naledi Naomi Ngozi Nneka Obi Okafor Okello Okoro Oluchi Omari Oyelaran Selam Thandi Themba Tunde Yonas'.split(' '));
const YZ_E = new Set('Lalao Pema Tenzin Ayu Rania Somchai Dara Inti Leilani Said Aisha Amina Anan Anjali Banerjee Candela Dao Dev Devika Dewi Dorji Farida Hafiz Hamid Hina Huda Ignacio Itzel Karim Karima Kiri Lin Linh Lourdes Lusi Malia Marisol Meera Mei Naledi Nayra Nimal Noro Omar Pilar Priya Putri Quiroga Rafi Rashid Rini Rohan Rosaura Rustam Ruwan Salim Salma Samir Samira Sunita Tariq Yolanda Zineb Zuhra'.split(' '));
const YZ_O = new Set('Hania Rania Ayu Aisha Amina Amra Ayla Dewi Farah Farida Halima Hatice Huda Karima Leyla Mariam Nadia Nermin Nilufar Nodira Noor Perihan Putri Rini Salma Samira Selma Yasmin Yusra Zeynep Zineb Zuhra'.split(' '));
const yuzOz = (g, n) => [n % 4, n * 7 % 5, n * 5 % 6, g === 'k' ? n % 3 : n % 2];
/* dolu: aynı sahnedeki öbür yüzler [no, cins] */
function yuzNo(ad, g, no, dolu = []) {
  const a = String(ad || '').trim().split(' ').pop(), Z = YZ_K.has(a) ? [3, 2] : YZ_E.has(a) ? [2, 1] : [0, 1]; let en = null, ep = 1e9;
  for (let k = 0; k < 120; k++) { const n = no + k; if (!Z.includes(n % 4) || (g === 'k' && n % 3 === 1 && !YZ_O.has(a))) continue; const y = yuzOz(g, n); let p = k * .001; for (const [d, dg] of dolu) { const z = yuzOz(dg, d); if (z[2] === y[2]) p += 2; if (dg === g) p += (z[1] === y[1] ? 3 : 0) + (z[3] === y[3] ? 2 : 0) + (z[0] === y[0] ? 1 : 0); } if (p < ep) { ep = p; en = n; } if (!dolu.length) break; }
  return en === null ? no : en;
}
const yuzler = (kim, t, a) => { const D = []; for (const [ad, g] of kim) D.push([yuzNo(ad, g, t + D.length * a, D), g]); return D.map(x => x[0]); };
function kisi(cins, no, oz = '', duygu = '') {
  const n = ++SNO, ten = ['#f6d0ad', '#e9b48c', '#c98d62', '#8f5d3c'][no % 4], O = oz.split(' '), sac = O.includes('yasli') ? '#dcdee9' : ['#2b1d1a', '#5a3420', '#a8642c', '#1c1c2b', '#6d4b3a'][no * 7 % 5], gi = ['#2f6fe4', '#e5483f', '#12a594', '#8a3fa0', '#f2a516', '#ef5d97'][no * 5 % 6], spk = O.find(x => SAPKA[x]), ort = cins === 'k' && no % 3 === 1 && !spk;
  const topuz = `<circle cx="60" cy="9" r="12" fill="${sac}"/><path d="M60 24c-19 0-27 14-27 32s11 34 27 34 27-16 27-34-8-32-27-32z" fill="${ten}"/><path d="M28 62C22 30 36 13 60 13s38 17 32 49c-3-10-7-19-14-25-12 6-28 6-38 1-6 6-10 14-12 24z" fill="${sac}"/>`;
  const kad = !ort && no % 3 === 2 ? topuz : ort ? `<path d="M22 58c0-30 14-46 38-46s38 16 38 46c0 22-4 40-10 48H32c-6-8-10-26-10-48z" fill="${gi}"/><path d="M60 20c-20 0-27 16-27 36s11 34 27 34 27-14 27-34-7-36-27-36z" fill="${ten}"/><path d="M33 50c2-20 12-30 27-30s25 10 27 30c-6-12-14-17-27-17s-21 5-27 17z" fill="${gi}" opacity=".55"/>`
    : `<path d="M20 62c-2-34 14-52 40-52s42 18 40 52c0 20-4 34-10 40H30c-6-6-10-20-10-40z" fill="${sac}"/><path d="M60 24c-19 0-27 14-27 32s11 34 27 34 27-16 27-34-8-32-27-32z" fill="${ten}"/><path d="M31 56c0-20 10-34 31-34 17 0 26 12 27 32-14-3-24-9-30-20-5 12-14 19-28 22z" fill="${sac}"/>`;
  const erk = `<path d="M60 20c-20 0-28 15-28 34s11 37 28 37 28-18 28-37-8-34-28-34z" fill="${ten}"/><path d="M29 56c-3-28 8-44 32-44 22 0 34 14 30 44-3-6-4-14-8-19-12 3-30 2-42-4-5 6-9 14-12 23z" fill="${sac}"/>${no % 2 ? `<path d="M34 66c4 20 14 28 26 28s22-8 26-28c-4 7-10 10-14 9-6-4-18-4-24 0-4 1-10-2-14-9z" fill="${sac}" opacity=".9"/>` : ''}`;
  const ek = (O.includes('yasli') ? '<path d="M36 64l5 2M36 69l5 0M84 64l-5 2M84 69l-5 0M50 40c6-2 14-2 20 0" stroke="#22243d" stroke-width="1.800" opacity=".35" fill="none" stroke-linecap="round"/>' : '') + (O.includes('gozluk') ? '<g fill="none" stroke="#3a3d5c" stroke-width="2.800"><circle cx="48" cy="58" r="10"/><circle cx="72" cy="58" r="10"/><path d="M58 57h4"/></g>' : '') + (spk ? SAPKA[spk] : '');
  const kck = O.includes('cocuk');
  return `<svg class="kisi" viewBox="0 -7 120 137" aria-hidden="true">${kck ? '<g transform="translate(13 29) scale(.78)">' : ''}<path d="M8 130c0-24 20-36 52-36s52 12 52 36z" fill="${gi}"/><path d="M50 84h20v16c0 8-20 8-20 0z" fill="${ten}"/>${cins === 'k' ? kad : erk}
  <circle cx="49" cy="58" r="4" fill="#22243d"/><circle cx="71" cy="58" r="4" fill="#22243d"/>${AGIZ[duygu] || '<path class="agz" d="M51 73c5 6 13 6 18 0" fill="none" stroke="#7a2e2e" stroke-width="3.400" stroke-linecap="round"/>'}<ellipse cx="42" cy="68" rx="5" ry="3" fill="#ff7f7f" opacity=".35"/><ellipse cx="78" cy="68" rx="5" ry="3" fill="#ff7f7f" opacity=".35"/>${ek}${kck ? '</g>' : ''}</svg>`;
}

/* ===== dolaşık ip: ilerleme çubuğu ve harita yolu (açıldıkça düzleşen ilmekler) ===== */
function ipYolu(g, y, p, r = 9, adim = 15) {
  const s = p * g; let d = `M4 ${y}H${Math.max(4, s).toFixed(1)}`; const son = g - 6, kal = son - s; if (kal < 6) return `M4 ${y}H${son}`;
  const tur = Math.max(1, Math.round(kal / adim)), T = tur * 2 * Math.PI, N = tur * 14; let q = '';
  for (let i = 1; i <= N; i++) { const t = i / N * T, a = Math.min(1, i / 20, (N - i) / 14 + .15); q += `L${(s + kal * (i / N) - r * a * Math.sin(t)).toFixed(1)} ${(y - r * a * (1 - Math.cos(t)) * .9 + r * a * .45).toFixed(1)}`; }
  return d + q;
}

/* ===== kilim bandı ===== */
const kilim = (a, b, c) => { const n = ++SNO; return `<svg class="kilim" aria-hidden="true"><defs><pattern id="kl${n}" width="56" height="44" patternUnits="userSpaceOnUse"><rect width="56" height="44" fill="${a}"/><path d="M0 0h56v5H0zM0 39h56v5H0z" fill="${c}"/><path d="M28 7l18 15-18 15L10 22z" fill="${b}"/><path d="M28 14l10 8-10 8-10-8z" fill="${c}"/><path d="M28 18l5 4-5 4-5-4z" fill="${a}"/><path d="M0 12l9 10-9 10zM56 12l-9 10 9 10z" fill="${c}"/></pattern></defs><rect width="100%" height="100%" fill="url(#kl${n})"/></svg>`; };

/* ===== düğme simgeleri (24x24, çizgi) ===== */
const ik = (d, x = '') => `<svg class="ik" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.400" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" ${x}>${d}</svg>`;
const IK = {
  ses: ik('<path d="M4 9.500v5h3.600L12 18.500v-13L7.600 9.500z" fill="currentColor"/><path d="M15.500 9c1.500 1.700 1.500 4.300 0 6M18.300 6.500c3 3.200 3 7.800 0 11"/>'),
  sessiz: ik('<path d="M4 9.500v5h3.600L12 18.500v-13L7.600 9.500z" fill="currentColor"/><path d="M16 9.500l5 5M21 9.500l-5 5"/>'),
  yavas: ik('<path d="M3 16c0-5 3.500-8.500 8-8.500S19 11 19 16z" fill="currentColor"/><path d="M19 12.500c2.500-.5 3 3 0 3.500M6 16v2.500M15.500 16v2.500"/>'),
  kapat: ik('<path d="M6 6l12 12M18 6L6 18"/>'), geri: ik('<path d="M15 5l-7 7 7 7"/>'), ileri: ik('<path d="M9 5l7 7-7 7"/>'),
  kelime: ik('<path d="M2 12h3M19 12h3"/><circle cx="8.500" cy="12" r="3.500"/><circle cx="15.500" cy="12" r="3.500"/>'),
  dugum: ik('<path d="M2 8c7 0 9 11 14 9s0-9-4-8-8 10-2 11 6-13 12-14"/>'),
  konusma: ik('<path d="M4 5h12v8H9l-4 3v-3H4z"/><path d="M19 9h1.500v7H19v3l-3.500-3H12"/>'),
  okuma: ik('<path d="M12 6c-2.500-2-5.500-2-9-1.500V18c3.500-.5 6.500-.5 9 1.500 2.500-2 5.500-2 9-1.500V4.500C17.500 4 14.500 4 12 6zM12 6v13.500"/>'),
  yazma: ik('<path d="M4 20l1-4.500L16.500 4l3.500 3.500L8.500 19z"/><path d="M14 6.500l3.500 3.500"/>'),
  duello: ik('<path d="M2 12h6M16 12h6"/><path d="M8 12c0-4 8-4 8 0s-8 4-8 0z" fill="currentColor"/><path d="M4 8v8M20 8v8"/>'),
  kilit: ik('<rect x="5" y="11" width="14" height="9" rx="2.500" fill="currentColor"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>'),
  yildiz: '<svg class="yl" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.500l2.900 6 6.600.9-4.800 4.600 1.200 6.500L12 17.300l-5.900 3.200 1.200-6.500L2.500 9.400l6.600-.9z" fill="currentColor"/></svg>',
  ayar: ik('<circle cx="12" cy="12" r="3"/><path d="M12 3v2.500M12 18.500V21M3 12h2.500M18.500 12H21M5.600 5.600l1.800 1.800M16.600 16.600l1.800 1.800M18.400 5.600l-1.800 1.800M7.400 16.600l-1.800 1.800"/>'),
  pasaport: ik('<rect x="5" y="3" width="14" height="18" rx="2"/><circle cx="12" cy="10" r="3.500"/><path d="M8.500 17h7"/>'),
  park: ik('<circle cx="12" cy="11" r="8"/><path d="M12 3v16M4 11h16M6.300 5.300l11.400 11.400M17.700 5.300L6.300 16.700M8 21l4-10 4 10"/>'),
  dolap: ik('<path d="M9 4l3 2 3-2 5 4-3 3-1-1v10H8V10l-1 1-3-3z"/>'),
  mik: ik('<rect x="9" y="3" width="6" height="11" rx="3" fill="currentColor"/><path d="M5.500 11.500a6.500 6.500 0 0 0 13 0M12 18v3"/>'),
  ders: ik('<path d="M3 5h18v11H3zM12 16v4M8 20h8"/><path d="M7 12l3-3 2.500 2L17 8"/>'), guc: ik('<path d="M4 9v6M7 7v10M17 7v10M20 9v6M7 12h10"/>'), macera: ik('<path d="M4 5c3-1.500 6-1 8 1 2-2 5-2.500 8-1v13c-3-1.500-6-1-8 1-2-2-5-2.500-8-1z"/><path d="M15 9.500l1 2 2 .2-1.500 1.400"/>'), kulak: ik('<path d="M5 14v-2a7 7 0 0 1 14 0v2"/><rect x="3" y="13" width="4.500" height="7" rx="2" fill="currentColor"/><rect x="16.500" y="13" width="4.500" height="7" rx="2" fill="currentColor"/>'),
  defter: ik('<path d="M6 3h12a1 1 0 0 1 1 1v16a1 1 0 0 1-1 1H6zM6 3v18M3.500 7H8M3.500 12H8M3.500 17H8"/><path d="M11 8h5M11 12h5"/>'), koy: ik('<path d="M3 12l6-5.500L15 12v8H3zM15 13.500h6V20h-6"/><path d="M7.500 20v-4.500h3V20M13 9.500l4-3.500 4.500 4"/>'),
  kupa: ik('<path d="M7 4h10v5c0 4-2 6.500-5 6.500S7 13 7 9z" fill="currentColor"/><path d="M7 5.500H4c0 4 1 6 3.500 6.500M17 5.500h3c0 4-1 6-3.500 6.500M12 15.500V19M8 20h8"/>'),
  tamam: ik('<path d="M4.500 12.500l5 5L20 7"/>'), sil: ik('<path d="M20 5H9l-6 7 6 7h11zM12 9.500l5 5M17 9.500l-5 5"/>'),
};
