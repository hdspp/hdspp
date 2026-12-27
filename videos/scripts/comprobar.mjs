// Revisa los temas antes de renderizar.
// Uso: npm run comprobar            (todos)
//      npm run comprobar -- tema01  (uno)
import {execFileSync} from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

const raiz = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const leer = (ruta) => JSON.parse(fs.readFileSync(path.join(raiz, ruta), 'utf8'));
const existe = (ruta) => fs.existsSync(path.join(raiz, ruta));

const FPS = 30;
const catalogo = leer('src/dibujos/catalogo.json');
const tiempos = leer('src/plantilla/tiempos.json');

// Campos de cada tipo de escena, igual que en src/plantilla/tipos.ts.
const TIPOS = {
  portada: {obligatorios: ['antetitulo'], opcionales: ['subtitulo', 'dibujo']},
  lectura: {obligatorios: ['rotulo', 'ref', 'pantalla'], opcionales: []},
  dibujo: {obligatorios: ['rotulo', 'dibujo', 'pantalla'], opcionales: ['ref']},
  seccion: {obligatorios: ['numero', 'pantalla'], opcionales: []},
  cita: {obligatorios: ['rotulo', 'pantalla', 'fuente'], opcionales: []},
  comentario: {obligatorios: ['rotulo', 'pantalla'], opcionales: []},
  pregunta: {obligatorios: ['rotulo', 'pantalla'], opcionales: []},
  cierre: {obligatorios: ['frase'], opcionales: ['lema', 'proximo', 'dibujo']},
};
const COMUNES = {id: 'string', tipo: 'string', voz: 'string', calidez: 'number', estrellas: 'boolean'};
const AMBIENTES = ['creacion', 'adviento'];

const segundosDeAudio = (ruta) =>
  Number(
    execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path.join(raiz, ruta)], {
      encoding: 'utf8',
    }),
  );

const revisar = (carpeta) => {
  const errores = [];
  const error = (texto) => errores.push(texto);
  let tema;
  try {
    tema = leer(`src/temas/${carpeta}/tema.json`);
  } catch (e) {
    return {errores: [`no se puede leer tema.json: ${e.message}`]};
  }

  if (tema.id !== carpeta) error(`el id «${tema.id}» debe ser igual al nombre de la carpeta`);
  if (!/^[a-zA-Z][a-zA-Z0-9-]*$/.test(carpeta)) error('el id solo puede llevar letras sin tilde, números y guiones');
  for (const campo of ['titulo', 'pie']) if (!tema[campo]) error(`falta «${campo}»`);
  if (!AMBIENTES.includes(tema.ambiente)) error(`ambiente desconocido: «${tema.ambiente}» (hay: ${AMBIENTES.join(', ')})`);
  if (!tiempos[tema.formato]) error(`formato desconocido: «${tema.formato}» (hay: ${Object.keys(tiempos).join(', ')})`);
  if (!Array.isArray(tema.escenas) || tema.escenas.length === 0) return {errores: [...errores, 'no hay escenas']};

  const voces = existe(`src/temas/${carpeta}/timing.json`) ? leer(`src/temas/${carpeta}/timing.json`) : {};
  const vistos = new Set();
  let fotogramas = 0;

  tema.escenas.forEach((e, i) => {
    const donde = `escena ${i + 1} («${e.id ?? 'sin id'}»)`;
    if (!e.id) error(`${donde}: falta «id»`);
    else if (!/^[a-zA-Z0-9-]+$/.test(e.id)) error(`${donde}: el id solo puede llevar letras sin tilde, números y guiones`);
    if (vistos.has(e.id)) error(`${donde}: id repetido`);
    vistos.add(e.id);

    const tipo = Object.hasOwn(TIPOS, e.tipo) ? TIPOS[e.tipo] : undefined;
    if (!tipo) {
      error(`${donde}: tipo desconocido «${e.tipo}» (hay: ${Object.keys(TIPOS).join(', ')})`);
      return;
    }
    for (const campo of tipo.obligatorios) if (!e[campo]?.length) error(`${donde}: falta «${campo}»`);
    for (const [campo, valor] of Object.entries(e)) {
      if (COMUNES[campo]) {
        if (typeof valor !== COMUNES[campo]) error(`${donde}: «${campo}» debe ser ${COMUNES[campo]}`);
      } else if (![...tipo.obligatorios, ...tipo.opcionales].includes(campo)) {
        error(`${donde}: «${campo}» no se usa en una escena de tipo «${e.tipo}»`);
      } else if (campo === 'frase' ? !Array.isArray(valor) : typeof valor !== 'string') {
        error(`${donde}: «${campo}» debe ser ${campo === 'frase' ? 'una lista de líneas' : 'un texto'}`);
      }
    }
    if (typeof e.calidez === 'number' && (e.calidez < 0 || e.calidez > 1)) error(`${donde}: «calidez» va de 0 a 1`);
    if (e.dibujo && !Object.hasOwn(catalogo, e.dibujo)) error(`${donde}: no existe el dibujo «${e.dibujo}» (ver src/dibujos/catalogo.json)`);

    const mp3 = `public/${carpeta}/narracion/${e.id}.mp3`;
    if (e.voz) {
      if (!voces[e.id]) error(`${donde}: falta su duración en timing.json (genera la narración)`);
      if (!existe(mp3)) error(`${donde}: falta el audio ${mp3}`);
    } else if (voces[e.id]) error(`${donde}: tiene duración en timing.json pero no tiene «voz»`);

    const t = tiempos[tema.formato]?.[e.tipo];
    if (t) fotogramas += Math.max(t.base, t.espera + Math.ceil((voces[e.id] ?? 0) * FPS) + t.cola);
  });
  for (const id of Object.keys(voces)) if (!vistos.has(id)) error(`timing.json tiene «${id}», que no es ninguna escena`);

  const segundos = fotogramas / FPS;
  const enteros = Math.round(segundos);
  const musica = `public/${carpeta}/musica.mp3`;
  if (!existe(musica)) error(`falta la música ${musica} (el video dura ${Math.ceil(segundos)} s)`);
  else if (segundosDeAudio(musica) < segundos)
    error(`la música dura ${Math.floor(segundosDeAudio(musica))} s y el video ${Math.ceil(segundos)} s: genérala más larga`);

  return {errores, resumen: `${tema.escenas.length} escenas, ${fotogramas} fotogramas, ${Math.floor(enteros / 60)}:${String(enteros % 60).padStart(2, '0')}`};
};

const pedidos = process.argv.slice(2);
const carpetas = pedidos.length
  ? pedidos
  : fs.readdirSync(path.join(raiz, 'src/temas'), {withFileTypes: true}).filter((d) => d.isDirectory()).map((d) => d.name);

let fallos = 0;
for (const carpeta of carpetas) {
  const {errores, resumen} = revisar(carpeta);
  fallos += errores.length;
  console.log(errores.length ? `✗ ${carpeta}` : `✓ ${carpeta}: ${resumen}`);
  for (const e of errores) console.log(`  - ${e}`);
}
process.exit(fallos ? 1 : 0);
