import type {NombreDibujo} from '../dibujos';

// Forma de los archivos src/temas/<id>/tema.json. `npm run comprobar` valida lo mismo.

export type Formato = 'horizontal' | 'vertical';
export type NombreAmbiente = 'creacion' | 'adviento';

type Comun = {
  id: string;
  /** Lo que dice el narrador (el texto en pantalla puede ser más corto). */
  voz?: string;
  /** Del cielo nocturno (0) al amanecer (1). Si falta, lo decide el ambiente. */
  calidez?: number;
  estrellas?: boolean;
};

export type Escena = Comun &
  (
    | {tipo: 'portada'; antetitulo: string; subtitulo?: string; dibujo?: NombreDibujo}
    | {tipo: 'lectura'; rotulo: string; ref: string; pantalla: string}
    | {tipo: 'dibujo'; rotulo: string; dibujo: NombreDibujo; pantalla: string; ref?: string}
    | {tipo: 'seccion'; numero: string; pantalla: string}
    | {tipo: 'cita'; rotulo: string; pantalla: string; fuente: string}
    | {tipo: 'comentario'; rotulo: string; pantalla: string}
    | {tipo: 'pregunta'; rotulo: string; pantalla: string}
    | {tipo: 'cierre'; frase: string[]; lema?: string; proximo?: string; dibujo?: NombreDibujo}
  );

export type Tipo = Escena['tipo'];
export type EscenaDe<T extends Tipo> = Extract<Escena, {tipo: T}>;

export type Tema = {
  id: string;
  titulo: string;
  /** Texto del pie de página. */
  pie: string;
  formato: Formato;
  ambiente: NombreAmbiente;
  escenas: Escena[];
};

/** Segundos de voz de cada escena (timing.json, lo genera scripts/narracion.py). */
export type Voces = Record<string, number>;
