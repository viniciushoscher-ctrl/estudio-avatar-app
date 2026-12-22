// Painel do iPhone já em 4K 16:9: o palco (1920x2160) no meio e a oficina desfocada dos lados, numa codificação só.
// Uso: node render4k.js eventos.json tarefas.json fundo.png processos
//   tarefas.json: [{ "ini": segundos, "n": quadros, "saida": "x.mp4" }]; pula as saídas que já existem.
const { chromium } = require('playwright'); const { spawn } = require('child_process');
const fs = require('fs'), path = require('path');
const [evA, tarA, fundo, procs] = process.argv.slice(2);
const FPS = +(process.env.FPS || 25), CRF = process.env.CRF || '19';
const ev = JSON.parse(fs.readFileSync(evA, 'utf8'));
const fila = JSON.parse(fs.readFileSync(tarA, 'utf8')).filter(t => !fs.existsSync(t.saida));
const total = fila.reduce((a, t) => a + t.n, 0); let feitos = 0; const t0 = Date.now();
async function trabalhador(b) {
  const pg = await b.newPage({ viewport: { width: 1920, height: 2160 } });
  pg.on('console', m => { if (m.type() === 'warning' || m.type() === 'error') console.log('[palco]', m.text()); });
  await pg.goto('file://' + path.resolve(__dirname, 'palco.html')); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(800);
  await pg.evaluate(e => window.iniciar(e), ev); await pg.evaluate(() => window.imagens());
  while (fila.length) {
    const t = fila.shift(), tmp = t.saida.replace(/\.mp4$/, '.parcial.mp4');
    const ff = spawn('ffmpeg', ['-loglevel', 'error', '-y', '-loop', '1', '-framerate', String(FPS), '-i', fundo,
      '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
      '-filter_complex', '[1]scale=in_range=pc:out_range=tv[p];[0]format=yuv420p[f];[f][p]overlay=960:0:shortest=1,format=yuv420p', '-frames:v', String(t.n),
      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', CRF, '-threads', '2', '-r', String(FPS), '-video_track_timescale', '12800', tmp],
      { stdio: ['pipe', 'inherit', 'inherit'] });
    ff.stdin.on('error', () => {});
    for (let i = 0; i < t.n; i++) {
      await pg.evaluate(x => window.render(x), t.ini + i / FPS);
      const buf = await pg.screenshot({ type: 'jpeg', quality: 93 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (++feitos % 1000 === 0) console.log(`${feitos}/${total} quadros, ${((Date.now() - t0) / 1000 / feitos).toFixed(3)} s cada`);
    }
    ff.stdin.end(); const cod = await new Promise(r => ff.on('close', r));
    if (cod) throw new Error('ffmpeg falhou em ' + t.saida);
    fs.renameSync(tmp, t.saida);
  }
}
(async () => {
  const bs = await Promise.all(Array.from({ length: +procs || 3 }, () => chromium.launch()));
  await Promise.all(bs.map(trabalhador)); await Promise.all(bs.map(b => b.close())); console.log('pronto', feitos, 'quadros');
})().catch(e => { console.error(e); process.exit(1); });
