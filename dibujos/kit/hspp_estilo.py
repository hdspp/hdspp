"""
Kit de estilo HSpP: personajes cono + cabeza redonda, animados en SVG.
Uso rápido: ver ejemplo_escena.py. Reglas de estilo: ver ESTILO.md.
Sin dependencias (solo Python 3).
"""
import math

STROKE = 'stroke="#1a1a1a" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round"'
FONT_TEXTO = "Comic Sans MS,Arial Rounded MT Bold,Arial,sans-serif"
FONT_LETRA = "Arial Black,Arial,sans-serif"

PALETA = {
    "jesus": "#fff3d6", "pedro": "#e8a93a", "juan": "#7fb069", "andres": "#6fa8dc",
    "felipe": "#b48ad6", "santiago": "#e07a5f", "tomas": "#5fb3b3", "mateo": "#d9a066",
    "piel": "#ffe0bd", "mejilla": "#ff8f9c", "sandalia": "#8a5a2b", "cinto": "#c0392b",
    "aureola": "#ffd84a", "cielo_arriba": "#8fd3ff", "cielo_abajo": "#ffe9b8",
    "pasto": "#7bc96f", "arena": "#f2d391", "agua_arriba": "#4fb3e8", "agua_abajo": "#1f7fc0",
}


def persona(x, y, s=1.0, tunica="#e8a93a", letra=None, aureola=False, pelo=False,
            habla=False, saluda=False, camina=False, retardo=0.0):
    """Personaje con los PIES en (x, y). s = escala (1.0 ~ 190 px de alto).
    habla=True: la boca se anima con las ventanas de css_dialogo(habla=[...]).
    saluda=True: mueve la mano derecha. camina=True: pasitos (si no, respira)."""
    P = PALETA
    L = (f'<text x="0" y="94" text-anchor="middle" font-family="{FONT_LETRA}" font-weight="900" '
         f'font-size="34" fill="#fff" stroke="#1a1a1a" stroke-width="2" paint-order="stroke">{letra}</text>') if letra else ''
    cinto = f'<path d="M-40,88 Q0,100 40,88" fill="none" stroke="{P["cinto"]}" stroke-width="9" stroke-linecap="round"/>' if aureola else ''
    extra = ''
    if aureola:
        extra = f'<ellipse cx="-4" cy="-88" rx="32" ry="8" fill="{P["aureola"]}" {STROKE} transform="rotate(-8 -4 -88)"/>'
    if pelo:
        extra = f'<path d="M-14,-72 Q-6,-100 8,-80 Q18,-98 26,-72" fill="#5b3a1e" {STROKE}/>'
    mano_d = f'<ellipse cx="46" cy="76" rx="11" ry="8" fill="{P["piel"]}" {STROKE}/>'
    if saluda:
        mano_d = f'<g class="saluda">{mano_d}</g>'
    pie_l = f'class="fl" style="animation-delay:{retardo}s"' if camina else ''
    pie_r = f'class="fr" style="animation-delay:{retardo}s"' if camina else ''
    bob = "camina" if camina else "quieto"
    boca_sonrisa = f'<path class="{"sm" if habla else ""}" d="M-16,-8 Q0,6 16,-8" fill="none" {STROKE}/>'
    boca_abierta = (f'<ellipse class="op" cx="0" cy="-3" rx="8" ry="6" fill="#7a2a2a" {STROKE}/>') if habla else ''
    return f'''<g transform="translate({x},{y}) scale({s})"><g transform="translate(0,-124)"><g class="bob {bob}" style="animation-delay:{retardo}s">
<path d="M0,-25 L-50,108 Q-54,124 -36,124 L36,124 Q54,124 50,108 Z" fill="{tunica}" {STROKE}/>{cinto}
<ellipse {pie_l} cx="-26" cy="124" rx="19" ry="9" fill="{P["sandalia"]}" {STROKE}/><ellipse {pie_r} cx="26" cy="124" rx="19" ry="9" fill="{P["sandalia"]}" {STROKE}/>
<ellipse cx="-46" cy="76" rx="11" ry="8" fill="{P["piel"]}" {STROKE}/>{mano_d}{L}
<circle cx="0" cy="-30" r="44" fill="{P["piel"]}" {STROKE}/>
<circle cx="-31" cy="-12" r="7" fill="{P["mejilla"]}" opacity=".55"/><circle cx="31" cy="-12" r="7" fill="{P["mejilla"]}" opacity=".55"/>
<g class="blink" style="animation-delay:{round(retardo*1.7,2)}s"><ellipse cx="-14" cy="-34" rx="9" ry="12" fill="#fff" {STROKE}/><ellipse cx="14" cy="-34" rx="9" ry="12" fill="#fff" {STROKE}/>
<g class="look"><circle cx="-14" cy="-37" r="5.5" fill="#1a1a1a"/><circle cx="14" cy="-37" r="5.5" fill="#1a1a1a"/><circle cx="-12" cy="-39" r="1.8" fill="#fff"/><circle cx="16" cy="-39" r="1.8" fill="#fff"/></g></g>
{boca_sonrisa}{boca_abierta}{extra}</g></g></g>'''


def globo(clase, x, y, w, h, lineas, cola_x, cola_y, size=50):
    """Globo de diálogo elíptico con cola. 'clase' debe coincidir con un nombre de css_dialogo."""
    n = len(lineas)
    t = "".join(
        f'<text x="{x+w/2}" y="{y+h/2-(n-1)*size*0.6+i*size*1.2+size*0.35}" text-anchor="middle" '
        f'font-family="{FONT_TEXTO}" font-weight="800" font-size="{size}" fill="#1a1a1a">{l}</text>'
        for i, l in enumerate(lineas))
    cola = f'M{x+w*0.22},{y+h*0.8} L{cola_x},{cola_y} L{x+w*0.42},{y+h*0.94}'
    return (f'<g class="pop {clase}"><path d="{cola}" fill="#fff" {STROKE}/>'
            f'<ellipse cx="{x+w/2}" cy="{y+h/2}" rx="{w/2}" ry="{h/2}" fill="#fff" {STROKE}/>'
            f'<path d="{cola}" fill="none" stroke="#fff" stroke-width="8"/>{t}</g>')


def nube(x, y, clase="cloud"):  # clase: "cloud" o "cloud2" (velocidades distintas)
    return (f'<g class="{clase}"><path d="M{x},{y+60} q-45,-8 -30,-50 q15,-42 65,-26 q22,-45 80,-20 '
            f'q55,-20 78,20 q55,0 45,45 q8,45 -45,38Z" fill="#fff" {STROKE}/></g>')


def sol(cx, cy, r=85):
    rayos = "".join(
        f'<line x1="{cx+(r+20)*math.cos(i*0.5236)}" y1="{cy+(r+20)*math.sin(i*0.5236)}" '
        f'x2="{cx+(r+60)*math.cos(i*0.5236)}" y2="{cy+(r+60)*math.sin(i*0.5236)}" {STROKE}/>' for i in range(12))
    return f'<g class="sun"><circle cx="{cx}" cy="{cy}" r="{r}" fill="{PALETA["aureola"]}" {STROKE}/>{rayos}</g>'


def pajaro(y=640):
    return f'<g class="bird" fill="none" {STROKE}><path d="M0,{y} q20,-24 40,0 q20,-24 40,0"/></g>'


def cielo_defs():
    P = PALETA
    return (f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{P["cielo_arriba"]}"/>'
            f'<stop offset="1" stop-color="{P["cielo_abajo"]}"/></linearGradient>')


def roca_defs():
    return ('<pattern id="roca" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#9a9a9a"/>'
            '<circle cx="3" cy="4" r="1.6" fill="#444"/><circle cx="10" cy="9" r="1.4" fill="#444"/>'
            '<circle cx="6" cy="12" r="1.1" fill="#555"/><circle cx="12" cy="2" r="1" fill="#666"/></pattern>')


def par_caminando(path, T, t0, t1, contenido, escala=(0.78, 2.1)):
    """Mueve 'contenido' (personas con pies en (0,0), p.ej. dos con x=-60 y x=62) a lo largo de
    un path SVG entre t0 y t1 (segundos), creciendo de escala[0] a escala[1]. Aparece antes de t0."""
    k = lambda t: round(t / T, 4)
    kt = f"0;{k(t0)};{k(t1)};1"
    return (f'<g opacity="0"><animateMotion dur="{T}s" repeatCount="indefinite" calcMode="linear" '
            f'keyPoints="0;0;1;1" keyTimes="{kt}" path="{path}"/>'
            f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" values="0;0;1;1;0;0" '
            f'keyTimes="0;{k(max(t0-0.5,0))};{k(max(t0-0.1,0))};{k(t1-0.1)};{k(t1)};1"/>'
            f'<g><animateTransform attributeName="transform" type="scale" dur="{T}s" repeatCount="indefinite" '
            f'calcMode="linear" values="{escala[0]};{escala[0]};{escala[1]};{escala[1]}" keyTimes="{kt}"/>{contenido}</g></g>')


CSS_BASE = '''
.bob.camina{animation:paso .55s ease-in-out infinite alternate;transform-box:fill-box}
@keyframes paso{from{transform:translateY(0) rotate(-2deg)}to{transform:translateY(-9px) rotate(2deg)}}
.bob.quieto{animation:respira 1.8s ease-in-out infinite}
@keyframes respira{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}
.fl{animation:fl .55s ease-in-out infinite alternate}.fr{animation:fr .55s ease-in-out infinite alternate}
@keyframes fl{from{transform:translateY(0)}to{transform:translateY(-10px)}}
@keyframes fr{from{transform:translateY(-10px)}to{transform:translateY(0)}}
.blink{transform-box:fill-box;transform-origin:center;animation:blink 3.6s infinite}
@keyframes blink{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.08)}}
.look{animation:look 5s ease-in-out infinite}
@keyframes look{0%,100%{transform:translate(0,0)}30%{transform:translate(4px,2px)}60%{transform:translate(-3px,-2px)}}
.saluda{transform-box:fill-box;transform-origin:left center;animation:saluda .7s ease-in-out infinite alternate}
@keyframes saluda{from{transform:translate(0,-34px) rotate(-14deg)}to{transform:translate(4px,-48px) rotate(14deg)}}
.pop{transform-box:fill-box;transform-origin:20% 100%;opacity:0}
.cloud{animation:cl 40s linear infinite}.cloud2{animation:cl 55s linear infinite;animation-delay:-20s}
@keyframes cl{from{transform:translateX(-300px)}to{transform:translateX(1400px)}}
.sun{transform-box:fill-box;transform-origin:center;animation:sun 8s linear infinite}
@keyframes sun{to{transform:rotate(360deg)}}
.bird{animation:bird 14s linear infinite}
@keyframes bird{from{transform:translate(-120px,0)}to{transform:translate(1250px,-80px)}}
@keyframes talk{0%{transform:scaleY(1)}50%{transform:scaleY(.35)}}
'''


def css_dialogo(T, globos, habla):
    """T = duración total del bucle (s). globos = [(clase, t_inicio, t_fin), ...].
    habla = [(t_inicio, t_fin), ...] ventanas donde el personaje con habla=True mueve la boca."""
    pc = lambda t: round(t / T * 100, 2)
    css = ""
    for n, a, b in globos:
        css += (f"@keyframes k_{n}{{0%,{pc(a-.01)}%{{opacity:0;transform:scale(.3)}}{pc(a+.35)}%{{opacity:1;transform:scale(1.08)}}"
                f"{pc(a+.55)}%,{pc(b)}%{{opacity:1;transform:scale(1)}}{pc(b+.4)}%,100%{{opacity:0;transform:scale(.3)}}}}"
                f".{n}{{animation:k_{n} {T}s infinite}}")
    def ventanas(nombre, on, off, prop):
        s = f"@keyframes {nombre}{{0%{{{prop}:{off}}}"
        for a, b in habla:
            s += f"{pc(a-.01)}%{{{prop}:{off}}}{pc(a)}%,{pc(b)}%{{{prop}:{on}}}{pc(b+.01)}%{{{prop}:{off}}}"
        return s + f"100%{{{prop}:{off}}}}}"
    css += ventanas("mv", "visible", "hidden", "visibility") + ventanas("ms", "0", "1", "opacity")
    css += (f".op{{transform-box:fill-box;transform-origin:center;visibility:hidden;animation:talk .4s steps(1) infinite alternate,mv {T}s infinite}}"
            f".sm{{animation:ms {T}s infinite}}")
    return css


def svg(w, h, cuerpo, css="", defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<style>{CSS_BASE}{css}</style><defs>{defs}</defs>{cuerpo}</svg>')
