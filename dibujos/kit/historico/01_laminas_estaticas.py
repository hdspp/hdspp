import sys
OUT="/home/user/hdspp/dibujos/"
S='stroke="#111" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"'
def persona(x,y,letra=None,halo=False,s=1.0,look=1,sonrisa=True,bulto=False):
    # cuerpo cono + cabeza redonda + manos y pies redondeados
    g=f'<g transform="translate({x},{y}) scale({s*look},{s})">'
    g+=f'<path d="M0,-25 L-50,108 Q-54,124 -36,124 L36,124 Q54,124 50,108 Z" fill="#fff" {S}/>'
    g+=f'<ellipse cx="-26" cy="124" rx="18" ry="8" fill="#fff" {S}/><ellipse cx="26" cy="124" rx="18" ry="8" fill="#fff" {S}/>'
    g+=f'<ellipse cx="-46" cy="76" rx="11" ry="8" fill="#fff" {S}/><ellipse cx="46" cy="76" rx="11" ry="8" fill="#fff" {S}/>'
    if letra: g+=f'<text transform="scale({look},1)" x="0" y="92" text-anchor="middle" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="32" fill="#111">{letra}</text>'
    if bulto: g+=f'<line x1="46" y1="76" x2="72" y2="30" {S}/><circle cx="76" cy="22" r="15" fill="#fff" {S}/>'
    g+=f'<circle cx="0" cy="-30" r="44" fill="#fff" {S}/>'
    for ex in (-13,13):
        g+=f'<ellipse cx="{ex}" cy="-34" rx="9" ry="12" fill="#fff" {S}/><circle cx="{ex+3}" cy="-38" r="5.5" fill="#111"/><circle cx="{ex+5}" cy="-40" r="1.8" fill="#fff"/>'
    if sonrisa: g+=f'<path d="M-15,-8 Q0,5 15,-8" fill="none" {S}/>'
    if halo: g+=f'<ellipse cx="-4" cy="-82" rx="30" ry="7" fill="none" {S} transform="rotate(-8 -4 -82)"/>'
    return g+'</g>'
def globo(x,y,w,h,txt,cola=(0,0),size=26):
    lines=txt.split("\n")
    t="".join(f'<text x="{x+w/2}" y="{y+h/2-(len(lines)-1)*size*0.6+i*size*1.2+size*0.35}" text-anchor="middle" font-family="Comic Sans MS,Arial Rounded MT Bold,Arial,sans-serif" font-weight="700" font-size="{size}" fill="#111">{l}</text>' for i,l in enumerate(lines))
    return f'<g><ellipse cx="{x+w/2}" cy="{y+h/2}" rx="{w/2}" ry="{h/2}" fill="#fff" {S}/><path d="M{x+w*0.3},{y+h*0.85} L{cola[0]},{cola[1]} L{x+w*0.45},{y+h*0.95}" fill="#fff" {S}/>{t}</g>'
def cartel(x,y,lines,s=1):
    t="".join(f'<text x="{x+50}" y="{y+34+i*30}" text-anchor="middle" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="26" fill="#111">{l}</text>' for i,l in enumerate(lines))
    return f'<g transform="scale({s})"><rect x="{x}" y="{y}" width="100" height="{18+len(lines)*30}" rx="6" fill="#fff" {S}/>{t}</g>'
def svg(w,h,body,fondo="#fff"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="{fondo}"/>{body}</svg>'
def rotulo(x,y,t,sz=22):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Comic Sans MS,Arial,sans-serif" font-size="{sz}" font-weight="700" fill="#111">{t}</text>'

# 1. Hoja de personajes
b=""
chars=[("Jesús",None,True,False),("Pedro","P",False,False),("Andrés","A",False,False),("Santiago","S",False,False),("Juan","J",False,False),("Mateo","M",False,False)]
for i,(n,l,h,bu) in enumerate(chars):
    x=130+i*200
    b+=persona(x,150,l,h,s=1.0)+rotulo(x,330,n)
b+=rotulo(600,40,"Hoja de personajes · estilo cono + cabeza redonda (original)",24)
open(OUT+"01_personajes.svg","w").write(svg(1300,370,b))

# 2. Escena: Sígueme
b=f'<path d="M0,420 Q400,380 800,425 T1600,410 L1600,540 L0,540Z" fill="#fff" {S}/>'
for i in range(14): b+=f'<path d="M{20+i*115},{455+(i%2)*14} q18,-10 36,0 t36,0" fill="none" {S}/>'
b+=persona(480,230,None,True,s=1.6)
b+=persona(1050,250,"P",False,s=1.4,look=-1,bulto=True)
b+=globo(520,20,420,110,"¡Sígueme!",cola=(560,150),size=40)
b+=f'<rect x="3" y="3" width="1594" height="534" fill="none" {S}/>'
open(OUT+"02_escena_sigueme.svg","w").write(svg(1600,540,b))

# 3. Accesorios
b=""
# llave
b+=f'<g transform="translate(60,110)"><ellipse cx="40" cy="40" rx="38" ry="30" fill="#111"/><ellipse cx="40" cy="40" rx="18" ry="12" fill="#fff"/><rect x="74" y="34" width="190" height="12" fill="#111"/><path d="M230,46 h12 v26 h-12z M252,46 h12 v20 h-12z" fill="#111"/></g>'+rotulo(180,250,"llave")
# bombilla
b+=f'<g transform="translate(400,70)"><path d="M70,20 a60,60 0 0 1 28,112 l-56,0 a60,60 0 0 1 28,-112z" fill="#fff" {S}/><rect x="46" y="132" width="48" height="26" fill="#111"/><g {S}>'+''.join(f'<line x1="{70+78*__import__("math").cos(a)}" y1="{70+78*__import__("math").sin(a)}" x2="{70+100*__import__("math").cos(a)}" y2="{70+100*__import__("math").sin(a)}"/>' for a in [-2.6,-2.1,-1.6,-1.1,-0.6])+'</g></g>'+rotulo(470,250,"luz")
# pez + red
b+=f'<g transform="translate(700,120)" {S}><path d="M10,40 Q60,-5 110,40 Q60,85 10,40Z" fill="#fff"/><path d="M110,40 L145,15 L145,65Z" fill="#fff"/><circle cx="35" cy="34" r="5" fill="#111"/></g>'+rotulo(780,250,"pez")
# oveja
b+=f'<g transform="translate(960,90)" {S}><circle cx="30" cy="50" r="24" fill="#fff"/><circle cx="64" cy="40" r="26" fill="#fff"/><circle cx="96" cy="52" r="24" fill="#fff"/><circle cx="130" cy="44" r="14" fill="#fff"/><circle cx="130" cy="44" r="14" fill="#fff"/><circle cx="134" cy="42" r="3" fill="#111"/><line x1="40" y1="72" x2="40" y2="100"/><line x1="86" y1="74" x2="86" y2="100"/></g>'+rotulo(1030,250,"oveja")
# nube
b+=f'<path d="M1180,190 q-30,-5 -20,-35 q10,-30 45,-20 q15,-30 55,-15 q35,-15 55,15 q35,0 30,30 q5,30 -30,25Z" fill="#fff" {S}/>'+rotulo(1290,250,"nube")
b+=rotulo(640,40,"Accesorios sueltos (SVG, se pueden animar por separado)",24)
open(OUT+"03_accesorios.svg","w").write(svg(1500,270,b))
