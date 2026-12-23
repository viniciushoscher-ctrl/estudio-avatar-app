// Fotos do iPhone em tamanho grande, uma por estado novo da tela. node fones.js NN processos
// Lê D/eventos.json e D/fones.json [{id, ini, n}]; grava D/fo/<imagem>.jpg e D/fo/s<id>.json {q:[imagem por quadro], y:[altura do destaque por quadro, 0 a 1 ou null], toques:[...]}
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [V, procs] = process.argv.slice(2), D = process.env.CINE || `/home/user/cine/v${V}`, WALT = process.env.WALT || '/home/user/estudio-avatar-app/walt';
const ev = JSON.parse(fs.readFileSync(D + '/eventos.json')), fila = JSON.parse(fs.readFileSync(D + '/fones.json')), FPS = 25, t0 = Date.now(); let fotos = 0, feitos = 0;
const novo = fs.statSync(D + '/fones.json').mtimeMs, tem = s => { try { return fs.statSync(`${D}/fo/s${s.id}.json`).mtimeMs > novo; } catch { return false; } };   // retoma de onde parou
ev.eventos = ev.eventos.filter(e => !['card', 'pill', 'crumb', 'reveal', 'stamp'].includes(e.op)); fs.mkdirSync(D + '/fo', { recursive: true });
const CSS = `html,body,#stage{width:1222px!important;height:2584px!important;background:#000!important}#stage:after{display:none!important}#pill{display:none!important}
#phone{left:0!important;top:0!important;margin:0!important;transform:none!important;box-shadow:none!important;border-radius:0!important}#hl{opacity:1!important;border-width:11px!important}`;
async function um(b, w) {
  const pg = await b.newPage({ viewport: { width: 1222, height: 2584 }, deviceScaleFactor: 1.5 });
  await pg.goto('file://' + path.resolve(WALT, 'motor-iphone/palco.html')); await pg.addStyleTag({ content: CSS }); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(600);
  await pg.evaluate(e => window.iniciar(e), ev); await pg.evaluate(() => window.imagens && window.imagens());
  const visto = new Map(); let c = 0;
  while (fila.length) {
    const s = fila.shift(); if (tem(s)) continue; const q = [], y = [], tq = []; let ant = false;
    for (let i = 0; i < s.n; i++) {
      const r = await pg.evaluate(t => { window.render(t); const H = document.getElementById('hl'), P = document.getElementById('tap'), m = e => { const b = e.getBoundingClientRect(); return (b.top + b.height / 2) / 2584; };
        const tela = [...document.querySelectorAll('.scr')].filter(e => e.style.display !== 'none').map(e => e.outerHTML).join('');
        const h = tela + ['hl', 'tap', 'pass', 'menu', 'alert', 'cc'].map(k => { const e = document.getElementById(k); return e.style.display === 'none' ? '' : e.outerHTML; }).join('|'); let k = 5381, k2 = 7;
        for (let i = 0; i < h.length; i++) { const c = h.charCodeAt(i); k = (k * 33 ^ c) | 0; k2 = (k2 * 131 + c) | 0; }
        return { h: k + '_' + k2, y: H.style.display !== 'none' ? m(H) : P.style.display !== 'none' ? m(P) : null, t: P.style.display !== 'none' }; }, s.ini + i / FPS);
      if (!visto.has(r.h)) { const n = `${process.pid}_${w}_${c++}`; await pg.screenshot({ path: `${D}/fo/${n}.jpg`, type: 'jpeg', quality: 92 }); visto.set(r.h, n); fotos++; }
      q.push(visto.get(r.h)); y.push(r.y); if (r.t && !ant) tq.push(i); ant = r.t;
    }
    fs.writeFileSync(`${D}/fo/s${s.id}.json`, JSON.stringify({ q, y, toques: tq })); if (++feitos % 25 === 0) console.log(feitos, 'cenas,', fotos, 'fotos,', ((Date.now() - t0) / 1000).toFixed(0), 's');
  }
}
(async () => { const b = await Promise.all(Array.from({ length: +procs || 3 }, () => chromium.launch())); await Promise.all(b.map(um)); await Promise.all(b.map(x => x.close())); console.log('pronto', fotos, 'fotos', ((Date.now() - t0) / 1000).toFixed(0), 's'); })().catch(e => { console.error(e); process.exit(1); });
