// Graba la página HTML (animada con CSS/SMIL) y la convierte a MP4 vertical 720x1280.
// Requisitos: node, playwright, ffmpeg.   Uso: node render_html.js I_domingo_adviento.html I_domingo_adviento.mp4
const { chromium } = require('playwright');
const { spawnSync } = require('child_process');
const fs = require('fs'), path = require('path'), os = require('os');
const [,, entrada = 'I_domingo_adviento.html', salida = 'I_domingo_adviento.mp4'] = process.argv;
const meta = JSON.parse(fs.readFileSync(path.join(path.dirname(path.resolve(entrada)), 'duracion.json')));
const seg = meta.total;
(async () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'hspp-'));
  const b = await chromium.launch();
  const c = await b.newContext({ viewport: { width: 1080, height: 1920 }, recordVideo: { dir, size: { width: 720, height: 1280 } } });
  const p = await c.newPage();
  await p.goto('file://' + path.resolve(entrada));
  await p.waitForTimeout((seg + 1.2) * 1000);
  await c.close(); await b.close();
  const webm = path.join(dir, fs.readdirSync(dir).find(f => f.endsWith('.webm')));
  const r = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-ss', '0.6', '-t', String(seg), '-i', webm,
    '-vf', 'fps=30', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '24', '-preset', 'veryfast', salida], { stdio: 'inherit' });
  process.exit(r.status || 0);
})();
