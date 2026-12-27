import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame} from 'remotion';
import {Dibujo} from '../dibujos';
import {medidas} from './medidas';
import {colors, sans, serif} from './theme';
import tiempos from './tiempos.json';
import type {EscenaDe, Formato, Tipo} from './tipos';
import {FadeUp, GoldRule, Kicker, Reveal, SceneFade} from './ui';

/** `cielo` y `pie` ya vienen resueltos según el ambiente y el formato del tema. */
type Props<T extends Tipo> = {
  e: EscenaDe<T>;
  titulo: string;
  formato: Formato;
  cielo: React.ReactNode;
  pie: React.ReactNode;
};

/** Contenido centrado o, si se da `arriba`, colgado a esa distancia del borde superior. */
const Bloque: React.FC<{formato: Formato; arriba?: number; style?: React.CSSProperties; children: React.ReactNode}> = ({
  formato,
  arriba,
  style,
  children,
}) => (
  <AbsoluteFill
    style={{
      alignItems: 'center',
      ...(arriba === undefined
        ? {justifyContent: 'center', padding: medidas[formato].margen}
        : {padding: medidas[formato].margen, paddingTop: arriba}),
      ...style,
    }}
  >
    {children}
  </AbsoluteFill>
);

const estiloTexto = (formato: Formato, tamano: number): React.CSSProperties => ({
  fontFamily: serif,
  fontSize: tamano,
  lineHeight: medidas[formato].interlineado,
  color: colors.ivory,
  textAlign: 'center',
  maxWidth: medidas[formato].anchoTexto,
});

const Portada: React.FC<Props<'portada'>> = ({e, titulo, formato, cielo, pie}) => {
  const f = useCurrentFrame();
  const m = medidas[formato].portada;
  const zoom = m.zoom ? interpolate(f, [0, tiempos[formato].portada.base], [1.04, 1]) : undefined;
  return (
    <SceneFade fadeIn={m.fundido}>
      {cielo}
      <Bloque formato={formato} arriba={m.arriba} style={zoom ? {transform: `scale(${zoom})`} : undefined}>
        <Kicker>{e.antetitulo}</Kicker>
        <GoldRule delay={m.regla} />
        <Reveal
          text={titulo}
          delay={m.espera}
          perWord={m.ritmo}
          style={{fontFamily: serif, fontSize: m.titulo(titulo), fontWeight: 500, color: colors.ivory, textAlign: 'center'}}
        />
        {e.subtitulo && (
          <FadeUp delay={m.subtitulo.espera}>
            <div
              style={{
                fontFamily: serif,
                fontStyle: 'italic',
                fontSize: m.subtitulo.tamano,
                color: colors.muted,
                marginTop: m.subtitulo.separacion,
                textAlign: 'center',
              }}
            >
              {e.subtitulo}
            </div>
          </FadeUp>
        )}
        {e.dibujo && (
          <div style={{marginTop: m.dibujo.separacion}}>
            <Dibujo nombre={e.dibujo} altoMaximo={m.dibujo.alto} />
          </div>
        )}
      </Bloque>
      {pie}
    </SceneFade>
  );
};

const Lectura: React.FC<Props<'lectura'>> = ({e, formato, cielo, pie}) => {
  const m = medidas[formato].lectura;
  return (
    <SceneFade>
      {cielo}
      <Bloque formato={formato}>
        <Kicker>{e.rotulo}</Kicker>
        <FadeUp delay={10}>
          <div style={{fontFamily: serif, fontSize: m.ref, color: colors.gold, marginTop: 24}}>{e.ref}</div>
        </FadeUp>
        <GoldRule delay={20} />
        <Reveal
          delay={m.espera}
          perWord={m.ritmo}
          style={{...estiloTexto(formato, m.tamano), fontStyle: 'italic'}}
          text={e.pantalla}
        />
      </Bloque>
      {pie}
    </SceneFade>
  );
};

const ConDibujo: React.FC<Props<'dibujo'>> = ({e, formato, cielo, pie}) => {
  const m = medidas[formato].dibujo;
  return (
    <SceneFade fadeIn={14} fadeOut={14}>
      {cielo}
      <AbsoluteFill style={{alignItems: 'center', paddingTop: m.arriba}}>
        <Kicker>{e.rotulo}</Kicker>
        <div style={{marginTop: m.separacionDibujo}}>
          <Dibujo nombre={e.dibujo} altoMaximo={m.altoDibujo} centrado />
        </div>
        <Reveal
          delay={m.espera}
          perWord={m.ritmo}
          style={{...estiloTexto(formato, m.tamano), maxWidth: m.anchoTexto, marginTop: m.separacionTexto}}
          text={e.pantalla}
        />
        {e.ref && (
          <FadeUp delay={70}>
            <div
              style={{
                fontFamily: sans,
                fontSize: m.ref.tamano,
                color: colors.gold,
                letterSpacing: m.ref.espaciado,
                marginTop: m.ref.separacion,
              }}
            >
              {e.ref}
            </div>
          </FadeUp>
        )}
      </AbsoluteFill>
      {pie}
    </SceneFade>
  );
};

const Seccion: React.FC<Props<'seccion'>> = ({e, formato, cielo, pie}) => {
  const m = medidas[formato].seccion;
  return (
    <SceneFade fadeIn={15} fadeOut={15}>
      {cielo}
      <Bloque formato={formato}>
        <FadeUp>
          <div style={{fontFamily: serif, fontSize: m.numero, color: colors.gold, lineHeight: 1}}>{e.numero}</div>
        </FadeUp>
        <GoldRule delay={10} />
        <Reveal
          text={e.pantalla}
          delay={15}
          perWord={4}
          style={{fontFamily: serif, fontSize: m.titulo, color: colors.ivory, textAlign: 'center'}}
        />
      </Bloque>
      {pie}
    </SceneFade>
  );
};

const Cita: React.FC<Props<'cita'>> = ({e, formato, cielo, pie}) => {
  const m = medidas[formato].cita;
  return (
    <SceneFade fadeIn={15} fadeOut={15}>
      {cielo}
      <Bloque formato={formato}>
        <Kicker>{e.rotulo}</Kicker>
        <GoldRule delay={8} width={120} />
        <div style={{fontFamily: serif, fontSize: 160, color: colors.gold, lineHeight: 0.5, height: 60, opacity: 0.5}}>“</div>
        <Reveal delay={m.espera} perWord={m.ritmo} text={e.pantalla} style={estiloTexto(formato, m.tamano)} />
        <FadeUp delay={60}>
          <div
            style={{
              fontFamily: sans,
              fontSize: m.fuente,
              color: colors.gold,
              marginTop: 40,
              letterSpacing: 2,
              textAlign: 'center',
            }}
          >
            — {e.fuente}
          </div>
        </FadeUp>
      </Bloque>
      {pie}
    </SceneFade>
  );
};

const Comentario: React.FC<Props<'comentario'>> = ({e, formato, cielo, pie}) => {
  const m = medidas[formato].comentario;
  return (
    <SceneFade fadeIn={15} fadeOut={15}>
      {cielo}
      <Bloque formato={formato}>
        <Kicker>{e.rotulo}</Kicker>
        <GoldRule delay={8} width={120} />
        <Reveal delay={m.espera} perWord={m.ritmo} text={e.pantalla} style={estiloTexto(formato, m.tamano)} />
      </Bloque>
      {pie}
    </SceneFade>
  );
};

const Pregunta: React.FC<Props<'pregunta'>> = ({e, formato, cielo, pie}) => {
  const f = useCurrentFrame();
  const m = medidas[formato].pregunta;
  const brillo = interpolate(f, [0, m.brillo.fin], [0.2, m.brillo.maximo], {extrapolateRight: 'clamp'}) * m.brillo.fuerza;
  return (
    <SceneFade fadeIn={20} fadeOut={20}>
      {cielo}
      <AbsoluteFill
        style={{
          background: `radial-gradient(circle at ${m.brillo.centro}, rgba(232,199,122,${brillo}) 0%, transparent ${m.brillo.radio})`,
        }}
      />
      <Bloque formato={formato}>
        <Kicker>{e.rotulo}</Kicker>
        <GoldRule delay={10} />
        <Reveal
          delay={m.espera}
          perWord={m.ritmo}
          text={e.pantalla}
          style={{...estiloTexto(formato, m.tamano), fontStyle: 'italic', maxWidth: m.anchoTexto}}
        />
      </Bloque>
      {pie}
    </SceneFade>
  );
};

const Cierre: React.FC<Props<'cierre'>> = ({e, formato, cielo, pie}) => {
  const m = medidas[formato].cierre;
  const frase = m.frase(e.frase);
  const letraLema = m.lema.letra(e.lema ?? '');
  return (
    <SceneFade fadeIn={20} fadeOut={40}>
      {cielo}
      <Bloque formato={formato} arriba={m.arriba}>
        <FadeUp>
          {e.frase.map((linea) => (
            <div
              key={linea}
              style={{
                fontFamily: serif,
                fontSize: frase.tamano,
                fontStyle: frase.cursiva ? 'italic' : undefined,
                color: colors.ivory,
                textAlign: 'center',
              }}
            >
              {linea}
            </div>
          ))}
        </FadeUp>
        {m.regla && <GoldRule delay={20} />}
        {e.lema && (
          <FadeUp delay={m.lema.espera}>
            <div
              style={{
                fontFamily: sans,
                fontSize: letraLema.tamano,
                letterSpacing: letraLema.espaciado,
                color: colors.gold,
                textTransform: 'uppercase',
                marginTop: m.lema.separacion,
                textAlign: 'center',
              }}
            >
              {e.lema}
            </div>
          </FadeUp>
        )}
        {e.proximo && (
          <FadeUp delay={45}>
            <div
              style={{
                fontFamily: sans,
                fontSize: m.proximo,
                letterSpacing: 4,
                color: colors.muted,
                marginTop: 18,
                textTransform: 'uppercase',
                textAlign: 'center',
              }}
            >
              {e.proximo}
            </div>
          </FadeUp>
        )}
        {e.dibujo && (
          <div style={{marginTop: m.dibujo.separacion}}>
            <Dibujo nombre={e.dibujo} altoMaximo={m.dibujo.alto} />
          </div>
        )}
      </Bloque>
      {pie}
    </SceneFade>
  );
};

export const componentes: {[T in Tipo]: React.FC<Props<T>>} = {
  portada: Portada,
  lectura: Lectura,
  dibujo: ConDibujo,
  seccion: Seccion,
  cita: Cita,
  comentario: Comentario,
  pregunta: Pregunta,
  cierre: Cierre,
};
