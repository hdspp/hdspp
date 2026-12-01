# I Domingo de Adviento (ciclo B) — ficha y video

| Archivo | Qué es |
|---|---|
| `I_domingo_adviento_ficha.md` | La ficha completa (4 secciones, notas al pie y qué falta por verificar). |
| `I_domingo_adviento.mp4` | Video vertical 720×1280, ~4:53, sin audio (solo subtítulos). |
| `I_domingo_adviento.html` | La misma escena en HTML animado (se ve en un navegador). |
| `generar_video.py` | Genera el HTML a partir del texto. Usa el kit `../dibujos/kit/`. |
| `render_html.js` | Graba el HTML y lo convierte a MP4 (Node + Playwright + ffmpeg). |
| `duracion.json` | Tiempos de cada escena y tarjeta (lo lee `render_html.js`). |

## Regenerar el video
```bash
python3 generar_video.py                       # crea el HTML y duracion.json
npm i playwright                               # solo la primera vez
node render_html.js I_domingo_adviento.html I_domingo_adviento.mp4   # tarda lo que dura el video
```

## Cómo cambiar el texto o los tiempos
Los textos están al inicio de `generar_video.py` (`LECTURA`, `JUD`, `PAD`, `COM`, `PREGUNTA`).
El ritmo de lectura se ajusta en las fórmulas `words(...) / 2.8` (lectura) y `/ 3.0` (resto).

## Pendiente antes de publicar
- Las citas marcadas «por verificar» en la ficha (notas 1, 2, 4, 6 y 7) y «por confirmar» (nota 5) no se leyeron en su fuente original. Revisarlas contra edición impresa o fuente oficial.
- El video no incluye el párrafo del comentario sobre «Fiel es Dios» (1 Co 1,8-9); sí está en la ficha.
- No tiene voz: se puede grabar locución encima (la duración de cada tarjeta está en `duracion.json`).
