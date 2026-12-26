// Renderiza o painel do iPhone (1920x2160) quadro a quadro e manda direto para o ffmpeg (sem gravar imagens no disco).
// Uso: node render.js eventos.json ini fim fps saida.mp4
// eventos com "telas" (vídeos 10+) usam palco.html; os do vídeo 9 (eventos9.json) usam palco9.html.
const { chromium } = require('playwright'); const { spawn } = require('child_process');
const fs = require('fs'), path = require('path');
(async () => {
  const [evA, iniA, fimA, fpsA, out] = process.argv.slice(2); const ini=+iniA, fim=+fimA, fps=+fpsA;
  const ev = JSON.parse(fs.readFileSync(evA, 'utf8')); const novo = !!ev.telas;
  const ff = spawn('ffmpeg', ['-loglevel','error','-y','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-',
    '-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-r',String(fps),out], {stdio:['pipe','inherit','inherit']});
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1920, height: 2160 } });
  pg.on('console', m => { if (m.type() === 'warning' || m.type() === 'error') console.log('[palco]', m.text()); });
  await pg.goto('file://' + path.resolve(__dirname, novo ? 'palco.html' : 'palco9.html')); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(1000);
  if (novo) { await pg.evaluate(e => window.iniciar(e), ev); await pg.evaluate(() => window.imagens()); } else await pg.evaluate(e => window.iniciar(e.eventos, e.resumo), ev);
  const N = Math.round((fim - ini) * fps); const t0 = Date.now(); const PULO = +(process.env.PULO || 4);
  let buf = null, marca = null, pos = null;
  const andou = (m, p) => p ? Math.abs(m[0] - p[0]) + Math.abs(m[1] - p[1]) + Math.abs(m[2] - p[2]) * 1300 : 9;   // px que a borda do celular andou (o foco dá zoom rápido)
  let ult = 0, fotos = 0;
  for (let i = 0; i < N; i++) {
    // tela igual à última fotografada: o cartão parado reaproveita a foto; no celular a deriva é < 0,3 px por quadro,
    // então basta 1 foto a cada PULO quadros. Qualquer mudança (toque, rolagem, troca de tela) é fotografada na hora.
    const r = await pg.evaluate(([t, novo]) => { window.render(t); if (!novo) return null;
      const ph = document.getElementById('phone'), hl = document.getElementById('hl'), a = ph.style.transform, o = hl.style.opacity, c = [hl.style.left, hl.style.top, hl.style.width, hl.style.height];
      const caixa = c.map(x => Math.round((parseFloat(x) || 0) / 3)).join();   // a caixa oscila frações de pixel com a deriva
      ph.style.transform = ''; hl.style.opacity = ''; hl.style.left = hl.style.top = hl.style.width = hl.style.height = '';
      const h = document.body.innerHTML + caixa; ph.style.transform = a; hl.style.opacity = o; [hl.style.left, hl.style.top, hl.style.width, hl.style.height] = c;
      let k = 5381; for (let i = 0; i < h.length; i++) k = (k * 33 ^ h.charCodeAt(i)) | 0;
      return { k: k + ':' + h.length, parado: ph.style.visibility === 'hidden', m: (a.match(/-?[\d.]+(e-?\d+)?/g) || [0, 0, 1]).map(Number) }; }, [ini + i / fps, novo]);
    if (!buf || !r || r.k !== marca || (!r.parado && (i - ult >= PULO || andou(r.m, pos) > 1.2))) {
      buf = await pg.screenshot({ type: 'jpeg', quality: 93 }); marca = r && r.k; pos = r && r.m; ult = i; fotos++;
    }
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 300 === 0) console.log(`${path.basename(out)}: ${i}/${N} (${((Date.now()-t0)/1000/(i+1)).toFixed(2)} s/quadro)`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); console.log('pronto', out, `${fotos}/${N} fotos, ${((Date.now()-t0)/60000).toFixed(1)} min`);
})();
