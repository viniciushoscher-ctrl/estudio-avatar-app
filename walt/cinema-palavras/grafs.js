// Textos e gráficos em PNG com transparência: node grafs.js NN [ids]
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'); const V = process.argv[2], so = process.argv[3] ? process.argv[3].split(',').map(Number) : null, D = process.env.CINE || `/home/user/cine/v${V}`;
(async () => { const L = JSON.parse(fs.readFileSync(D + '/shots.json')).filter(s => !so || so.includes(s.id)); fs.mkdirSync(D + '/gr', { recursive: true }); const fila = [];
  for (const s of L) { (s.txt || []).forEach((x, i) => fila.push([`t${s.id}_${i}`, { k: 't', ...x }, 0])); if (s.graf) for (let n = 0; n <= s.passos.length; n++) fila.push([`g${s.id}_${n}`, { ...s.graf, img: 'file://' + D + '/img' }, (s.n0 || 0) + n]); }
  const cache = {}, b = await chromium.launch(); let feitas = 0;
  await Promise.all([1, 2, 3].map(async () => { const p = await b.newPage({ viewport: { width: 3840, height: 2160 } }); await p.goto('file://' + path.resolve(__dirname, 'graf.html')); await p.evaluate(() => document.fonts.ready);
    while (fila.length) { const [nome, o, n] = fila.shift(), ch = JSON.stringify([o, n]), f = `${D}/gr/${nome}.png`; if (cache[ch]) { await cache[ch]; fs.copyFileSync(`${D}/gr/${cache[ch].n}.png`, f); continue; }
      const pr = (async () => { await p.evaluate(([o, n]) => { G(o, n); return Promise.all([...document.images].map(i => i.decode().catch(() => 0))); }, [o, n]); await p.screenshot({ path: f, omitBackground: true }); })(); pr.n = nome; cache[ch] = pr; await pr; feitas++; } }));
  await b.close(); console.log(feitas, 'imagens de texto'); })().catch(e => { console.error(e); process.exit(1); });
