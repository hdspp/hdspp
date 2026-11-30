import math
S='stroke="#1a1a1a" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round"'
T=14.0
def pc(t): return round(t/T*100,2)
def persona(x,y,s,tunica,letra=None,halo=False,pelo=False,jesus=False,delay=0):
    L=f'<text x="0" y="94" text-anchor="middle" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="34" fill="#fff" stroke="#1a1a1a" stroke-width="2" paint-order="stroke">{letra}</text>' if letra else ''
    cinto='<path d="M-40,88 Q0,100 40,88" fill="none" stroke="#c0392b" stroke-width="9" stroke-linecap="round"/>' if halo else ''
    h=''
    if halo: h=f'<ellipse cx="-4" cy="-88" rx="32" ry="8" fill="#ffd84a" {S} transform="rotate(-8 -4 -88)"/>'
    if pelo: h=f'<path d="M-14,-72 Q-6,-100 8,-80 Q18,-98 26,-72" fill="#5b3a1e" {S}/>'
    mano='<g class="wave"><ellipse cx="46" cy="76" rx="11" ry="8" fill="#ffe0bd" '+S+'/></g>' if jesus else f'<ellipse cx="46" cy="76" rx="11" ry="8" fill="#ffe0bd" {S}/>'
    sm='sm' if jesus else ''
    op='op' if jesus else ''
    return f'''<g transform="translate({x},{y}) scale({s})"><g transform="translate(0,-124)"><g class="bob" style="animation-delay:{delay}s">
<path d="M0,-25 L-50,108 Q-54,124 -36,124 L36,124 Q54,124 50,108 Z" fill="{tunica}" {S}/>{cinto}
<ellipse class="fl" style="animation-delay:{delay}s" cx="-26" cy="124" rx="19" ry="9" fill="#8a5a2b" {S}/><ellipse class="fr" style="animation-delay:{delay}s" cx="26" cy="124" rx="19" ry="9" fill="#8a5a2b" {S}/>
<ellipse cx="-46" cy="76" rx="11" ry="8" fill="#ffe0bd" {S}/>{mano}{L}
<circle cx="0" cy="-30" r="44" fill="#ffe0bd" {S}/>
<circle cx="-31" cy="-12" r="7" fill="#ff8f9c" opacity=".55"/><circle cx="31" cy="-12" r="7" fill="#ff8f9c" opacity=".55"/>
<g class="blink" style="animation-delay:{delay*1.7}s"><ellipse cx="-14" cy="-34" rx="9" ry="12" fill="#fff" {S}/><ellipse cx="14" cy="-34" rx="9" ry="12" fill="#fff" {S}/>
<g class="look"><circle cx="-14" cy="-37" r="5.5" fill="#1a1a1a"/><circle cx="14" cy="-37" r="5.5" fill="#1a1a1a"/><circle cx="-12" cy="-39" r="1.8" fill="#fff"/><circle cx="16" cy="-39" r="1.8" fill="#fff"/></g></g>
<path class="{sm}" d="M-16,-8 Q0,6 16,-8" fill="none" {S}/>
<ellipse class="{op}" cx="0" cy="-3" rx="8" ry="6" fill="#7a2a2a" {S} style="{'' if jesus else 'display:none'}"/>
{h}</g></g></g>'''
def globo(cls,x,y,w,h,lines,tx,ty,size=50):
    n=len(lines)
    t="".join(f'<text x="{x+w/2}" y="{y+h/2-(n-1)*size*0.6+i*size*1.2+size*0.35}" text-anchor="middle" font-family="Comic Sans MS,Arial Rounded MT Bold,Arial,sans-serif" font-weight="800" font-size="{size}" fill="#1a1a1a">{l}</text>' for i,l in enumerate(lines))
    tail=f'M{x+w*0.22},{y+h*0.8} L{tx},{ty} L{x+w*0.42},{y+h*0.94}'
    return f'<g class="pop {cls}"><path d="{tail}" fill="#fff" {S}/><ellipse cx="{x+w/2}" cy="{y+h/2}" rx="{w/2}" ry="{h/2}" fill="#fff" {S}/><path d="{tail}" fill="none" stroke="#fff" stroke-width="8"/>{t}</g>'
W=[(1.4,4.6),(5.4,9.2),(10.9,13.2)]
BUB=[(1.0,4.8),(5.0,9.4),(10.5,13.4)]
def popkf(n,a,b):
    return f"@keyframes {n}{{0%,{pc(a-.01)}%{{opacity:0;transform:scale(.3)}}{pc(a+.35)}%{{opacity:1;transform:scale(1.08)}}{pc(a+.55)}%,{pc(b)}%{{opacity:1;transform:scale(1)}}{pc(b+.4)}%,100%{{opacity:0;transform:scale(.3)}}}}.{n}{{animation:{n} {T}s infinite}}"
def winkf(name,vals,prop):
    on,off=vals
    s=f"@keyframes {name}{{0%{{{prop}:{off}}}"
    for a,b in W:
        s+=f"{pc(a-.01)}%{{{prop}:{off}}}{pc(a)}%,{pc(b)}%{{{prop}:{on}}}{pc(b+.01)}%{{{prop}:{off}}}"
    return s+f"100%{{{prop}:{off}}}}}"
css='''
.bob{animation:bob .55s ease-in-out infinite alternate;transform-box:fill-box}
@keyframes bob{from{transform:translateY(0) rotate(-2deg)}to{transform:translateY(-9px) rotate(2deg)}}
.fl{animation:fl .55s ease-in-out infinite alternate}.fr{animation:fr .55s ease-in-out infinite alternate}
@keyframes fl{from{transform:translateY(0)}to{transform:translateY(-10px)}}@keyframes fr{from{transform:translateY(-10px)}to{transform:translateY(0)}}
.jes .bob{animation:bobj 1.8s ease-in-out infinite;} @keyframes bobj{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}
.jes .fl,.jes .fr{animation:none}
.blink{transform-box:fill-box;transform-origin:center;animation:blink 3.6s infinite}
@keyframes blink{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.08)}}
.look{animation:look 5s ease-in-out infinite}
@keyframes look{0%,100%{transform:translate(0,0)}30%{transform:translate(4px,2px)}60%{transform:translate(-3px,-2px)}}
.wave{transform-box:fill-box;transform-origin:left center;animation:wave .7s ease-in-out infinite alternate}
@keyframes wave{from{transform:translate(0,-34px) rotate(-14deg)}to{transform:translate(4px,-48px) rotate(14deg)}}
.pop{transform-box:fill-box;transform-origin:20% 100%;opacity:0}
.cloud{animation:cl 40s linear infinite}.cloud2{animation:cl 55s linear infinite;animation-delay:-20s}
@keyframes cl{from{transform:translateX(-300px)}to{transform:translateX(1400px)}}
.sun{transform-box:fill-box;transform-origin:center;animation:sun 8s linear infinite}@keyframes sun{to{transform:rotate(360deg)}}
.bird{animation:bird 14s linear infinite}@keyframes bird{from{transform:translate(-120px,0)}to{transform:translate(1250px,-80px)}}
.op{opacity:1;animation:talk .4s steps(1) infinite alternate,mv 14s infinite}
@keyframes talk{0%{transform:scaleY(1)}50%{transform:scaleY(.35)}}
.sm{animation:ms 14s infinite}
.cruz{opacity:0;animation:cz 14s infinite}
'''
css+="".join(popkf(f"b{i}",a,b) for i,(a,b) in enumerate(BUB))
css+=winkf("mv",("visible","hidden"),"visibility")+winkf("ms",("0","1"),"opacity")
css+=f"@keyframes cz{{0%,{pc(5.6)}%{{opacity:0;transform:scale(.2)}}{pc(6.0)}%,{pc(11)}%{{opacity:1;transform:scale(1)}}{pc(11.4)}%,100%{{opacity:0}}}}"
css=css.replace(".op{opacity:1;animation:talk .4s steps(1) infinite alternate,mv 14s infinite}",".op{transform-box:fill-box;transform-origin:center;animation:talk .4s steps(1) infinite alternate,mv 14s infinite}")
def cloud(x,y,c): return f'<g class="{c}"><path d="M{x},{y+60} q-45,-8 -30,-50 q15,-42 65,-26 q22,-45 80,-20 q55,-20 78,20 q55,0 45,45 q8,45 -45,38Z" fill="#fff" {S}/></g>'
w,h=1080,1920
PATH="M520,1030 C700,1120 900,1160 760,1330 C620,1500 260,1470 400,1690 C480,1810 640,1860 640,2150"
b=f'''<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fd3ff"/><stop offset="1" stop-color="#ffe9b8"/></linearGradient>
<pattern id="roca" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#9a9a9a"/><circle cx="3" cy="4" r="1.6" fill="#444"/><circle cx="10" cy="9" r="1.4" fill="#444"/><circle cx="6" cy="12" r="1.1" fill="#555"/><circle cx="12" cy="2" r="1" fill="#666"/></pattern></defs>
<rect width="{w}" height="{h}" fill="url(#sky)"/>
<g class="sun"><circle cx="900" cy="330" r="85" fill="#ffd84a" {S}/>{''.join(f'<line x1="{900+105*math.cos(i*0.5236)}" y1="{330+105*math.sin(i*0.5236)}" x2="{900+145*math.cos(i*0.5236)}" y2="{330+145*math.sin(i*0.5236)}" {S}/>' for i in range(12))}</g>
{cloud(120,520,"cloud")}{cloud(300,780,"cloud2")}
<g class="bird" fill="none" {S}><path d="M0,640 q20,-24 40,0 q20,-24 40,0"/></g>
<path d="M0,1000 Q250,900 540,980 T1080,950 L1080,1920 L0,1920Z" fill="#7bc96f" {S}/>
<g transform="translate(700,930)"><rect x="0" y="40" width="110" height="80" fill="#f4e4c1" {S}/><path d="M-10,42 L55,0 L120,42Z" fill="#c8693c" {S}/><rect x="40" y="70" width="28" height="50" fill="#7a4a24" {S}/>
<rect x="150" y="60" width="90" height="60" fill="#efd9a8" {S}/><path d="M142,62 L195,26 L248,62Z" fill="#c8693c" {S}/><rect x="185" y="86" width="22" height="34" fill="#7a4a24" {S}/>
<path d="M280,120 L280,40" {S}/><path d="M280,40 q-40,-10 -55,15 M280,40 q40,-10 55,15 M280,40 q-10,-35 -45,-35 M280,40 q10,-35 45,-35" fill="none" stroke="#2e7d32" stroke-width="7" stroke-linecap="round"/></g>
<g stroke="#1a1a1a" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" fill="none"><path d="M{PATH.split(" ")[0][1:]} {PATH[PATH.index(" ")+1:]}" stroke="#1a1a1a" stroke-width="116" style="display:none"/></g>
<path d="{PATH}" fill="none" stroke="#1a1a1a" stroke-width="64" stroke-linecap="round"/><path d="{PATH}" fill="none" stroke="#f2d391" stroke-width="56" stroke-linecap="round"/>
<path d="M760,1330 C620,1500 260,1470 400,1690 C480,1810 640,1860 640,2150" fill="none" stroke="#1a1a1a" stroke-width="150" stroke-linecap="round"/><path d="M760,1330 C620,1500 260,1470 400,1690 C480,1810 640,1860 640,2150" fill="none" stroke="#f2d391" stroke-width="140" stroke-linecap="round"/>
<path d="M400,1690 C480,1810 640,1860 640,2150" fill="none" stroke="#1a1a1a" stroke-width="250" stroke-linecap="round"/><path d="M400,1690 C480,1810 640,1860 640,2150" fill="none" stroke="#f2d391" stroke-width="240" stroke-linecap="round"/>
<path d="M30,1010 L150,780 L245,700 L360,715 L520,1020Z" fill="url(#roca)" {S}/>
<g fill="none" stroke="#2e7d32" stroke-width="6" stroke-linecap="round"><path d="M90,1110 l-6,-34 M96,1110 l4,-38 M102,1110 l12,-30"/><path d="M880,1520 l-6,-34 M886,1520 l4,-38 M892,1520 l12,-30"/><path d="M120,1450 l-6,-34 M126,1450 l4,-38 M132,1450 l12,-30"/></g>
<g transform="translate(110,1040)"><line x1="0" y1="30" x2="60" y2="-60" stroke="#8a5a2b" stroke-width="9" stroke-linecap="round"/><line x1="0" y1="30" x2="60" y2="-60" stroke="#1a1a1a" stroke-width="2" opacity="0"/>
<ellipse cx="70" cy="30" rx="34" ry="28" fill="#c9a16b" {S}/><path d="M52,6 q18,-18 36,0" fill="#c9a16b" {S}/><ellipse cx="140" cy="38" rx="32" ry="16" fill="#e0b070" {S}/>
<g class="cruz" style="transform-box:fill-box;transform-origin:center"><line x1="-10" y1="-70" x2="180" y2="60" stroke="#d62828" stroke-width="12" stroke-linecap="round"/><line x1="180" y1="-70" x2="-10" y2="60" stroke="#d62828" stroke-width="12" stroke-linecap="round"/></g></g>
'''
# Jesús en la cima
b+='<g class="jes">'+persona(285,712,1.2,"#fff3d6",None,True,False,True)+'</g>'
# pares
pares=[("#e8a93a","P",True,"#7fb069","J",False,4.2),("#6fa8dc","A",False,"#b48ad6","F",False,6.0),("#e07a5f","S",False,"#5fb3b3","T",False,7.8)]
dur=14
for i,(c1,l1,p1,c2,l2,p2,t0) in enumerate(pares):
    t1=t0+6.2
    k=lambda t:round(t/dur,4)
    kt=f"0;{k(t0)};{k(t1)};1"
    b+=f'''<g opacity="0"><animateMotion dur="{dur}s" repeatCount="indefinite" calcMode="linear" keyPoints="0;0;1;1" keyTimes="{kt}" path="{PATH}"/>
<animate attributeName="opacity" dur="{dur}s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;{k(t0-0.5)};{k(t0-0.1)};{k(t1-0.1)};{k(t1)};1"/>
<g><animateTransform attributeName="transform" type="scale" dur="{dur}s" repeatCount="indefinite" calcMode="linear" values="0.78;0.78;2.1;2.1" keyTimes="{kt}"/>
{persona(-60,0,1,c1,l1,False,p1,False,0)}{persona(62,0,1,c2,l2,False,False,False,0.27)}</g></g>'''
b+=globo("b0",360,290,640,190,["¡Vayan de dos","en dos!"],360,520,56)
b+=globo("b1",340,250,700,310,["No tomen nada","para el camino:","ni bastón, ni alforja,","ni pan..."],350,560,48)
b+=globo("b2",380,330,560,140,["¡Vayan, no teman!"],380,520,52)
b+=f'<text x="{w/2}" y="150" text-anchor="middle" font-family="Comic Sans MS,Arial,sans-serif" font-weight="800" font-size="62" fill="#1a1a1a" stroke="#fff" stroke-width="8" paint-order="stroke">De dos en dos  ·  Lc 10,1</text>'
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><style>{css}</style>{b}</svg>'
open("/home/user/hdspp/dibujos/05_enviados_de_dos_en_dos.svg","w").write(svg)
