import React from 'react';
import {AbsoluteFill} from 'remotion';
import type {NombreAmbiente, Tipo} from './tipos';
import {Sky} from './ui';

type Ambiente = {
  /** Calidez del cielo en la escena `i` de las `n` que hay de ese tipo. */
  calidez: (tipo: Tipo, i: number, n: number) => number;
  /** Capa de color sobre el cielo. */
  tinte?: string;
};

export const ambientes: Record<NombreAmbiente, Ambiente> = {
  creacion: {
    calidez: (tipo, i, n) => {
      switch (tipo) {
        case 'dibujo':
          // El cielo se va aclarando de un dibujo al siguiente.
          return (n > 1 ? i / (n - 1) : 0) * 0.85;
        case 'seccion':
          return 0.25;
        case 'cita':
          return 0.3;
        case 'comentario':
          return Math.min(0.45 + i * 0.1, 0.85);
        case 'pregunta':
          return 0.85;
        default:
          return 0;
      }
    },
  },
  adviento: {
    calidez: (tipo) => {
      switch (tipo) {
        case 'portada':
        case 'cierre':
          return 0.05;
        case 'pregunta':
          return 0.3;
        default:
          return 0.15;
      }
    },
    tinte: 'linear-gradient(180deg, rgba(76,40,120,0.35) 0%, rgba(40,20,70,0.1) 55%, rgba(90,50,140,0.35) 100%)',
  },
};

export const Cielo: React.FC<{ambiente: NombreAmbiente; calidez: number; estrellas: boolean}> = ({
  ambiente,
  calidez,
  estrellas,
}) => {
  const {tinte} = ambientes[ambiente];
  return (
    <>
      <Sky warmth={calidez} stars={estrellas} />
      {tinte && <AbsoluteFill style={{background: tinte}} />}
    </>
  );
};
