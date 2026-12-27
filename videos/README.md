# Videos — Historia de la Salvación

Videos de los temas hechos con [Remotion](https://www.remotion.dev/). Cada tema es un
archivo de contenido, `src/temas/<tema>/tema.json`; la plantilla común lo convierte en video.

| Tema | Composición | Formato | Duración |
|---|---|---|---|
| Tema 1 · «En el principio» | `Tema01` | 1920×1080 | 4 min 43 s |
| I Domingo de Adviento (B) · «Velad» | `AdvientoB01` | 1080×1920 | 2 min 29 s |

## Carpetas

- `src/temas/<tema>/tema.json`: textos en pantalla, guion de la voz y dibujos. **Es lo que se edita.**
- `src/temas/<tema>/timing.json`: segundos de voz de cada escena. Lo genera `narracion.py`.
- `src/plantilla/`: montaje, duraciones, audio, tipos de escena y medidas de cada formato.
- `src/dibujos/`: biblioteca de dibujos animados. La lista está en `catalogo.json`.
- `public/<tema>/`: narración y música.

## Crear un tema nuevo

1. Crea `src/temas/tema02/tema.json`. Lo más rápido es copiar el de un tema parecido y cambiar
   los textos. El `id` debe ser igual al nombre de la carpeta. No copies `timing.json`.
2. Míralo con `npm run studio`. Sin narración se ve en silencio y con duraciones mínimas.
3. Genera la voz: `python3 scripts/narracion.py ruta/a/es_MX-claude-high.onnx tema02`
4. Ejecuta `npm run comprobar -- tema02`. Dirá cuánto dura el video.
5. Genera la música con esa duración o más: `python3 scripts/musica.py 300 public/tema02/musica.mp3`
6. Repite `npm run comprobar -- tema02` hasta que no haya errores.
7. Renderiza: `npm run render -- Tema02 out/tema-02.mp4`

La composición se llama como el `id`, con la primera letra en mayúscula.

## Contenido de tema.json

- `titulo`: aparece en la portada. `pie`: texto del pie de página.
- `formato`: `horizontal` o `vertical`.
- `ambiente`: `creacion` (el cielo va aclarando) o `adviento` (tinte morado).
- `escenas`: la lista, en orden.

Toda escena lleva `id` y `tipo`. Puede llevar `voz` (lo que dice el narrador), `calidez`
(del cielo nocturno, 0, al amanecer, 1) y `estrellas` (`true` o `false`).

| Tipo | Campos | Opcionales |
|---|---|---|
| `portada` | `antetitulo` | `subtitulo`, `dibujo` |
| `lectura` | `rotulo`, `ref`, `pantalla` | |
| `dibujo` | `rotulo`, `dibujo`, `pantalla` | `ref` |
| `seccion` | `numero`, `pantalla` | |
| `cita` | `rotulo`, `pantalla`, `fuente` | |
| `comentario` | `rotulo`, `pantalla` | |
| `pregunta` | `rotulo`, `pantalla` | |
| `cierre` | `frase` (lista de líneas) | `lema`, `proximo`, `dibujo` |

## Agregar un dibujo

Dibuja un componente SVG de 900 de ancho en `src/dibujos/`, añade su nombre, alto y descripción
a `catalogo.json` y enlázalo en `src/dibujos/index.tsx`. `npm run tipos` avisa si falta alguno.

## Audio

- **Narración**: voz neuronal [Piper](https://github.com/rhasspy/piper) `es_MX-claude-high`.
  Si cambias un texto de `voz`, vuelve a generar la narración: `comprobar` no detecta que un
  audio existente dice otra cosa. La duración de cada escena se ajusta sola.

  ```bash
  pip install piper-tts
  # modelo: https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-es_MX-claude-high.tar.bz2
  ```

- **Música**: pieza ambiental original generada por código (`scripts/musica.py`), sin derechos de
  terceros. Baja de volumen automáticamente mientras habla el narrador. Para Adviento, añade
  `adviento` al final del comando.

## Instalar y renderizar

Antes de renderizar, instala en el sistema las fuentes de `public/fonts`
(Cormorant Garamond e Inter; en Linux, conviértelas a TTF y cópialas a `~/.fonts`).
`npm run comprobar` y la narración necesitan ffmpeg.

```bash
npm install
npm run comprobar
npm run render -- Tema01 out/tema-01-en-el-principio.mp4
npm run render -- AdvientoB01 out/adviento-b-01-velad-vertical.mp4
```
