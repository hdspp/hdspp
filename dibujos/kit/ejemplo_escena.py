"""Ejemplo: Jn 21,15 «¿Me amas?». Ejecuta:  python3 ejemplo_escena.py  ->  ejemplo_me_amas.svg
Después:  node render.js ejemplo_me_amas.svg ejemplo_me_amas.mp4 10"""
import os
from hspp_estilo import *

T = 10.0  # duración del bucle en segundos
W, H = 1080, 1920
P = PALETA

cuerpo = f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'
cuerpo += sol(880, 300) + nube(120, 520) + nube(300, 780, "cloud2") + pajaro()
cuerpo += f'<path d="M0,1050 Q300,980 600,1040 T1080,1010 L1080,1920 L0,1920Z" fill="{P["pasto"]}" {STROKE}/>'
cuerpo += f'<path d="M0,1400 Q300,1370 600,1410 T1080,1390 L1080,1920 L0,1920Z" fill="{P["arena"]}" {STROKE}/>'
# Jesús (habla) a la izquierda, Pedro (quieto) a la derecha
cuerpo += persona(300, 1560, 2.3, P["jesus"], aureola=True, habla=True)
cuerpo += persona(790, 1600, 2.0, P["pedro"], "P", pelo=True)
cuerpo += globo("g1", 80, 560, 560, 200, ["¿Me amas?"], 320, 1000, 70)
cuerpo += globo("g2", 470, 880, 560, 260, ["Señor, tú sabes", "que te amo"], 800, 1180, 52)
cuerpo += f'<text x="{W/2}" y="150" text-anchor="middle" font-family="{FONT_TEXTO}" font-weight="800" font-size="62" fill="#1a1a1a" stroke="#fff" stroke-width="8" paint-order="stroke">¿Me amas?  ·  Jn 21,15</text>'

css = css_dialogo(T, globos=[("g1", 1.0, 4.4), ("g2", 5.0, 9.0)], habla=[(1.4, 4.4)])
salida = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ejemplo_me_amas.svg")
open(salida, "w").write(svg(W, H, cuerpo, css, cielo_defs()))
print("Listo:", salida)
