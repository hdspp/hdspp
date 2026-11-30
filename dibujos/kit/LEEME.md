# Kit de dibujos animados HSpP

Personajes «cono + cabeza redonda» animados en SVG, pensados para videos verticales (1080×1920).

## Qué hay aquí
| Archivo | Para qué sirve |
|---|---|
| `hspp_estilo.py` | Librería: personajes, globos, nubes, sol, animaciones. Solo Python 3. |
| `ejemplo_escena.py` | Escena de ejemplo (Jn 21,15 «¿Me amas?»). Cópiala para empezar una nueva. |
| `render.js` | Convierte un SVG animado en MP4 (Node + Playwright + ffmpeg). |
| `ESTILO.md` | Reglas de estilo: proporciones, cara, colores, animaciones. |
| `PROMPT_OTRO_CHAT.md` | Texto para pegar en otro chat o proyecto. |
| `historico/` | Scripts de las escenas ya hechas (referencia; escenas 04 y 05 tienen sus propios dibujos de fondo). |
| `../*.svg`, `../*.mp4` | Escenas terminadas. |

## Crear una escena nueva
```bash
cp ejemplo_escena.py mi_escena.py      # edita personajes, textos y tiempos
python3 mi_escena.py                    # genera el .svg (ábrelo en el navegador)
npm i playwright                        # solo la primera vez
node render.js mi_escena.svg mi_escena.mp4 10    # 10 = segundos del bucle
```
Requisitos del render: `node`, `playwright` (con su navegador, `npx playwright install chromium`) y `ffmpeg`.

## Ideas rápidas
- Un personaje: `persona(x, y_pies, escala, color, letra, aureola=…, pelo=…, habla=…, saluda=…, camina=…)`.
- Diálogo: `globo("g1", x, y, ancho, alto, ["línea 1","línea 2"], cola_x, cola_y)` y los tiempos en `css_dialogo(T, globos=[...], habla=[...])`.
- Caminar por un sendero: `par_caminando(path, T, t0, t1, contenido)` (ver `historico/05_…`).
- Colores de cada apóstol: `PALETA["pedro"]`, `PALETA["juan"]`, etc.

## Nota sobre el estilo
Es un estilo **propio**, inspirado en la idea general de los dibujos de un libro de catequesis (cuerpo cono, cabeza redonda, inicial en el cuerpo), pero con color, mejillas, sandalias, fondos y animación distintos. No incluye ni copia los dibujos del libro. Si publicas o vendes el material, conviene mantener esa distancia y, si usas más elementos del libro, pedir permiso a quien tenga los derechos.
