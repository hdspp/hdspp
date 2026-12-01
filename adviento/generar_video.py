"""Genera adviento/I_domingo_adviento.html (video vertical 1080x1920 animado con CSS/SMIL).
Después:  node render_html.js I_domingo_adviento.html I_domingo_adviento.mp4 <segundos>
Usa el kit de dibujos (../dibujos/kit/hspp_estilo.py). El texto sale de I_domingo_adviento_ficha.md (copiado aquí)."""
import sys, os, math, random, html as H
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "dibujos", "kit"))
from hspp_estilo import *

random.seed(7)
P = PALETA
W, SH = 1080, 1920          # ancho y alto del área de escena (la tarjeta de texto va debajo)
GROUND = 1130
words = lambda s: len(s.replace("\n", " ").split())

# ------------------------------------------------------------------ texto
LECTURA = [
 ["Tú, Señor, eres nuestro padre,", "tu nombre desde siempre es «nuestro Libertador»."],
 ["¿Por qué nos extravías, Señor, de tus caminos,", "y endureces nuestro corazón para que no te tema?"],
 ["Vuélvete, por amor a tus siervos", "y a las tribus de tu heredad."],
 ["¡Ojalá rasgases el cielo y descendieses!", "En tu presencia se estremecerían las montañas."],
 ["«Descendiste, y las montañas se estremecieron»."],
 ["Jamás se oyó ni se escuchó,", "ni ojo vio un Dios, fuera de ti,", "que hiciera tanto por quien espera en él."],
 ["Sales al encuentro", "de quien practica con alegría la justicia", "y, andando en tus caminos, se acuerda de ti."],
 ["He aquí que tú estabas airado", "y nosotros hemos pecado."],
 ["Pero en los caminos de antiguo", "seremos salvados."],
 ["Todos éramos impuros,", "nuestra justicia era un vestido manchado;", "todos nos marchitábamos como hojas,", "nuestras culpas nos arrebataban como el viento."],
 ["Nadie invocaba tu nombre,", "nadie salía del letargo para adherirse a ti;", "pues nos ocultabas tu rostro", "y nos entregabas al poder de nuestra culpa."],
 ["Y, sin embargo, Señor, tú eres nuestro padre,", "nosotros la arcilla y tú nuestro alfarero:", "todos somos obra de tu mano."],
]
JUD = [
 ("Una escena del Talmud: Abraham, Isaac y Jacob no pueden salvar al pueblo por sí solos. Entonces Israel levanta los ojos a Dios y dice: «Tú eres nuestro Padre» (Is 63,16).",
  "Talmud de Babilonia, Shabbat 89b · cita por verificar"),
 ("El rabino Yojanán enseña que los profetas hablaron solo de los días del Mesías. Lo que Dios prepara para el mundo futuro, ningún ojo lo ha visto, fuera de él (Is 64,3).",
  "Talmud de Babilonia, Sanhedrín 99a · cita por verificar"),
 ("En la noche de Pascua, cada judío debe verse como si él mismo hubiera salido de Egipto. Isaías reza igual: recuerda «los caminos de antiguo» y pide que Dios vuelva a descender.",
  "Mishná, Pesajim 10,5"),
]
PAD = [
 ("Cristo viene dos veces. La primera, humilde, en el pesebre; la segunda, gloriosa, con los ángeles. El Adviento mira a las dos: agradece la que ya fue y vela por la que viene.",
  "San Cirilo de Jerusalén, Catequesis 15, 1-3 · por verificar"),
 ("San Agustín reza: «Da lo que mandas y manda lo que quieras». Lo que Dios pide, él mismo lo concede. Por eso Isaías termina con una confesión: somos arcilla, y él es el alfarero.",
  "San Agustín, Confesiones X, 29 · por confirmar"),
 ("En Adviento la Iglesia hace presente la espera del Mesías: nos unimos a la larga preparación de su primera venida y renovamos el deseo de la segunda.",
  "Catecismo de la Iglesia Católica, 524 · por verificar"),
 ("El papa Francisco recuerda esa oración de san Agustín para decir que la santidad no se conquista con las propias fuerzas: es un don que se recibe.",
  "Francisco, Gaudete et exsultate, 49 · por verificar"),
]
COM = [
 "Isaías habla en nombre de un pueblo que volvió del exilio y encontró ruinas. Reza con las manos vacías: «¡Ojalá rasgases el cielo y descendieses!». No pide que Dios arregle su plan. Pide que venga él.",
 "Así empieza el Adviento: con un grito de espera. No es una cuenta regresiva hacia la Navidad. Es aprender a esperar a Alguien que ya vino y que vendrá.",
 "La lectura es honesta: «nadie salía del letargo». Ese letargo es el sueño del que habla Jesús: «no sea que venga inesperadamente y os encuentre dormidos» (Mc 13,36). Velar no es hacer más cosas. Es no dormirse en la espera.",
 "Y, sin embargo, la oración no termina en la culpa: «tú eres nuestro padre, nosotros la arcilla y tú nuestro alfarero». Pablo lo dice así: estáis salvados por gracia, y eso no viene de vosotros, es don de Dios (Ef 2,8-9).",
 "Cada uno recibió su tarea (Mc 13,34). Velar es ser fiel en lo de todos los días, con la mirada puesta en el Reino y sin instalarse del todo en este mundo.",
]
PREGUNTA = "¿Qué dices que «ya no tiene arreglo», pero sigue en manos del Alfarero?"

# ------------------------------------------------------------------ línea de tiempo
shows = {}                      # id -> (a, b)
def show(i, a, b): shows[i] = (round(a, 2), round(b, 2))
cards = []                      # html de tarjetas
bars = []
def card(i, a, b, inner, cls=""):
    show(i, a, b); cards.append(f'<div id="{i}" class="w card {cls}">{inner}</div>')
def bar(i, a, b, txt):
    show(i, a, b); bars.append(f'<div id="{i}" class="w bar">{txt}</div>')

t = 0.0
T_INTRO = 7.0
show("sc_intro", 0, T_INTRO)
t = T_INTRO

# --- 1. lectura
t1 = t; T_TIT = 4.0
card("tit1", t, t + T_TIT, '<div class="big">1. Lectura bíblica</div><div class="sub">Is 63,16c-17.19c; 64,2b-7</div><div class="sub2">¡Ojalá rasgases el cielo y descendieses!</div>', "center")
t += T_TIT
lect_start = t
tp = []                         # (a,b) de cada párrafo
for i, p in enumerate(LECTURA):
    d = 1.8 + words(" ".join(p)) / 2.8
    card(f"lec{i}", t, t + d, "<br>".join(H.escape(x) for x in p), "poema")
    tp.append((t, t + d)); t += d + 0.35
lect_end = t
show("sc_lect", t1, lect_end); bar("bar1", t1 + T_TIT, lect_end, "1 · Lectura bíblica")
# --- 2. tradición judía
t2 = t
card("tit2", t, t + 3.0, '<div class="big">2. De la tradición judía</div>', "center"); t += 3.0
tj = []
for i, (x, tag) in enumerate(JUD):
    d = 2.4 + words(x) / 3.0
    card(f"jud{i}", t, t + d, f'<div class="tx">{H.escape(x)}</div><div class="tag">{H.escape(tag)}</div>')
    tj.append((t, t + d)); t += d + 0.4
show("sc_jud", t2, t); bar("bar2", t2 + 3.0, t, "2 · De la tradición judía")
# --- 3. Padres y Magisterio
t3 = t
card("tit3", t, t + 3.0, '<div class="big">3. Padres de la Iglesia y Magisterio</div>', "center"); t += 3.0
tpd = []
for i, (x, tag) in enumerate(PAD):
    d = 2.4 + words(x) / 3.0
    card(f"pad{i}", t, t + d, f'<div class="tx">{H.escape(x)}</div><div class="tag">{H.escape(tag)}</div>')
    tpd.append((t, t + d)); t += d + 0.4
show("sc_pad", t3, t); bar("bar3", t3 + 3.0, t, "3 · Padres de la Iglesia y Magisterio")
# --- 4. comentario
t4 = t
card("tit4", t, t + 3.0, '<div class="big">4. Comentario e interpretación</div>', "center"); t += 3.0
tc = []
for i, x in enumerate(COM):
    d = 2.4 + words(x) / 3.0
    card(f"com{i}", t, t + d, f'<div class="tx">{H.escape(x)}</div>')
    tc.append((t, t + d)); t += d + 0.4
t += 0.4
tq = (t, t + 10.0)
card("preg", tq[0], tq[1], f'<div class="q">{H.escape(PREGUNTA)}</div>', "center pregunta")
t = tq[1]
show("sc_com", t4, t); bar("bar4", t4 + 3.0, t, "4 · Comentario e interpretación")
# --- cierre
OUT0 = t + 0.4; TOTAL = OUT0 + 5.0
show("sc_outro", OUT0, TOTAL)
card("outro", OUT0 + 0.5, TOTAL, '<div class="big">¡Que esta espera te encuentre despierto!</div><div class="sub2">Primera semana de Adviento</div>', "center")
TOTAL = round(TOTAL + 0.3, 1)

# ------------------------------------------------------------------ dibujos
S = STROKE
def stars(n, seed=1):
    r = random.Random(seed); o = ""
    for _ in range(n):
        x, y, s = r.randint(20, W - 20), r.randint(20, 700), r.choice([2, 3, 4])
        o += f'<circle class="star" style="animation-delay:{r.random()*3:.2f}s" cx="{x}" cy="{y}" r="{s}" fill="#fff"/>'
    return o

def llama(x, y):
    return (f'<g transform="translate({x},{y})"><circle class="glow" r="46" fill="#ffd84a" opacity=".35"/>'
            f'<path class="fl2" d="M0,-36 Q16,-12 0,6 Q-16,-12 0,-36Z" fill="#ff9f1c" stroke="#c1121f" stroke-width="3"/></g>')

def corona(cx, cy, encendidas=1):
    o = f'<ellipse cx="{cx}" cy="{cy+95}" rx="330" ry="110" fill="none" stroke="#1b5e20" stroke-width="44"/>'
    o += f'<ellipse cx="{cx}" cy="{cy+95}" rx="330" ry="110" fill="none" stroke="#2e7d32" stroke-width="30"/>'
    for k in range(14):
        a = k / 14 * 2 * math.pi
        o += f'<circle cx="{cx+330*math.cos(a)}" cy="{cy+95+110*math.sin(a)}" r="9" fill="#c1121f"/>'
    pos = [(cx - 230, cy + 120), (cx - 85, cy + 40), (cx + 85, cy + 40), (cx + 230, cy + 120)]
    cols = ["#7b3fa0", "#7b3fa0", "#e58fb4", "#7b3fa0"]
    for i, (x, y) in enumerate(pos):
        o += f'<rect x="{x-20}" y="{y-150}" width="40" height="150" rx="6" fill="{cols[i]}" {S}/>'
        if i < encendidas: o += llama(x, y - 185)
    return o

def vasija(x, y, cls="clay"):
    return (f'<g transform="translate({x},{y})"><rect x="-120" y="40" width="240" height="30" rx="12" fill="#8a5a2b" {S}/>'
            f'<ellipse cx="0" cy="40" rx="120" ry="18" fill="#a9743d" {S}/>'
            f'<g class="{cls}"><path d="M-70,30 Q-110,-60 -50,-110 L-30,-150 L30,-150 L50,-110 Q110,-60 70,30 Z" fill="#b5651d" {S}/>'
            f'<path d="M-45,-60 Q0,-40 45,-60" fill="none" stroke="#8a4b12" stroke-width="5"/></g>'
            f'<g class="spin"><line x1="-90" y1="52" x2="-40" y2="52" {S}/><line x1="40" y1="52" x2="90" y2="52" {S}/></g></g>')

def casa(x, y, w=520, h=330):
    return (f'<g transform="translate({x},{y})"><rect x="0" y="0" width="{w}" height="{h}" fill="#d9c3a0" {S}/>'
            f'<path d="M-30,0 L{w/2},-130 L{w+30},0Z" fill="#a4452c" {S}/>'
            f'<rect x="{w*0.12}" y="{h*0.25}" width="90" height="100" fill="#ffd166" {S}/><line x1="{w*0.12+45}" y1="{h*0.25}" x2="{w*0.12+45}" y2="{h*0.25+100}" {S}/><line x1="{w*0.12}" y1="{h*0.25+50}" x2="{w*0.12+90}" y2="{h*0.25+50}" {S}/>'
            f'<rect x="{w*0.6}" y="{h*0.3}" width="120" height="{h*0.7}" rx="55" fill="#7a4a24" {S}/></g>')

def g(i, inner):  # grupo con ventana de visibilidad
    return f'<g id="{i}" class="w">{inner}</g>'

def svgscene(i, inner, defs=""):
    return (f'<svg id="{i}" class="w scene" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {SH}" width="{W}" height="{SH}">'
            f'<defs>{defs}<linearGradient id="nocheG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1030"/><stop offset="1" stop-color="#2d2a72"/></linearGradient>'
            f'<linearGradient id="moradoG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1745"/><stop offset="1" stop-color="#6a3d9a"/></linearGradient>'
            f'<linearGradient id="atardG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd9a0"/><stop offset="1" stop-color="#f4a259"/></linearGradient>'
            f'<linearGradient id="diaG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfe3ff"/><stop offset="1" stop-color="#fff4d6"/></linearGradient>'
            f'<linearGradient id="albaG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb085"/><stop offset="1" stop-color="#ffe29a"/></linearGradient>'
            f'<radialGradient id="luzG"><stop offset="0" stop-color="#fff6c8"/><stop offset=".5" stop-color="#ffd84a" stop-opacity=".7"/><stop offset="1" stop-color="#ffd84a" stop-opacity="0"/></radialGradient></defs>'
            f'{inner}</svg>')

def rayos(cx, cy, r1, r2, n=14, col="#fff3b0"):
    o = ""
    for k in range(n):
        a = k / n * 2 * math.pi
        o += f'<line x1="{cx+r1*math.cos(a)}" y1="{cy+r1*math.sin(a)}" x2="{cx+r2*math.cos(a)}" y2="{cy+r2*math.sin(a)}" stroke="{col}" stroke-width="10" stroke-linecap="round"/>'
    return f'<g class="giro" style="transform-origin:{cx}px {cy}px">{o}</g>'

def pueblo(x, y=GROUND, s=1.5, col="#a89f91", **kw):
    return persona(x, y, s, col, **kw)

scenes = []
# ---- intro / outro
def escena_intro(i, titulo, sub):
    o = f'<rect width="{W}" height="{SH}" fill="url(#moradoG)"/>' + stars(40, 3)
    o += f'<text x="{W/2}" y="210" text-anchor="middle" font-family="{FONT_TEXTO}" font-weight="800" font-size="76" fill="#fff" stroke="#1a1a1a" stroke-width="2">{titulo}</text>'
    o += f'<text x="{W/2}" y="300" text-anchor="middle" font-family="{FONT_TEXTO}" font-weight="700" font-size="48" fill="#ffe29a">{sub}</text>'
    o += corona(540, 520, 1)
    o += persona(150, GROUND, 1.6, P["pedro"], "P", pelo=True) + persona(930, GROUND, 1.6, P["juan"], "J")
    return svgscene(i, o)
scenes.append(escena_intro("sc_intro", "I DOMINGO DE ADVIENTO", "Ojalá rasgases el cielo"))
scenes.append(escena_intro("sc_outro", "¡Velad!", "Mc 13,37"))

# ---- 1. lectura
a_rasgar = tp[3][0]; b_shake = tp[4][1]; a_hoja, b_hoja = tp[9][0], tp[10][1]; a_vas = tp[11][0]
o = f'<rect width="{W}" height="{SH}" fill="url(#nocheG)"/>' + stars(60, 5)
o += f'<circle cx="170" cy="190" r="60" fill="#fff6c8" {S}/><circle cx="195" cy="175" r="52" fill="#0b1030"/>'
o += g("luz1", f'<circle cx="540" cy="360" r="560" fill="url(#luzG)"/>' + rayos(540, 360, 120, 700))
o += g("mont", f'<path d="M-40,{GROUND} L180,640 L330,820 L520,560 L760,840 L920,640 L1120,{GROUND}Z" fill="#1e2a60" {S}/>'
               f'<path d="M-40,{GROUND} L120,820 L300,900 L520,780 L740,910 L940,820 L1120,{GROUND}Z" fill="#17204f" {S}/>')
o += f'<rect x="0" y="{GROUND-10}" width="{W}" height="{SH-GROUND+10}" fill="#14301f" {S}/>'
o += f'<g id="nubeL"><path d="M-60,60 Q-80,300 120,330 Q130,440 330,420 Q420,470 560,380 L560,60Z" fill="#cfd3e8" {S}/></g>'
o += f'<g id="nubeR"><path d="M520,60 L1140,60 Q1160,300 960,330 Q940,450 760,410 Q640,470 520,370Z" fill="#cfd3e8" {S}/></g>'
o += pueblo(230, col="#a89f91", saluda=True) + pueblo(540, col="#8f7f6a", saluda=True) + pueblo(850, col="#b59b7d", saluda=True)
hojas = ""
for k in range(14):
    x = random.randint(60, 1020); d = random.random() * 4
    hojas += (f'<g class="hoja" style="animation-delay:-{d:.2f}s;animation-duration:{4+random.random()*3:.1f}s"><ellipse cx="{x}" cy="-30" rx="16" ry="8" fill="#c8693c" {S} transform="rotate({random.randint(-40,40)} {x} -30)"/></g>')
o += g("hojas", hojas)
o += g("vasija1", vasija(540, 620))
scenes.append(svgscene("sc_lect", o))

# ---- 2. tradición judía
o = f'<rect width="{W}" height="{SH}" fill="url(#atardG)"/>'
o += f'<path d="M-20,900 Q260,800 520,880 T1100,860 L1100,{SH}L-20,{SH}Z" fill="#e9b872" {S}/><path d="M-20,1040 Q300,960 620,1030 T1100,1010 L1100,{SH}L-20,{SH}Z" fill="#d99a54" {S}/>'
def sway(x, inner): return f'<g><animateTransform attributeName="transform" type="rotate" values="-4 {x} {GROUND};4 {x} {GROUND};-4 {x} {GROUND}" dur="1.3s" repeatCount="indefinite"/>{inner}</g>'
# A: patriarcas + luz de Dios
labels = "".join(f'<text x="{x}" y="{GROUND+60}" text-anchor="middle" font-family="{FONT_TEXTO}" font-weight="800" font-size="34" fill="#5a3a10">{n}</text>' for x, n in [(240, "Abraham"), (540, "Isaac"), (840, "Jacob")])
A = g("jA", sway(240, persona(240, GROUND, 1.6, P["andres"], "A")) + sway(540, persona(540, GROUND, 1.6, P["juan"], "I")) + sway(840, persona(840, GROUND, 1.6, P["santiago"], "J")) + labels)
a1, b1 = tj[0]
A += g("jA2", f'<circle cx="540" cy="360" r="330" fill="url(#luzG)"/>' + rayos(540, 360, 90, 420, 12))
B = g("jB", f'<g transform="translate(760,{GROUND-420})"><path d="M-130,420 L-130,170 Q-130,0 0,0 Q130,0 130,170 L130,420Z" fill="#7a4a24" {S}/><line x1="0" y1="0" x2="0" y2="420" {S}/><circle cx="-24" cy="230" r="9" fill="#ffd84a" {S}/><circle cx="24" cy="230" r="9" fill="#ffd84a" {S}/></g>'
           f'<circle class="glow" cx="760" cy="{GROUND-250}" r="260" fill="url(#luzG)"/>'
           + persona(300, GROUND, 1.7, P["felipe"], "Y") +
           f'<text x="300" y="{GROUND+60}" text-anchor="middle" font-family="{FONT_TEXTO}" font-weight="800" font-size="34" fill="#5a3a10">Rabí Yojanán</text>')
C = g("jC", f'<rect x="0" y="720" width="{W}" height="260" fill="#4fb3e8" {S}/>' + "".join(f'<path d="M{x},{y} q30,-24 60,0 t60,0" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>' for x in range(-20, 1100, 120) for y in (770, 850, 930)))
a3, b3 = tj[2]
for k, (col, let) in enumerate([(P["pedro"], "P"), (P["tomas"], "T"), (P["mateo"], "M")]):
    C += (f'<g class="w" id="jC{k}"><g><animateTransform attributeName="transform" type="translate" from="-{300+k*230} 0" to="{1300-k*230} 0" begin="{a3}s" dur="{b3-a3}s" fill="freeze"/>'
          + persona(0, GROUND, 1.5, col, let, camina=True, retardo=k*0.2) + '</g></g>')
o += A + B + C
scenes.append(svgscene("sc_jud", o))

# ---- 3. Padres y Magisterio
o = f'<rect width="{W}" height="{SH}" fill="url(#diaG)"/><path d="M-20,{GROUND-120} Q300,{GROUND-200} 620,{GROUND-110} T1100,{GROUND-130} L1100,{SH}L-20,{SH}Z" fill="#a8d878" {S}/>'
a_, _ = tpd[0]
pa = g("pA", f'<g transform="translate(200,520)"><path d="M-150,300 L-150,150 L0,40 L150,150 L150,300Z" fill="#c8693c" {S}/><rect x="-40" y="190" width="80" height="110" fill="#7a4a24" {S}/><g class="titila"><path d="M0,-170 l16,44 46,2 -36,29 12,45 -38,-26 -38,26 12,-45 -36,-29 46,-2z" fill="#ffd84a" {S}/></g></g>'
              f'<g transform="translate(870,520)"><path d="M-130,70 Q-170,-10 -90,-20 Q-80,-90 0,-70 Q80,-100 100,-20 Q170,-10 130,70Z" fill="#fff" {S}/>'
              f'<path d="M-50,-100 L-30,-150 L0,-110 L30,-150 L50,-100Z" fill="#ffd84a" {S}/><g class="giro" style="transform-origin:0px -20px">' + "".join(f'<line x1="{140*math.cos(k/10*6.283)}" y1="{-20+140*math.sin(k/10*6.283)}" x2="{190*math.cos(k/10*6.283)}" y2="{-20+190*math.sin(k/10*6.283)}" stroke="#ffd84a" stroke-width="9" stroke-linecap="round"/>' for k in range(10)) + '</g></g>'
              + persona(540, GROUND, 1.6, P["felipe"], "C") +
              f'<text x="200" y="{GROUND+60}" text-anchor="middle" font-family="{FONT_TEXTO}" font-weight="800" font-size="38" fill="#3a2a10">humilde</text><text x="870" y="{GROUND+60}" text-anchor="middle" font-family="{FONT_TEXTO}" font-weight="800" font-size="38" fill="#3a2a10">gloriosa</text>')
pb = g("pB", vasija(540, 640) + persona(220, GROUND, 1.6, "#c8693c", "A", saluda=True) + persona(860, GROUND, 1.6, P["santiago"], "P"))
pc = g("pC", corona(540, 560, 1) + persona(160, GROUND, 1.5, P["pedro"], "P", pelo=True) + persona(920, GROUND, 1.5, P["juan"], "J"))
pd = g("pD", f'<g class="regalo" transform="translate(540,520)"><rect x="-110" y="0" width="220" height="190" rx="14" fill="#e07a5f" {S}/><rect x="-18" y="0" width="36" height="190" fill="#ffd84a" {S}/><rect x="-110" y="70" width="220" height="30" fill="#ffd84a" {S}/><path d="M0,0 q-70,-80 -90,-20 q40,40 90,20 q50,20 90,-20 q-20,-60 -90,20z" fill="#ffd84a" {S}/></g>' + persona(540, GROUND, 1.8, P["tomas"], "F", saluda=True))
o += pa + pb + pc + pd
scenes.append(svgscene("sc_pad", o))

# ---- 4. comentario
a_dawn = tc[2][0]; b_dawn = tq[1]
o = f'<rect width="{W}" height="{SH}" fill="url(#nocheG)"/>' + stars(60, 9) + f'<circle cx="170" cy="190" r="60" fill="#fff6c8" {S}/><circle cx="195" cy="175" r="52" fill="#0b1030"/>'
o += f'<rect id="alba" class="w" width="{W}" height="{SH}" fill="url(#albaG)"/>'
o += f'<g id="solsale" class="w"><g class="solcirc"><circle cx="880" cy="900" r="100" fill="#ffd84a" {S}/></g></g>'
o += f'<path d="M-20,{GROUND-60} Q300,{GROUND-120} 620,{GROUND-50} T1100,{GROUND-70} L1100,{SH}L-20,{SH}Z" fill="#14301f" {S}/>'
o += casa(260, 600)
o += f'<g transform="translate(470,{GROUND-10})"><g class="zz"><text x="0" y="-110" font-family="{FONT_TEXTO}" font-weight="800" font-size="60" fill="#cfd3e8">z</text><text x="40" y="-160" font-family="{FONT_TEXTO}" font-weight="800" font-size="46" fill="#cfd3e8">z</text></g></g>'
o += f'<g transform="rotate(-90 700 {GROUND})">' + persona(700, GROUND - 40, 1.2, P["santiago"], "S") + '</g>'
o += f'<g transform="rotate(-90 990 {GROUND})">' + persona(990, GROUND - 40, 1.2, P["mateo"], "M") + '</g>'
o += persona(150, GROUND, 1.7, P["andres"], "A")
o += f'<g transform="translate(300,{GROUND-230})"><g class="lampara"><line x1="0" y1="-30" x2="0" y2="0" {S}/><rect x="-18" y="0" width="36" height="52" rx="8" fill="#ffd84a" {S}/></g><circle class="glow" cy="26" r="110" fill="url(#luzG)"/></g>'
scenes.append(svgscene("sc_com", o))
show("alba", a_dawn, b_dawn); show("solsale", a_dawn + 2, b_dawn)


# ---- ventanas de las capas (deben registrarse antes de generar el CSS)
show("hojas", a_hoja, b_hoja); show("vasija1", a_vas, lect_end)
show("jA", *tj[0]); show("jA2", (tj[0][0] + tj[0][1]) / 2, tj[0][1]); show("jB", *tj[1]); show("jC", *tj[2])
for k in range(3): show(f"jC{k}", *tj[2])
for k, nm in enumerate(["pA", "pB", "pC", "pD"]): show(nm, *tpd[k])

# ------------------------------------------------------------------ CSS
def kf(i, a, b, fade=0.5):
    p = lambda x: round(max(0, min(100, x / TOTAL * 100)), 3)
    return (f"@keyframes k_{i}{{0%,{p(a-fade)}%{{opacity:0}}{p(a)}%,{p(b)}%{{opacity:1}}{p(b+fade)}%,100%{{opacity:0}}}}"
            f"#{i}{{animation-name:k_{i}}}")
css = ".w{opacity:0;animation-duration:%ss;animation-timing-function:linear;animation-fill-mode:both;animation-iteration-count:1}" % TOTAL
css += "".join(kf(i, a, b, 0.4 if not i.startswith(("sc_", "alba", "solsale")) else 0.8) for i, (a, b) in shows.items())
p = lambda x: round(x / TOTAL * 100, 3)
# nubes que se abren / luz
css += f"@keyframes abreL{{0%,{p(a_rasgar)}%{{transform:translateX(0)}}{p(a_rasgar+3.5)}%,100%{{transform:translateX(-800px)}}}}#nubeL{{animation:abreL {TOTAL}s linear both}}"
css += f"@keyframes abreR{{0%,{p(a_rasgar)}%{{transform:translateX(0)}}{p(a_rasgar+3.5)}%,100%{{transform:translateX(800px)}}}}#nubeR{{animation:abreR {TOTAL}s linear both}}"
css += f"@keyframes luzK{{0%,{p(a_rasgar)}%{{opacity:0}}{p(a_rasgar+3.5)}%,100%{{opacity:1}}}}#luz1{{animation:luzK {TOTAL}s linear both !important}}"
# temblor de montañas
steps = ""; x = a_rasgar + 1.5; n = 0
while x < b_shake:
    steps += f"{p(x)}%{{transform:translate({6 if n%2 else -6}px,{3 if n%2 else -3}px)}}"; x += 0.12; n += 1
css += f"@keyframes tiembla{{0%,{p(a_rasgar+1.5)}%{{transform:none}}{steps}{p(b_shake)}%,100%{{transform:none}}}}#mont{{animation:tiembla {TOTAL}s linear both;opacity:1}}"
css += f"@keyframes sube{{0%,{p(a_dawn+2)}%{{transform:translateY(300px)}}{p(b_dawn)}%,100%{{transform:translateY(0)}}}}.solcirc{{animation:sube {TOTAL}s linear both}}"
css += """
.star{animation:tw 3s ease-in-out infinite}@keyframes tw{0%,100%{opacity:.3}50%{opacity:1}}
.glow{animation:gl 1.8s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:center}@keyframes gl{from{opacity:.25;transform:scale(.9)}to{opacity:.6;transform:scale(1.1)}}
.fl2{animation:fk .35s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:50% 100%}@keyframes fk{from{transform:scale(1,1)}to{transform:scale(.88,1.12) rotate(4deg)}}
.giro{animation:gi 14s linear infinite}@keyframes gi{to{transform:rotate(360deg)}}
.titila{animation:tt 1.5s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:center}@keyframes tt{from{transform:scale(.9)}to{transform:scale(1.15)}}
.hoja{animation:cae 5s linear infinite}@keyframes cae{from{transform:translate(0,0) rotate(0)}50%{transform:translate(60px,600px) rotate(180deg)}to{transform:translate(-40px,1200px) rotate(360deg)}}
.clay{animation:ar 2.2s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:50% 100%}@keyframes ar{from{transform:scale(1,1)}to{transform:scale(1.07,.95)}}
.spin{animation:sp .5s linear infinite}@keyframes sp{from{transform:translateX(-8px)}to{transform:translateX(8px)}}
.regalo{animation:rg 1.4s ease-in-out infinite alternate}@keyframes rg{from{transform:translate(540px,500px)}to{transform:translate(540px,540px)}}
.zz{animation:zz 2.2s ease-in-out infinite}@keyframes zz{0%{opacity:0;transform:translateY(20px)}50%{opacity:1}100%{opacity:0;transform:translateY(-30px)}}
.lampara{animation:lm 1.8s ease-in-out infinite alternate;transform-origin:0 -30px}@keyframes lm{from{transform:rotate(-3deg)}to{transform:rotate(3deg)}}
.bob.camina{animation:paso .55s ease-in-out infinite alternate}
"""
css += f"""
html,body{{margin:0;background:#000}}
#stage{{position:relative;width:{W}px;height:1920px;overflow:hidden;font-family:'Comic Sans MS','Comic Neue','Chalkboard SE','DejaVu Sans',Arial,sans-serif;background:#000}}
.scene{{position:absolute;left:0;top:0}}
.bar{{position:absolute;left:0;right:0;top:34px;text-align:center;font-size:44px;font-weight:800;color:#fff;text-shadow:0 0 6px #000,0 0 6px #000,2px 2px 0 #000}}
.card{{position:absolute;left:44px;right:44px;bottom:70px;background:rgba(255,255,255,.96);border:6px solid #1a1a1a;border-radius:42px;padding:34px 44px;color:#1a1a1a;box-sizing:border-box}}
.card .tx{{font-size:44px;line-height:1.3;font-weight:600}}
.card .tag{{margin-top:22px;font-size:30px;color:#6a3d9a;font-weight:700}}
.card.poema{{font-size:52px;line-height:1.32;font-weight:700;text-align:center}}
.card.center{{text-align:center;bottom:auto;top:1300px}}
.card .big{{font-size:62px;font-weight:800;line-height:1.15}}
.card .sub{{font-size:46px;margin-top:16px;color:#6a3d9a;font-weight:800}}
.card .sub2{{font-size:40px;margin-top:14px;font-style:italic}}
.card.pregunta{{top:1230px;background:#fff6c8}}
.card .q{{font-size:58px;line-height:1.3;font-weight:800}}
"""
# poemas: marcamos fuente de la lectura
page = (f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>I Domingo de Adviento</title><style>{CSS_BASE}{css}</style></head>'
        f'<body><div id="stage">{"".join(scenes)}{"".join(bars)}{"".join(cards)}</div></body></html>')
out = os.path.join(HERE, "I_domingo_adviento.html")
open(out, "w", encoding="utf-8").write(page)
print("HTML:", out, "| duración total:", TOTAL, "s =", f"{int(TOTAL//60)}:{int(TOTAL%60):02d}")
import json
json.dump({"total": TOTAL, "shows": shows}, open(os.path.join(HERE, "duracion.json"), "w"))
