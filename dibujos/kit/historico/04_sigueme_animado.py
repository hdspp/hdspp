S='stroke="#1a1a1a" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round"'
def persona(cls,x,y,s,tunica,letra=None,halo=False,pelo=False,flip=1,sandalia="#8a5a2b",mano_cls=""):
    L=f'<text transform="scale({flip},1)" x="0" y="94" text-anchor="middle" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="34" fill="#fff" stroke="#1a1a1a" stroke-width="2" paint-order="stroke">{letra}</text>' if letra else ''
    cinto=f'<path d="M-40,88 Q0,100 40,88" fill="none" stroke="#c0392b" stroke-width="9" stroke-linecap="round"/>' if halo else ''
    h=''
    if halo: h=f'<ellipse class="halo" cx="-4" cy="-88" rx="32" ry="8" fill="#ffd84a" {S} transform="rotate(-8 -4 -88)"/>'
    if pelo: h=f'<path d="M-14,-72 Q-6,-100 8,-80 Q18,-98 26,-72" fill="#5b3a1e" {S}/>'
    return f'''<g transform="translate({x},{y}) scale({s*flip},{s})"><g class="bob {cls}">
<path d="M0,-25 L-50,108 Q-54,124 -36,124 L36,124 Q54,124 50,108 Z" fill="{tunica}" {S}/>{cinto}
<ellipse cx="-26" cy="124" rx="19" ry="9" fill="{sandalia}" {S}/><ellipse cx="26" cy="124" rx="19" ry="9" fill="{sandalia}" {S}/>
<ellipse cx="-46" cy="76" rx="11" ry="8" fill="#ffe0bd" {S}/>
<g class="{mano_cls}"><ellipse cx="46" cy="76" rx="11" ry="8" fill="#ffe0bd" {S}/></g>
{L}
<circle cx="0" cy="-30" r="44" fill="#ffe0bd" {S}/>
<circle cx="-31" cy="-12" r="7" fill="#ff8f9c" opacity=".55"/><circle cx="31" cy="-12" r="7" fill="#ff8f9c" opacity=".55"/>
<g class="blink">
<ellipse cx="-14" cy="-34" rx="9" ry="12" fill="#fff" {S}/><ellipse cx="14" cy="-34" rx="9" ry="12" fill="#fff" {S}/>
<g class="look"><circle cx="-14" cy="-37" r="5.5" fill="#1a1a1a"/><circle cx="14" cy="-37" r="5.5" fill="#1a1a1a"/><circle cx="-12" cy="-39" r="1.8" fill="#fff"/><circle cx="16" cy="-39" r="1.8" fill="#fff"/></g></g>
<path class="sm {cls}s" d="M-16,-8 Q0,6 16,-8" fill="none" {S}/>
<ellipse class="op {cls}o" cx="0" cy="-3" rx="8" ry="6" fill="#7a2a2a" {S}/>
{h}</g></g>'''
def globo(cls,x,y,w,h,txt,tx,ty,size=54):
    return f'''<g class="pop {cls}"><path d="M{x+w*0.28},{y+h*0.82} L{tx},{ty} L{x+w*0.5},{y+h*0.93}" fill="#fff" {S}/>
<ellipse cx="{x+w/2}" cy="{y+h/2}" rx="{w/2}" ry="{h/2}" fill="#fff" {S}/>
<path d="M{x+w*0.28},{y+h*0.82} L{tx},{ty} L{x+w*0.5},{y+h*0.93}" fill="none" {S}/>
<text x="{x+w/2}" y="{y+h/2+size*0.35}" text-anchor="middle" font-family="Comic Sans MS,Arial Rounded MT Bold,Arial,sans-serif" font-weight="800" font-size="{size}" fill="#1a1a1a">{txt}</text></g>'''
css='''
.bob{animation:bob 1.6s ease-in-out infinite;transform-box:fill-box}
.p2.bob{animation-delay:-.8s}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-7px)}}
.blink{transform-box:fill-box;transform-origin:center;animation:blink 3.6s infinite}
@keyframes blink{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.08)}}
.look{animation:look 5s ease-in-out infinite}
@keyframes look{0%,100%{transform:translate(0,0)}30%{transform:translate(5px,2px)}60%{transform:translate(-3px,-2px)}}
.wave{transform-box:fill-box;transform-origin:left center;animation:wave .7s ease-in-out infinite alternate}
@keyframes wave{from{transform:translate(0,-34px) rotate(-14deg)}to{transform:translate(4px,-48px) rotate(14deg)}}
.swing{transform-box:fill-box;animation:swing 1.2s ease-in-out infinite alternate}
@keyframes swing{from{transform:rotate(-6deg)}to{transform:rotate(6deg)}}
.pop{transform-box:fill-box;transform-origin:50% 100%;opacity:0}
.g1{animation:g1 10s infinite}.g2{animation:g2 10s infinite}
@keyframes g1{0%,8%{opacity:0;transform:scale(.3)}12%{opacity:1;transform:scale(1.08)}14%,44%{opacity:1;transform:scale(1)}48%,100%{opacity:0;transform:scale(.3)}}
@keyframes g2{0%,52%{opacity:0;transform:scale(.3)}56%{opacity:1;transform:scale(1.08)}58%,90%{opacity:1;transform:scale(1)}94%,100%{opacity:0;transform:scale(.3)}}
.sm{opacity:1}.op{opacity:0}
.j1s{animation:hide1 10s infinite}.j1o{animation:talk .45s steps(1) infinite, show1 10s infinite}
@keyframes hide1{0%,12%{opacity:1}13%,44%{opacity:0}45%,100%{opacity:1}}
@keyframes show1{0%,12%{visibility:hidden}13%,44%{visibility:visible}45%,100%{visibility:hidden}}
@keyframes talk{0%{opacity:1}50%{opacity:.0}}
.p1s{animation:hide2 10s infinite}.p1o{animation:talk .45s steps(1) infinite, show2 10s infinite}
@keyframes hide2{0%,56%{opacity:1}57%,90%{opacity:0}91%,100%{opacity:1}}
@keyframes show2{0%,56%{visibility:hidden}57%,90%{visibility:visible}91%,100%{visibility:hidden}}
.hop{transform-box:fill-box;animation:hop 10s infinite}
@keyframes hop{0%,60%{transform:translateY(0)}63%{transform:translateY(-60px)}66%{transform:translateY(0)}69%{transform:translateY(-40px)}72%,100%{transform:translateY(0)}}
.cloud{animation:cl 40s linear infinite}.cloud2{animation:cl 55s linear infinite;animation-delay:-20s}
@keyframes cl{from{transform:translateX(-300px)}to{transform:translateX(1400px)}}
.wv{animation:wv 3s linear infinite}
@keyframes wv{from{transform:translateX(0)}to{transform:translateX(-90px)}}
.fish{animation:fish 5s ease-in-out infinite;transform-box:fill-box}
@keyframes fish{0%,70%{transform:translate(0,40px) rotate(-30deg);opacity:0}78%{opacity:1}85%{transform:translate(110px,-70px) rotate(10deg)}92%{transform:translate(220px,40px) rotate(60deg);opacity:1}100%{transform:translate(240px,50px);opacity:0}}
.sun{transform-box:fill-box;transform-origin:center;animation:sun 8s linear infinite}
@keyframes sun{to{transform:rotate(360deg)}}
.bird{animation:bird 14s linear infinite}
@keyframes bird{from{transform:translate(-120px,0)}to{transform:translate(1250px,-80px)}}
'''
def cloud(x,y,c): return f'<g class="{c}"><path d="M{x},{y+60} q-45,-8 -30,-50 q15,-42 65,-26 q22,-45 80,-20 q55,-20 78,20 q55,0 45,45 q8,45 -45,38Z" fill="#fff" {S}/></g>'
w,h=1080,1920
b=f'''<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fd3ff"/><stop offset="1" stop-color="#ffe9b8"/></linearGradient>
<linearGradient id="lago" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4fb3e8"/><stop offset="1" stop-color="#1f7fc0"/></linearGradient>
<pattern id="ola" width="90" height="40" patternUnits="userSpaceOnUse"><path d="M0,20 q22,-16 45,0 t45,0" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".8"/></pattern></defs>
<rect width="{w}" height="{h}" fill="url(#sky)"/>
<g class="sun" ><circle cx="880" cy="300" r="90" fill="#ffd84a" {S}/>{''.join(f'<line x1="{880+110*__import__("math").cos(i*0.5236)}" y1="{300+110*__import__("math").sin(i*0.5236)}" x2="{880+150*__import__("math").cos(i*0.5236)}" y2="{300+150*__import__("math").sin(i*0.5236)}" {S}/>' for i in range(12))}</g>
{cloud(120,520,"cloud")}{cloud(300,760,"cloud2")}
<g class="bird" fill="none" {S}><path d="M0,640 q20,-24 40,0 q20,-24 40,0"/></g>
<path d="M0,1010 Q250,900 520,990 T1080,960 L1080,1100 L0,1100Z" fill="#7bc96f" {S}/>
<path d="M0,1100 L1080,1100 L1080,1480 L0,1480Z" fill="url(#lago)" {S}/>
<g class="wv"><rect x="0" y="1130" width="1300" height="40" fill="url(#ola)"/><rect x="0" y="1220" width="1300" height="40" fill="url(#ola)"/><rect x="0" y="1320" width="1300" height="40" fill="url(#ola)"/><rect x="0" y="1410" width="1300" height="40" fill="url(#ola)"/></g>
<g class="fish"><g transform="translate(140,1240)" {S}><path d="M0,0 Q40,-30 80,0 Q40,30 0,0Z" fill="#ff9f43"/><path d="M80,0 L110,-20 L110,20Z" fill="#ff9f43"/><circle cx="18" cy="-4" r="4" fill="#1a1a1a"/></g></g>
<path d="M0,1480 Q300,1450 600,1490 T1080,1470 L1080,1920 L0,1920Z" fill="#f2d391" {S}/>
<g fill="#e0b96a" opacity=".9"><circle cx="150" cy="1680" r="7"/><circle cx="420" cy="1760" r="6"/><circle cx="880" cy="1700" r="8"/><circle cx="640" cy="1820" r="6"/></g>
'''
b+=persona("j1",300,1280,2.3,"#fff3d6",None,True,False)
b+=f'<g class="p2">'+persona("p1",780,1330,2.0,"#e8a93a","P",False,True,flip=-1,mano_cls="swing")+'</g>'
b+=f'<g transform="translate(780,1330) scale(2,2)"><g class="swing"><line x1="-46" y1="76" x2="-84" y2="20" {S}/><path d="M-84,20 q-40,10 -30,60 q18,20 50,0" fill="#e8d9a8" {S} opacity=".95"/></g></g>'
b+=globo("g1",110,780,500,160,"¡Sígueme!",330,1020,64)+globo("g2",520,880,440,150,"¡Voy, Señor!",800,1080,56)
b+=f'<text x="{w/2}" y="150" text-anchor="middle" font-family="Comic Sans MS,Arial,sans-serif" font-weight="800" font-size="64" fill="#1a1a1a" stroke="#fff" stroke-width="8" paint-order="stroke">«Sígueme»  ·  Mt 4,19</text>'
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><style>{css}</style>{b}</svg>'
open("/home/user/hdspp/dibujos/04_sigueme_animado_vertical.svg","w").write(svg)
