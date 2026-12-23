// node grafs.js pasta: letreiros e quadros (graf.html) em PNG 3840x2160 transparente. Lê pasta/grafs.json (de grafs.py): [{arq, ...estado}]
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => { const D = process.argv[2], L = JSON.parse(fs.readFileSync(D + '/grafs.json')), F = D + '/fr/'; fs.mkdirSync(F, { recursive: true });
  const b = await chromium.launch(), g = await b.newPage({ viewport: { width: 3840, height: 2160 } }); await g.goto('file://' + path.resolve(__dirname, 'graf.html')); await g.evaluate(() => document.fonts.ready);
  const cor = fs.existsSync(D + '/cor.txt') ? fs.readFileSync(D + '/cor.txt', 'utf8').trim() : '#FFD21F';
  if (cor !== '#FFD21F') await g.evaluate(c => { const e = document.querySelector('style'); e.textContent = e.textContent.replaceAll('#FFD21F', c); window.G = eval('(' + String(window.G).replaceAll('#FFD21F', c) + ')'); }, cor);
  let u = 0; const feito = fs.existsSync(F + 'feitos.json') ? JSON.parse(fs.readFileSync(F + 'feitos.json')) : {};
  for (const o of L) { const k = JSON.stringify(o); if (feito[o.arq] === k) continue; await g.evaluate(o => G(o), o); await g.evaluate(() => Promise.all([...document.images].map(i => i.complete ? 0 : i.decode()))); await g.screenshot({ path: F + o.arq + '.png', omitBackground: true }); feito[o.arq] = k; if (++u % 20 === 0) fs.writeFileSync(F + 'feitos.json', JSON.stringify(feito)); }
  fs.writeFileSync(F + 'feitos.json', JSON.stringify(feito)); await b.close(); console.log(L.length, 'letreiros'); })();
