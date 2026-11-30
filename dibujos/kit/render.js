// Graba un SVG animado y lo convierte a MP4 vertical.
// Requisitos: node, playwright (npm i playwright), ffmpeg.
// Uso: node render.js entrada.svg salida.mp4 [segundos=14] [ancho=1080] [alto=1920]
const { chromium } = require('playwright');
const { spawnSync } = require('child_process');
const fs = require('fs'), path = require('path'), os = require('os');
const [,, entrada, salida, seg = '14', ancho = '1080', alto = '1920'] = process.argv;
if (!entrada || !salida) { console.error('Uso: node render.js entrada.svg salida.mp4 [segundos] [ancho] [alto]'); process.exit(1); }
(async () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'hspp-'));
  const b = await chromium.launch();
  const c = await b.newContext({ viewport: { width: +ancho, height: +alto },
    recordVideo: { dir, size: { width: Math.round(ancho / 2), height: Math.round(alto / 2) } } });
  const p = await c.newPage();
  await p.goto('file://' + path.resolve(entrada));
  await p.waitForTimeout((+seg + 1.2) * 1000);
  await c.close(); await b.close();
  const webm = path.join(dir, fs.readdirSync(dir).find(f => f.endsWith('.webm')));
  const r = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-ss', '0.6', '-t', seg, '-i', webm,
    '-vf', `scale=${ancho}:${alto}:flags=lanczos,fps=30`, '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', salida], { stdio: 'inherit' });
  process.exit(r.status || 0);
})();
