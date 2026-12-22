// Renderiza o painel do iPhone (1920x2160) quadro a quadro e manda direto para o ffmpeg (sem gravar imagens no disco).
// Uso: node render.js eventos.json ini fim fps saida.mp4
// eventos com "telas" (vídeos 10+) usam palco.html; os do vídeo 9 (eventos9.json) usam palco9.html.
const { chromium } = require('playwright'); const { spawn } = require('child_process');
const fs = require('fs'), path = require('path');
(async () => {
  const [evA, iniA, fimA, fpsA, out] = process.argv.slice(2); const ini=+iniA, fim=+fimA, fps=+fpsA;
  const ev = JSON.parse(fs.readFileSync(evA, 'utf8')); const novo = !!ev.telas;
  const liso = !!ev.liso, tmp = out + '.quadros'; if (liso) fs.mkdirSync(tmp, { recursive: true });
  // "liso": grava só as telas diferentes e uma lista com a duração de cada uma (bem mais rápido que mandar cada quadro ao ffmpeg)
  const ff = !liso && spawn('ffmpeg', ['-loglevel','error','-y','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-',
    '-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-r',String(fps),out], {stdio:['pipe','inherit','inherit']});
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1920, height: 2160 } });
  pg.on('console', m => { if (m.type() === 'warning' || m.type() === 'error') console.log('[palco]', m.text()); });
  await pg.goto('file://' + path.resolve(__dirname, novo ? 'palco.html' : 'palco9.html')); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(1000);
  if (novo) { await pg.evaluate(e => window.iniciar(e), ev); await pg.evaluate(() => window.imagens()); } else await pg.evaluate(e => window.iniciar(e.eventos, e.resumo), ev);
  const N = Math.round((fim - ini) * fps); const t0 = Date.now(); const lista = []; let novos = 0;
  // "liso": tela sem deriva. A própria página avança enquanto a tela (DOM inteiro) já for conhecida e só volta aqui para fotografar uma nova.
  for (let i = 0; liso && i < N;) {
    const r = await pg.evaluate(([i, N, ini, fps]) => {
      const m = window.__vistas = window.__vistas || new Map(), ids = [];
      for (; i < N; i++) {
        window.render(ini + i / fps); const h = document.body.innerHTML;
        if (!m.has(h)) { m.set(h, m.size); ids.push(m.size - 1); return { ids, nova: m.size - 1 }; }
        ids.push(m.get(h)); if (ids.length >= 900) break;
      }
      return { ids, nova: null };
    }, [i, N, ini, fps]);
    if (r.nova !== null) { await pg.screenshot({ type: 'jpeg', quality: 95, path: `${tmp}/${r.nova}.jpg` }); novos++; }
    for (const h of r.ids) { const u = lista[lista.length - 1], a = `${tmp}/${h}.jpg`; if (u && u[0] === a) u[1]++; else lista.push([a, 1]); }
    i += r.ids.length;
  }
  for (let i = 0; !liso && i < N; i++) {
    await pg.evaluate(t => window.render(t), ini + i / fps);
    const buf = await pg.screenshot({ type: 'jpeg', quality: 93 }); novos++;
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 300 === 0) console.log(`${path.basename(out)}: ${i}/${N} (${((Date.now()-t0)/1000/(i+1)).toFixed(2)} s/quadro)`);
  }
  if (liso) {
    await b.close(); lista.push([lista[lista.length - 1][0], 1]);
    fs.writeFileSync(tmp + '/lista.txt', 'ffconcat version 1.0\n' + lista.map(([a, k]) => `file '${path.resolve(a)}'\noption framerate ${fps}\nduration ${(k / fps).toFixed(6)}\n`).join(''));
    const f2 = spawn('ffmpeg', ['-loglevel','error','-y','-f','concat','-safe','0','-i',tmp + '/lista.txt','-vf',`fps=${fps}:round=near`,'-frames:v',String(N),
      '-c:v','libx264','-preset','ultrafast','-crf','12','-pix_fmt','yuv420p','-r',String(fps),out], { stdio: 'inherit' });
    const c = await new Promise(r => f2.on('close', r)); if (c) process.exit(1); fs.rmSync(tmp, { recursive: true });
    console.log('pronto', out, `${novos}/${N} telas novas, ${((Date.now() - t0) / 1000).toFixed(0)} s`); return;
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); console.log('pronto', out, `${novos}/${N} telas novas`);
})();
