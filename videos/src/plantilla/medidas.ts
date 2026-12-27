import type {Formato, Tipo} from './tipos';

/** Aparición de un texto: fotograma en que empieza y ritmo por palabra. */
type Texto = {tamano: number; espera: number; ritmo: number};

type Medidas = {
  ancho: number;
  alto: number;
  margen: string;
  interlineado: number;
  anchoTexto: number;
  pie: {bottom: number; en: Tipo[]};
  portada: {
    /** Sin valor, el contenido se centra en la pantalla. */
    arriba?: number;
    fundido: number;
    zoom: boolean;
    regla: number;
    /** Tamaño según el largo del título. */
    titulo: (texto: string) => number;
    espera: number;
    ritmo: number;
    subtitulo: {tamano: number; espera: number; separacion: number};
    dibujo: {alto: number; separacion: number};
  };
  lectura: Texto & {ref: number};
  dibujo: Texto & {
    arriba: number;
    altoDibujo: number;
    separacionDibujo: number;
    anchoTexto: number;
    separacionTexto: number;
    ref: {tamano: number; espaciado: number; separacion: number};
  };
  seccion: {numero: number; titulo: number};
  cita: Texto & {fuente: number};
  comentario: Texto;
  pregunta: Texto & {anchoTexto: number; brillo: {fin: number; maximo: number; fuerza: number; centro: string; radio: string}};
  cierre: {
    arriba?: number;
    regla: boolean;
    frase: (lineas: string[]) => {tamano: number; cursiva: boolean};
    lema: {letra: (texto: string) => {tamano: number; espaciado: number}; espera: number; separacion: number};
    proximo: number;
    dibujo: {alto: number; separacion: number};
  };
};

export const medidas: Record<Formato, Medidas> = {
  horizontal: {
    ancho: 1920,
    alto: 1080,
    margen: '0 160px',
    interlineado: 1.3,
    anchoTexto: 1500,
    pie: {bottom: 44, en: ['lectura', 'dibujo', 'cita', 'comentario']},
    portada: {
      fundido: 25,
      zoom: true,
      regla: 10,
      titulo: (t) => (t.length <= 24 ? 150 : 110),
      espera: 20,
      ritmo: 6,
      subtitulo: {tamano: 44, espera: 60, separacion: 20},
      dibujo: {alto: 380, separacion: 30},
    },
    lectura: {tamano: 58, espera: 40, ritmo: 3.2, ref: 52},
    dibujo: {
      tamano: 54,
      espera: 35,
      ritmo: 2.4,
      arriba: 70,
      altoDibujo: 420,
      separacionDibujo: 20,
      anchoTexto: 1450,
      separacionTexto: 30,
      ref: {tamano: 24, espaciado: 3, separacion: 22},
    },
    seccion: {numero: 120, titulo: 84},
    cita: {tamano: 60, espera: 18, ritmo: 2.6, fuente: 28},
    comentario: {tamano: 68, espera: 15, ritmo: 2.6},
    pregunta: {
      tamano: 82,
      espera: 25,
      ritmo: 5,
      anchoTexto: 1400,
      brillo: {fin: 330, maximo: 0.75, fuerza: 0.35, centro: '50% 55%', radio: '55%'},
    },
    cierre: {
      regla: true,
      frase: () => ({tamano: 64, cursiva: false}),
      lema: {letra: () => ({tamano: 26, espaciado: 6}), espera: 30, separacion: 0},
      proximo: 22,
      dibujo: {alto: 380, separacion: 30},
    },
  },
  vertical: {
    ancho: 1080,
    alto: 1920,
    margen: '0 70px',
    interlineado: 1.25,
    anchoTexto: 940,
    pie: {bottom: 150, en: ['lectura', 'dibujo', 'cita', 'comentario', 'pregunta', 'cierre']},
    portada: {
      arriba: 260,
      fundido: 20,
      zoom: false,
      regla: 8,
      titulo: (t) => (t.length <= 9 ? 190 : 120),
      espera: 15,
      ritmo: 1,
      subtitulo: {tamano: 50, espera: 40, separacion: 10},
      dibujo: {alto: 760, separacion: 60},
    },
    lectura: {tamano: 66, espera: 40, ritmo: 3.2, ref: 58},
    dibujo: {
      tamano: 70,
      espera: 30,
      ritmo: 3,
      arriba: 200,
      altoDibujo: 760,
      separacionDibujo: 40,
      anchoTexto: 940,
      separacionTexto: 50,
      ref: {tamano: 32, espaciado: 2, separacion: 30},
    },
    seccion: {numero: 150, titulo: 88},
    cita: {tamano: 68, espera: 18, ritmo: 2.6, fuente: 32},
    comentario: {tamano: 74, espera: 15, ritmo: 2.6},
    pregunta: {
      tamano: 84,
      espera: 25,
      ritmo: 4,
      anchoTexto: 940,
      brillo: {fin: 200, maximo: 0.7, fuerza: 0.3, centro: '50% 50%', radio: '60%'},
    },
    cierre: {
      arriba: 300,
      regla: false,
      // Una frase muy corta («Maran atha») se muestra en grande.
      frase: (l) => (l.length === 1 && l[0].length <= 12 ? {tamano: 150, cursiva: true} : {tamano: 72, cursiva: false}),
      lema: {
        letra: (t) => (t.length <= 24 ? {tamano: 34, espaciado: 8} : {tamano: 26, espaciado: 4}),
        espera: 15,
        separacion: 10,
      },
      proximo: 26,
      dibujo: {alto: 760, separacion: 80},
    },
  },
};
