import React from 'react';
import {Dawn, Gift, Journey, Lamp, OpenDoor, Potter, TornSky, Watches, Wreath} from './adviento';
import catalogo from './catalogo.json';
import {Firmament, Humans, Land, Light, Luminaries, Rest, SeaAndSky} from './creacion';

export type NombreDibujo = keyof typeof catalogo;

// Cada nombre de catalogo.json necesita aquí su componente (lo comprueba TypeScript).
const componentes: Record<NombreDibujo, React.FC> = {
  luz: Light,
  firmamento: Firmament,
  tierra: Land,
  lumbreras: Luminaries,
  'mar-y-cielo': SeaAndSky,
  'ser-humano': Humans,
  descanso: Rest,
  'corona-adviento': Wreath,
  viaje: Journey,
  lampara: Lamp,
  'cielo-rasgado': TornSky,
  alfarero: Potter,
  amanecer: Dawn,
  regalo: Gift,
  'puerta-abierta': OpenDoor,
  vigilias: Watches,
};

const ANCHO = 900;

/**
 * Un dibujo de la biblioteca, reducido solo si no cabe en `altoMaximo`.
 * Con `centrado`, uno más bajo ocupa igualmente todo ese alto.
 */
export const Dibujo: React.FC<{nombre: NombreDibujo; altoMaximo: number; centrado?: boolean}> = ({
  nombre,
  altoMaximo,
  centrado = false,
}) => {
  const Componente = componentes[nombre];
  const {alto} = catalogo[nombre];
  if (alto <= altoMaximo) {
    return centrado && alto < altoMaximo ? (
      <div style={{padding: `${(altoMaximo - alto) / 2}px 0`}}>
        <Componente />
      </div>
    ) : (
      <Componente />
    );
  }
  const escala = altoMaximo / alto;
  return (
    <div style={{width: ANCHO * escala, height: altoMaximo}}>
      <div style={{width: ANCHO, height: alto, transform: `scale(${escala})`, transformOrigin: '0 0'}}>
        <Componente />
      </div>
    </div>
  );
};
