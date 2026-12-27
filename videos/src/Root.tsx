import {Composition} from 'remotion';
import {Video} from './plantilla/Video';
import {FPS, duracionTotal, lineaDeTiempo} from './plantilla/linea';
import {medidas} from './plantilla/medidas';
import {temas} from './temas';

/** tema01 → Tema01 */
const nombreComposicion = (id: string) => id[0].toUpperCase() + id.slice(1);

export const RemotionRoot: React.FC = () => (
  <>
    {temas.map(({tema, voces}) => (
      <Composition
        key={tema.id}
        id={nombreComposicion(tema.id)}
        component={Video}
        defaultProps={{tema, voces}}
        durationInFrames={duracionTotal(lineaDeTiempo(tema, voces))}
        fps={FPS}
        width={medidas[tema.formato].ancho}
        height={medidas[tema.formato].alto}
      />
    ))}
  </>
);
