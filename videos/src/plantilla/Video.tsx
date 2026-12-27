import React from 'react';
import {AbsoluteFill, Audio, Sequence, Series, staticFile} from 'remotion';
import {Cielo, ambientes} from './ambientes';
import {componentes} from './escenas';
import {lineaDeTiempo, volumenMusica} from './linea';
import {medidas} from './medidas';
import {colors} from './theme';
import type {Escena, Tema, Voces} from './tipos';
import {Footer} from './ui';

const VistaEscena: React.FC<{tema: Tema; escena: Escena}> = ({tema, escena}) => {
  const {formato, ambiente} = tema;
  const iguales = tema.escenas.filter((e) => e.tipo === escena.tipo);
  const calidez = escena.calidez ?? ambientes[ambiente].calidez(escena.tipo, iguales.indexOf(escena), iguales.length);
  const {pie} = medidas[formato];
  // TypeScript no puede relacionar el tipo de la escena con el de su componente.
  const Componente = componentes[escena.tipo] as React.FC<any>;
  return (
    <Componente
      e={escena}
      titulo={tema.titulo}
      formato={formato}
      cielo={<Cielo ambiente={ambiente} calidez={calidez} estrellas={escena.estrellas ?? escena.tipo !== 'pregunta'} />}
      pie={pie.en.includes(escena.tipo) && <Footer text={tema.pie} bottom={pie.bottom} />}
    />
  );
};

export type VideoProps = {tema: Tema; voces: Voces};

export const Video: React.FC<VideoProps> = ({tema, voces}) => {
  const linea = lineaDeTiempo(tema, voces);
  // Sin narración todavía, el tema se puede revisar en el estudio en silencio.
  const conAudio = linea.some((t) => t.voz > 0);
  return (
    <AbsoluteFill style={{background: colors.night}}>
      {conAudio && <Audio src={staticFile(`${tema.id}/musica.mp3`)} volume={volumenMusica(linea)} />}
      <Series>
        {linea.map((t) => (
          <Series.Sequence key={t.escena.id} durationInFrames={t.duracion}>
            <VistaEscena tema={tema} escena={t.escena} />
            {t.voz > 0 && (
              <Sequence from={t.espera} layout="none">
                <Audio src={staticFile(`${tema.id}/narracion/${t.escena.id}.mp3`)} />
              </Sequence>
            )}
          </Series.Sequence>
        ))}
      </Series>
    </AbsoluteFill>
  );
};
