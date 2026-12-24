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
// Tela igual à última fotografada reaproveita a foto. A deriva lenta do celular é menor que 0,3 px por quadro, então basta
// 1 foto a cada PULO quadros; toque, rolagem, zoom ou troca de tela são fotografados na hora.
const PULO = +(process.env.PULO || 3); let fotos = 0;
const andou = (m, p) => p ? Math.abs(m[0] - p[0]) + Math.abs(m[1] - p[1]) + Math.abs(m[2] - p[2]) * 1300 : 9;
const ASSINA = ([t]) => { window.render(t);
  const ph = document.getElementById('phone'), hl = document.getElementById('hl'), a = ph.style.transform, o = hl.style.opacity, c = [hl.style.left, hl.style.top, hl.style.width, hl.style.height];
  const caixa = c.map(x => Math.round((parseFloat(x) || 0) / 3)).join();
  ph.style.transform = ''; hl.style.opacity = ''; hl.style.left = hl.style.top = hl.style.width = hl.style.height = '';
  const h = document.body.innerHTML + caixa; ph.style.transform = a; hl.style.opacity = o; [hl.style.left, hl.style.top, hl.style.width, hl.style.height] = c;
  let k = 5381; for (let i = 0; i < h.length; i++) k = (k * 33 ^ h.charCodeAt(i)) | 0;
  return { k: k + ':' + h.length, parado: ph.style.visibility === 'hidden', m: (a.match(/-?[\d.]+(e-?\d+)?/g) || [0, 0, 1]).map(Number) }; };
async function trabalhador(b) {
  const pg = await b.newPage({ viewport: { width: 1920, height: 2160 } });
  pg.on('console', m => { if (m.type() === 'warning' || m.type() === 'error') console.log('[palco]', m.text()); });
  await pg.goto('file://' + path.resolve(__dirname, 'palco.html')); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(800);
  await pg.evaluate(e => window.iniciar(e), ev); await pg.evaluate(() => window.imagens());
  while (fila.length) {
    const t = fila.shift(), tmp = t.saida.replace(/\.mp4$/, '.parcial.mp4');
    const ff = spawn('ffmpeg', ['-loglevel', 'error', '-y', '-framerate', String(FPS), '-i', fundo,
      '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
      '-filter_complex', `[1]scale=in_range=pc:out_range=tv[p];[0]format=yuv420p,loop=-1:1:0,setpts=N/${FPS}/TB[f];[f][p]overlay=960:0:shortest=1,format=yuv420p`, '-frames:v', String(t.n),
      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', CRF, '-threads', '2', '-r', String(FPS), '-video_track_timescale', '12800', tmp],
      { stdio: ['pipe', 'inherit', 'inherit'] });
    ff.stdin.on('error', () => {});
    let buf = null, marca = null, pos = null, ult = 0;
    for (let i = 0; i < t.n; i++) {
      const r = await pg.evaluate(ASSINA, [t.ini + i / FPS]);
      if (!buf || r.k !== marca || (!r.parado && (i - ult >= PULO || andou(r.m, pos) > 1))) {
        buf = await pg.screenshot({ type: 'jpeg', quality: 93 }); marca = r.k; pos = r.m; ult = i; fotos++;
      }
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
  await Promise.all(bs.map(trabalhador)); await Promise.all(bs.map(b => b.close())); console.log('pronto', feitos, 'quadros,', fotos, 'fotos');
})().catch(e => { console.error(e); process.exit(1); });
