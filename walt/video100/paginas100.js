// Páginas do jornal do vídeo 100 (jogo dos erros com os dois perfis): node walt/video100/paginas100.js PASTA_IMG [nomes separados por vírgula]
// Lê as imagens geradas em PASTA_IMG e grava p_*.png (3360x1920) na mesma pasta. Rode de novo se refizer alguma imagem usada aqui.
const { chromium } = require('playwright'), path = require('path');
const I = path.resolve(process.argv[2]), so = process.argv[3] && process.argv[3].split(',');
const im = (n, w, h, pos = 'center/cover', est = '') => `<div class="im" style="width:${w}px;height:${h}px;background:url('file://${I}/${n}.png') ${pos};${est}"></div>`;
const FUNDO = 'width:3360px;height:1920px;position:relative;overflow:hidden;background:#F3EDE0';
const pag = (titulo, corpo, sub = '') => `<div style="${FUNDO}"><div class="grao"></div><div class="tit">${titulo}</div>${sub ? `<div class="sub">${sub}</div>` : ''}<div class="dois">${corpo}</div></div>`;
// cartão de perfil: linhas = pedaços de html abaixo do nome
const perfil = (letra, meio, { nome = 'Betty Wilson', capa = 'rosas', face = 'betty', topo = 330 } = {}) => `<div class="perf"><div class="let">${letra}</div>${im(capa, 1260, topo, 'center/cover', 'border-radius:26px 26px 0 0')}
  <div style="position:absolute;left:60px;top:${topo - 170}px" data-c="face">${im(face, 340, 340, 'center/cover', 'border-radius:50%;border:14px solid #fff')}</div><div style="position:absolute;left:450px;top:${topo + 26}px;font:800 104px Inter;letter-spacing:-3px" data-c="nome">${nome}</div><div style="position:absolute;left:0;right:0;top:${topo + 220}px;padding:0 60px">${meio}</div></div>`;
const tx = (t, c, s = 72, w = 600) => `<div style="margin-bottom:22px"><span data-c="${c}" style="display:inline-block;font:${w} ${s}px Inter;padding:4px 10px;margin-left:-10px">${t}</span></div>`;
const tres = (a, h = 480) => `<div style="display:flex;gap:18px;margin-top:26px">${a.map(n => im(n, 368, h)).join('')}</div>`;
const SOBRE = tx('Lives in Ohio. Loves roses.', 'ohio', 66, 500), FOTOS = ['b_jardim', 'tyler', 'rosas'];
const amigos = l => `<div data-c="lista" style="display:flex;gap:20px;padding:20px;margin:6px -20px 0">${['irma', 'ruth', 'dale', 'rosemary', 'senhora_celular'].map(n => im(n, 206, 206, 'center 20%/210%', 'border-radius:50%')).join('')}</div>`;
const base = (l, ex = '') => perfil(l, SOBRE + `<div style="font:700 60px Inter;margin-top:10px">Friends</div>` + amigos(l) + tres(FOTOS, 286) + ex);
const tempo = (l, ls) => perfil(l, `<div style="display:flex;flex-direction:column;gap:16px">${ls.map(([d, n], i) => `<div style="display:flex;gap:40px;align-items:center">${im(n, 300, 156)}<span data-c="d${i}" style="font:600 68px Inter;padding:8px 24px">${d}</span></div>`).join('')}</div>`, { topo: 210 });
const com = (n, q, t) => `<div style="display:flex;gap:24px;align-items:center;margin-top:18px">${im(n, 110, 110, 'center 20%/210%', 'border-radius:50%')}<div style="background:#ECEEF0;border-radius:40px;padding:14px 34px;font:400 52px/1.2 Inter"><b>${q}</b> ${t}</div></div>`;
const rosa = (l, d, cs) => perfil(l, `<div style="font:500 56px Inter;color:#666;margin-bottom:16px">${d}</div>${im('b_jardim', 1140, 330)}<div data-c="coment" style="min-height:400px;padding:10px 0">${cs}</div>`, { topo: 210 });
const casa = (ed) => `<div class="perf" style="padding:40px;width:1300px;height:1180px;box-sizing:border-box"><div data-c="cena" style="position:relative;width:1220px;height:1100px;overflow:hidden">${im('passatempo', 1220, 1100, 'var(--pp)')}${ed}</div></div>`;
// apaga o botão de baixo do casaco copiando o tecido 46 px acima (a figura entra 1925 px de largura, cortada 352 px à esquerda)
const PASS = `<div data-c="botao" style="position:absolute;left:894px;top:782px;width:76px;height:76px"><div style="position:absolute;left:24px;top:24px;width:27px;height:28px;border-radius:9px;overflow:hidden"><div style="position:absolute;left:-918px;top:-760px;width:1220px;height:1100px">${im('passatempo', 1220, 1100, 'var(--pp)')}</div></div></div>`;
const PAS = '<svg style="position:absolute;left:560px;top:90px" width="190" height="130" viewBox="0 0 190 130" data-c="passaro"><path d="M20 70Q60 20 95 66Q130 20 172 62Q128 54 98 98Q62 54 20 70Z" fill="#39434d"/></svg>';
const P = {
  p_duas: [pag('Spot the Difference', base('A') + base('B'), 'Which one is Betty?'), []],
  p_passa: [pag('Spot the Difference', casa('') + casa(PAS + PASS), 'The Sunday puzzle'), []],
  p_passac: [pag('Spot the Difference', casa('') + casa(PAS + PASS), 'The Sunday puzzle'), [['passaro', 0], ['botao', 0]]],
  p_dez: [pag('Circle Number Ten', base('A') + base('B'), 'The same on both pages'), [['?', 0], ['?', 1]]],
  p_d1: 0, p_d1c: [pag('Difference One', perfil('A', SOBRE + `<div style="margin:46px 0 60px"><span data-c="bt" class="btn" style="background:#E3E6E8;color:#222">Friends ✓</span></div>` + tres(FOTOS, 400)) + perfil('B', tx('would like to be your friend', 'quer', 66, 500) + `<div style="margin:46px 0 60px"><span data-c="bt" class="btn">Confirm</span></div>` + tres(FOTOS, 400)), 'You’re already friends'), [['bt', 1]]],
  p_d2c: [pag('Difference Two', perfil('A', tx('214 friends', 'n', 130, 800) + '<div style="height:34px"></div>' + SOBRE + tres(FOTOS, 370)) + perfil('B', tx('11 friends', 'n', 130, 800) + '<div style="height:34px"></div>' + SOBRE + tres(FOTOS, 370)), 'How many friends'), [['n', 0], ['n', 1]]],
  p_d3: 0, p_d3c: [pag('Difference Three', tempo('A', [['This Sunday', 'b_jardim'], ['Christmas', 'b_natal'], ['Two years ago', 'b_muleta'], ['Five years ago', 'b_cruzeiro'], ['Fifteen years ago', 'b_meia']]) + tempo('B', [['Tuesday, 2:14', 'b_jardim'], ['Tuesday, 2:15', 'tyler'], ['Tuesday, 2:16', 'rosas'], ['Tuesday, 2:17', 'b_varanda'], ['Tuesday, 2:18', 'b_ri']]), 'How far back it goes'), [['d0', 1], ['d2', 1], ['d4', 1]]],
  p_d4c: [pag('Difference Four', rosa('A', 'Sunday', com('ruth', 'Ruth', 'Beautiful!') + com('rosemary', 'Rosemary', 'What do you feed it?') + com('irma', 'Peggy', 'Mine came in earlier.')) + rosa('B', 'Tuesday', '<div style="text-align:center;padding-top:130px;font:500 66px Inter;color:#888">No comments yet</div>'), 'Nobody answers her'), [['coment', 1]]],
  p_seis: [`<div style="${FUNDO}"><div class="grao"></div><div class="tit">Six Pictures</div><div class="sub">The same age in every one</div><div style="position:absolute;left:420px;top:440px;display:grid;grid-template-columns:repeat(3,800px);gap:36px 60px">${['betty', 'b_jardim', 'b_varanda', 'b_ri', 'b_rega', 'b_celular'].map((n, i) => `<div class="pol" style="transform:rotate(${[-2, 1, 2, 1.5, -1, -2][i]}deg)">${im(n, 740, 500)}</div>`).join('')}</div></div>`, []],
  p_foco: [pag('Look Closely', ['A', 'B'].map(l => `<div class="perf" style="padding:50px;width:1300px;height:1180px;box-sizing:border-box;overflow:hidden"><div class="let">${l}</div><div style="overflow:hidden;width:1200px;height:1080px">${im('betty', 1200, 1080, 'center/cover', l === 'B' ? 'filter:blur(11px) saturate(.8);transform:scale(1.03)' : '')}</div></div>`).join(''), 'One is sharp. One is fuzzy.'), []],
  p_corte: [pag('Look in the Corners', `<div class="perf" style="padding:50px;width:1300px;height:1180px;box-sizing:border-box"><div class="let">A</div>${im('betty', 1200, 1080)}</div><div class="perf" style="padding:50px;width:1300px;height:1180px;box-sizing:border-box"><div class="let">B</div><div data-c="corte" style="position:absolute;left:330px;top:50px;width:640px;height:190px"></div>${im('betty', 1200, 1080, 'var(--corte)', 'filter:blur(3px)')}</div>`, 'Somebody cut this one'), [['corte', 0]]],
  p_quarenta: [`<div style="${FUNDO}"><div class="grao"></div><div class="tit">How One Betty Turns into Forty</div><div style="position:absolute;left:300px;top:400px;display:grid;grid-template-columns:repeat(10,1fr);gap:22px;width:2760px">${Array.from({ length: 40 }, (_, i) => `<div style="background:#fff;border-radius:18px;padding:12px 12px 10px;box-shadow:0 6px 20px rgba(0,0,0,.16)">${im('betty', 230, 226, 'center/cover', 'border-radius:10px')}<div style="font:700 32px/52px Inter;text-align:center">Betty Wilson</div></div>`).join('')}</div></div>`, []],
  p_dezx: [pag('Circle Number Ten', base('A') + base('B'), 'It isn’t the picture. It isn’t the roses.'), [['x:face', 0], ['x:face', 1], ['x:capa', 0], ['x:capa', 1]]],
  p_dezc: [pag('Circle Number Ten', base('A') + base('B'), 'The list of who trusts you'), [['lista', 0], ['lista', 1]]],
};
P.p_d1 = [P.p_d1c[0], []]; P.p_d3 = [P.p_d3c[0], []];
const CSS = `*{box-sizing:content-box;margin:0}body{color:#1b1b1b}.grao{position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(120,100,60,.035) 0 3px,transparent 3px 9px),radial-gradient(90% 90% at 50% 45%,transparent 60%,rgba(110,85,40,.16))}
.tit{position:absolute;left:0;right:0;top:158px;text-align:center;font:700 150px 'Liberation Serif';letter-spacing:-2px}.sub{position:absolute;left:0;right:0;top:322px;text-align:center;font:italic 400 76px 'Liberation Serif';color:#4b463c}
.dois{position:absolute;left:330px;right:330px;top:452px;display:flex;justify-content:space-between}.dois:before{content:'';position:absolute;left:50%;top:0;bottom:0;border-left:4px solid #1b1b1b33}
.perf{position:relative;width:1260px;height:1300px;background:#fff;border-radius:26px;box-shadow:0 14px 46px rgba(60,45,10,.28);overflow:visible}.let{position:absolute;right:30px;top:30px;width:130px;height:130px;border-radius:50%;background:#1b1b1b;color:#fff;font:700 88px/130px 'Liberation Serif';text-align:center;z-index:3}
.btn{display:inline-block;background:#2FA597;color:#fff;font:700 74px Inter;border-radius:26px;padding:34px 90px}.im{background-repeat:no-repeat}.pol{background:#fff;padding:30px 30px 60px;box-shadow:0 12px 36px rgba(60,45,10,.3)}
:root{--pp:center/cover;--corte:50% 92%/205%}svg.tr{position:absolute;left:0;top:0;z-index:9}`;
(async () => {
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 3360, height: 1920 } });

  const base = path.join(__dirname, '../motor-iphone/pag100.html');
  for (const [n, [html, marcas]] of Object.entries(P)) {
    if (so && !so.includes(n)) continue;
    require('fs').writeFileSync(base, `<!doctype html><meta charset=utf8><style>${CSS}</style><body>${html}`); await pg.goto('file://' + base); await pg.evaluate(() => document.fonts.ready);
    await pg.evaluate(marcas => {   // riscos de lápis vermelho: volta e meia, tremida, em volta do elemento marcado
      let o = `<svg class="tr" width="3360" height="1920" fill="none" stroke="#D2241F" stroke-width="17" stroke-linecap="round" stroke-linejoin="round" opacity=".93">`, s = 7; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647 - .5;
      const cir = r => { const cx = r.x + r.width / 2, cy = r.y + r.height / 2, a = r.width / 2 * 1.13 + 34, h = r.height / 2 * 1.13 + 36, p = []; for (let i = 0; i <= 46; i++) { const t = -2.3 + i / 46 * Math.PI * 2.32, k = 1 + (i / 46 - .5) * .07; p.push(`${(cx + a * k * Math.cos(t) + rnd() * 5).toFixed(1)} ${(cy + h * k * Math.sin(t) + rnd() * 5).toFixed(1)}`); } return `<path d="M${p.join('L')}"/>`; };
      for (const [m, i] of marcas) {
        if (m === '?') { const r = document.querySelectorAll('[data-c=lista]')[i].getBoundingClientRect(); const q = { x: r.x + r.width / 2 - 170, y: r.y + r.height / 2 - 170, width: 340, height: 340 };
          document.querySelectorAll('[data-c=lista]')[i].style.filter = 'blur(26px)'; document.querySelectorAll('[data-c=lista]')[i].previousElementSibling.style.visibility = 'hidden'; o += cir(q) + `<text x="${q.x + 170}" y="${q.y + 275}" text-anchor="middle" font-family="Liberation Serif" font-weight="700" font-size="300" fill="#D2241F" stroke="none">?</text>`; continue; }
        if (m.startsWith('x:')) { const e = m === 'x:capa' ? document.querySelectorAll('.perf')[i].querySelector('.im') : document.querySelectorAll('[data-c=face]')[i], r = e.getBoundingClientRect(), L = m === 'x:capa' ? { x: r.x + 620, y: r.y + 40, w: 330, h: 250 } : { x: r.x + 40, y: r.y + 40, w: r.width - 80, h: r.height - 80 };
          o += `<path d="M${L.x} ${L.y}L${L.x + L.w} ${L.y + L.h}M${L.x + L.w} ${L.y}L${L.x} ${L.y + L.h}" stroke-width="26"/>`; continue; }
        const e = document.querySelectorAll(`[data-c="${m}"]`)[i]; if (e) o += cir(e.getBoundingClientRect()); }
      document.body.insertAdjacentHTML('beforeend', o + '</svg>'); }, marcas);
    await pg.waitForTimeout(150); await pg.screenshot({ path: `${I}/${n}.png` }); console.log(n);
  }
  require('fs').unlinkSync(base); await b.close();
})();
