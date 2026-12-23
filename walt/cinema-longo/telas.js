// node telas.js pasta parte partes [id,id]: fotografa a tela do iPhone (palco.html) em cada cena "fone", só quando ela muda.
// Grava pasta/fr/fID_K.jpg, fID.json = {m:[foto de cada quadro], y:[altura do que está em destaque, 0 a 2584, ou null]} e fr/molde.png (recorte do aparelho).
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const [D, pa, pt, so] = process.argv.slice(2), ids = so && so.split(',').map(Number), F = D + '/fr/'; fs.mkdirSync(F, { recursive: true });
  const C = JSON.parse(fs.readFileSync(D + '/cenas.json')).filter(c => c.tipo === 'fone' && (!ids || ids.includes(c.id))).filter((c, i) => i % +pt === +pa);
  const ev = JSON.parse(fs.readFileSync(D + '/eventos.json')), b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 1222, height: 2584 } });
  await pg.goto('file://' + path.resolve(__dirname, '../motor-iphone/palco.html')); await pg.evaluate(() => document.fonts.ready);
  await pg.evaluate(e => window.iniciar(e), ev);
  await pg.addStyleTag({ content: 'html,body,#stage{background:transparent!important;width:1222px;height:2584px}#stage:after,#pill,#cards{display:none!important}#phone{left:0!important;top:0!important;margin:0!important;transform:none!important;visibility:visible!important;box-shadow:0 0 0 4px #0c0c0d inset!important}#hl{border-width:10px!important}' });
  // [fotos] do cenas.txt: "Mary = nome" (rosto pelo nome na tela), "tela:Mary = nome", "eu = nome" (quadrinho sem nome), "tela = nome" (foto aberta)
  await pg.evaluate(([f, base]) => { const poe = (e, n) => { e.style.background = `url("${base}${n}") center/cover`; };
    for (const s of document.querySelectorAll('.scr')) { const id = s.id.replace(/^s-/, '');
      for (const e of s.querySelectorAll('div')) if ((e.getAttribute('style') || '').includes('linear-gradient(170deg')) {
        const nome = e.textContent.trim(), n = f[id + ':' + (nome || 'eu')] || f[nome || 'eu']; if (n) { [...e.children].forEach(x => { if (!x.textContent.trim() || f[id + ':' + nome]) x.remove(); }); poe(e, n); } }
      if (f[id]) { const e = s.querySelector('[style*="overflow:hidden"]'); [...e.children].forEach(x => { if (!x.querySelector('svg') && !x.dataset.l) x.remove(); }); poe(e, f[id]); } } },
    [ev.fotos || {}, 'file://' + path.resolve(D) + '/']);
  await pg.evaluate(() => window.imagens()); await pg.waitForTimeout(800);
  if (+pa === 0) await pg.screenshot({ path: F + 'molde.png', omitBackground: true });
  for (const c of C) {
    if (fs.existsSync(F + `f${c.id}.json`)) { const v = JSON.parse(fs.readFileSync(F + `f${c.id}.json`)); if (v.ini === c.ini && v.fim === c.fim) continue; }
    const N = Math.round((c.fim - c.ini) * 25), m = [], y = [], q = []; let h0 = '', k = -1;
    for (let i = 0; i < N; i++) {
      const r = await pg.evaluate(t => { window.render(t);
        const h = document.getElementById('hl'), p = document.getElementById('tap'), on = h.style.display === 'block', tp = p.style.display === 'block'; h.style.opacity = on ? 1 : 0;
        const v = [...document.querySelectorAll('.scr')].filter(e => e.style.display !== 'none').map(e => e.id + e.style.transform + ((e.querySelector('.content') || {}).style || {}).transform).join('|');
        let z = v + h.style.cssText + p.style.cssText + ['pass', 'cc', 'menu', 'menubg', 'alert'].map(i => document.getElementById(i)).map(e => e.style.cssText + (e.style.display !== 'none' ? e.innerHTML : '')).join('')
          + [...document.querySelectorAll('.scr')].filter(e => e.style.display !== 'none').map(e => [...e.querySelectorAll('.tog i,.barra i,.chk,[data-vk]')].map(x => (x.parentNode.className || '') + x.style.left + x.style.visibility + x.textContent).join()).join('');
        return { z, y: on ? parseFloat(h.style.top) + parseFloat(h.style.height) / 2 + 26 : tp && parseFloat(p.style.top) < 2500 ? parseFloat(p.style.top) + 26 : null, a: on ? parseFloat(h.style.height) : 0, tp }; }, c.ini + i / 25);
      if (r.z !== h0) { k++; await pg.screenshot({ path: `${F}f${c.id}_${k}.jpg`, type: 'jpeg', quality: 93 }); h0 = r.z; }
      m.push(k); y.push(r.y); q.push(r.tp ? 1 : 0);
    }
    fs.writeFileSync(F + `f${c.id}.json`, JSON.stringify({ ini: c.ini, fim: c.fim, m, y, toque: q })); console.log(c.id, c.linha, N, k + 1);
  }
  await b.close(); console.log('pronto');
})();
