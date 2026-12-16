"""Original ISMA.OS artwork. Standard library only; run from any directory."""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
PALETTES = {
    'dark': dict(bg='#10151c', panel='#161f28', line='#34434b', ink='#e9eee6', muted='#9cabb2', mint='#80d9b6', gold='#e4bd77', blue='#78b8e9', empty='#26333a', levels=['#315f53','#40886c','#62b58e','#90dfad'], sky='#111a23', hill='#1c3037'),
    'light': dict(bg='#f5f3eb', panel='#e8eae0', line='#b9c3b9', ink='#192a2d', muted='#4d6268', mint='#176b52', gold='#85551c', blue='#235c91', empty='#d7ded5', levels=['#b2d7bd','#80ba97','#45976f','#1e694a'], sky='#dce8df', hill='#b5c9bd'),
}

def txt(x,y,s,fill,size=15,weight=400,extra=''):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{weight}" {extra}>{escape(str(s))}</text>'

def rect(x,y,w,h,fill,rx=0,extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>'

def svg(w,h,title,body,css=''):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title,quote=True)}">
<title>{escape(title)}</title><style>text{{font-family:ui-monospace,Consolas,'Liberation Mono',monospace}}{css}</style>{body}</svg>\n'''

def shell(p,w,h,label):
    b=rect(1,1,w-2,h-2,p['bg'],12,f'stroke="{p["line"]}" stroke-width="2"')
    b+=rect(2,2,w-4,36,p['panel'],10)+rect(2,26,w-4,12,p['panel'])
    for i,c in enumerate(['#ca777a','#d7b16b','#75b999']): b+=f'<circle cx="{19+i*15}" cy="20" r="4" fill="{c}"/>'
    b+=txt(77,24,label,p['muted'],12)
    b+=f'<path d="M2 38H{w-2}" stroke="{p["line"]}"/>'
    return b

# Original 24x24 hand-designed sprite: wandering knight, scarf, sword and lantern.
SPRITE = [
'........................',
'..........gg............',
'.........gggg...........',
'........gmmmmg..........',
'.......gmmhhmmg.........',
'.......gmhhhhmg.........',
'.......gmhkkhmg.........',
'.......gmekkemg.........',
'........gkkkkg..........',
'.........rrrr...........',
'.......rrrmmrr..........',
'......rrmmmmmmr.........',
'.....rrmmhmmhmmr....s...',
'.....r.mmhmmhmmr...ss...',
'....rr.mmggggmmh..ss....',
'....r..mmggggmmhhss.....',
'.......mmmmmmmm..s......',
'.......mmm..mmm..s......',
'......gmmm..mmmg........',
'......gmm....mmg........',
'......ghh....hhg........',
'.....gggg....gggg.......',
'........................',
'........................',
]
PIX = {'g':'#303840','m':'#596773','h':'#9ca8a4','k':'#151c23','e':'#f6d487','r':'#935d48','s':'#d7c6a0'}

def knight(x,y,scale):
    b=''
    for j,row in enumerate(SPRITE):
        for i,c in enumerate(row):
            if c in PIX: b+=rect(i*scale,j*scale,scale,scale,PIX[c])
    return f'<g transform="translate({x} {y})"><g class="knight" shape-rendering="crispEdges">{b}</g></g>'

def header(p):
    b=shell(p,900,292,'isma@archlinux  ~  /  ISMA.OS')
    b+=rect(585,54,298,221,p['sky'],7)
    b+=f'<path d="M586 223L638 170 669 196 714 137 763 205 808 164 882 215V274H586Z" fill="{p["hill"]}"/>'
    b+=f'<circle cx="787" cy="119" r="38" fill="none" stroke="{p["gold"]}" stroke-width="2" opacity=".65"/><circle cx="787" cy="119" r="29" fill="none" stroke="{p["gold"]}" opacity=".35"/>'
    for i in range(24):
        x=598+(i*71+9)%272;y=65+(i*37)%118
        b+=rect(x,y,2+(i%3==0),2,p['gold'],0,f'opacity="{.22+(i%4)*.15}"')
    b+=rect(586,249,296,25,p['hill'],0)
    b+=f'<ellipse cx="733" cy="249" rx="53" ry="7" fill="{p["line"]}" opacity=".55"/>'
    b+=knight(658,93,7)
    b+=txt(600,269,'CLASS: WANDERING DEVELOPER',p['muted'],10)
    b+=txt(27,67,'[ BOOT / 01 ]',p['mint'],13,700)
    b+=txt(27,99,'ISMA.OS',p['ink'],40,700)
    b+=txt(27,125,'ISMAËL  /  ISMA  /  NOSK',p['gold'],16,700)
    b+=txt(27,151,'Computer Science student',p['ink'],16)
    b+=txt(27,174,'Information Systems  ·  Madagascar',p['muted'],13)
    for i,(tag,msg) in enumerate([('OK','kernel: curiosity loaded'),('OK','workspace: ready'),('OK','quest: keep building')]):
        b+=f'<g class="boot b{i}">'+txt(27,201+i*20,'['+tag+']',p['mint'],12,700)+txt(74,201+i*20,msg,p['muted'],12)+'</g>'
    b+=rect(27,255,505,4,p['empty'],2)+rect(27,255,505,4,p['mint'],2,'class="load"')
    b+=txt(27,279,'> build. learn. respawn.',p['mint'],12,700)+rect(216,267,8,13,p['mint'],0,'class="cursor"')
    css='''@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-7px)}} .knight{animation:float 2.8s ease-in-out infinite}@keyframes boot{from{opacity:0}to{opacity:1}} .boot{animation:boot .5s both}.b0{animation-delay:.2s}.b1{animation-delay:.7s}.b2{animation-delay:1.2s}@keyframes load{from{transform:scaleX(0)}to{transform:scaleX(1)}}.load{transform-origin:27px 255px;animation:load 1.7s ease-out both}@keyframes blink{50%{opacity:0}}.cursor{animation:blink 1s steps(1) infinite}@media(prefers-reduced-motion:reduce){*{animation:none!important}}'''
    return svg(900,292,'ISMA.OS boot screen — Ismaël / Isma / Nosk, Computer Science student',b,css)

def terminal(p):
    b=shell(p,900,150,'terminal  /  nosk@isma-os')
    b+=txt(22,65,'$ whoami',p['mint'],15,700)+txt(22,89,'> A curious developer exploring software, systems and AI.',p['ink'],14,extra='class="type" clip-path="url(#typing)"')
    b+=txt(22,119,'$ next_quest',p['mint'],15,700)+txt(166,119,'Build things that make everyday life easier.',p['muted'],14)
    b+=rect(22,130,8,11,p['mint'],0,'class="cursor"')
    b+='<defs><clipPath id="typing"><rect x="20" y="70" width="850" height="25" class="reveal"/></clipPath></defs>'
    css='''@keyframes typing{from{width:0}to{width:850px}}.reveal{animation:typing 3s steps(62,end) both}@keyframes blink{50%{opacity:0}}.cursor{animation:blink 1s steps(1) infinite}@media(prefers-reduced-motion:reduce){*{animation:none!important}}'''
    return svg(900,150,'Terminal: a curious developer exploring software, systems and AI.',b,css)

def project(p, name, label, lines, tags, kind):
    b=shell(p,440,186,label)
    b+=txt(18,70,name,p['ink'],25,700)
    for i,line in enumerate(lines): b+=txt(18,96+i*19,line,p['muted'],12)
    b+=txt(18,150,tags,p['mint'],12,700)
    b+=txt(18,171,'QUEST LOG  /  '+kind,p['gold'],10)
    return svg(440,186,name+' — '+' '.join(lines),b)

def main():
    ASSETS.mkdir(exist_ok=True)
    for theme,p in PALETTES.items():
        cards={'header':header(p),'terminal':terminal(p), 'relay':project(p,'Relay.NET','01 / ACTIVE QUEST',['Personal device control center','Intervention history & reports'],'C# · ASP.NET Core · ADB','IN DEVELOPMENT'), 'numcpp':project(p,'NumCpp','02 / ARCHIVED QUEST',['Multidimensional arrays in C++','NumPy-inspired numerical tools'],'C++ · CMake','FIRST VERSION')}
        for name,data in cards.items(): (ASSETS/f'{name}-{theme}.svg').write_text(data,encoding='utf-8')

if __name__=='__main__': main()
