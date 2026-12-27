import {interpolate} from 'remotion';
import tiempos from './tiempos.json';
import type {Escena, Tema, Voces} from './tipos';

export const FPS = 30;

export type Tramo = {escena: Escena; desde: number; duracion: number; espera: number; voz: number};

/** Cada escena dura lo que necesite su narración (y nunca menos que su duración base), en fotogramas. */
export const lineaDeTiempo = (tema: Tema, voces: Voces): Tramo[] => {
  let desde = 0;
  return tema.escenas.map((escena) => {
    const {base, espera, cola} = tiempos[tema.formato][escena.tipo];
    const voz = Math.ceil((voces[escena.id] ?? 0) * FPS);
    const duracion = Math.max(base, espera + voz + cola);
    const tramo = {escena, desde, duracion, espera, voz};
    desde += duracion;
    return tramo;
  });
};

export const duracionTotal = (linea: Tramo[]) => linea.reduce((a, t) => a + t.duracion, 0);

const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

/** Volumen de la música: baja mientras habla el narrador y se desvanece al final. */
export const volumenMusica = (linea: Tramo[]) => {
  const total = duracionTotal(linea);
  return (f: number) => {
    let voz = 0;
    for (const t of linea) {
      const a = t.desde + t.espera;
      const b = a + t.voz;
      voz = Math.max(voz, interpolate(f, [a - 12, a, b, b + 20], [0, 1, 1, 0], clamp));
    }
    const fundido = interpolate(f, [0, 45, total - 120, total], [0, 1, 1, 0], clamp);
    return (0.55 - 0.33 * voz) * fundido;
  };
};
