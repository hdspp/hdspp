import type {VideoProps} from '../plantilla/Video';

type Contexto<T> = {(ruta: string): T; keys: () => string[]};
declare const require: {context: <T>(carpeta: string, subcarpetas: boolean, patron: RegExp) => Contexto<T>};

// Webpack reúne todas las carpetas de temas: crear una basta para que aparezca su video.
const contenidos = require.context<VideoProps['tema']>('./', true, /^\.\/[^/]+\/tema\.json$/);
const duraciones = require.context<VideoProps['voces']>('./', true, /^\.\/[^/]+\/timing\.json$/);

export const temas: VideoProps[] = contenidos.keys().map((ruta) => {
  const timing = ruta.replace('tema.json', 'timing.json');
  return {tema: contenidos(ruta), voces: duraciones.keys().includes(timing) ? duraciones(timing) : {}};
});
