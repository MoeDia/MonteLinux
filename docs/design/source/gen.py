import builtins as _b, io as _io, os as _os
class _KeepIfSame(_io.StringIO):
    """Write a page only when its content changed, so an unchanged page keeps its render (and its timestamp)."""
    def __init__(s, f): super().__init__(); s.f = f
    def close(s):
        new = s.getvalue()
        if not (_os.path.exists(s.f) and _b.open(s.f).read() == new):
            with _b.open(s.f, "w") as h: h.write(new)
        super().close()
def open(f, m="r", *a, **k):
    return _KeepIfSame(f) if m == "w" and str(f).endswith(".html") else _b.open(f, m, *a, **k)
import base64,html as H
import os
IC=os.environ.get("ENSO_ICONS","icons/")   # Papirus app icons (GPL-3.0), not stored here: see README
def icon(n): return "data:image/svg+xml;base64,"+base64.b64encode(open(IC+"papirus-"+n+".svg","rb").read()).decode()
FOLDER=icon("folder-orange")
GEOM=[]
import json as _json
def page(title,body,wall=None):
    _json.dump(GEOM,open('chk/geom-'+title.split(' ',1)[1].replace(' ','_')+'.json','w')); GEOM.clear()
    st=f' style="background-image:url(wall/{wall}.jpg)"' if wall else ""
    return f'<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="base.css"><title>{title}</title>\n<div class="screen"{st}>{body}</div>'
M=8
# grid
BG=4
BAR_TOP=1080-BG-33          # 1036
TOP=M; BOT=BAR_TOP-BG       # 1024
HA=BOT-TOP                 # 1012
LW=1136; RX=M+LW+M; RW=1920-M-RX   # 1152, 756
RH=(HA-M)//2               # 500

# ---- bar ----
def marks(st): return "".join(f'<i class="mk {s}"></i>' for s in st)
def stairs(level,muted=False):
    n=round(level/12.5)
    return '<span class="stairs">'+"".join(f'<i class="{"" if k<n else "off"}" style="height:{3+k}px"></i>' for k in range(8))+'</span>'
def vol(level=40,muted=False): return f'<span class="vol2{" muted" if muted else ""}"><span class="num">{level}</span><span class="track"><i style="width:{round(24*level/100)}px"></i></span></span>'
def tick(level=60): return f'<span class="tick"><i style="left:{round(23*level/100)}px"></i></span>'
def sun(level=60,w=64): x=round(w*level/100); return f'<span class="sun" style="width:{w}px"><i style="width:{x}px"></i><b style="left:{x}px"></b></span>'
CLOCK='<span class="num">9:41<span class="s">:07</span></span><span class="lab" style="margin-left:8px">PM</span>'
DATE='<span class="lab" style="margin-right:8px">Wed</span><span class="num">16/12</span>'
def kb(ar=False): return f'<span class="kb"><span class="{"" if ar else "on"}">EN</span><span class="ar {"on" if ar else ""}">ع</span></span>'
def media(state):
    if state=="pause": return '<span class="media pause"><i></i><i></i></span><i class="gap"></i>'
    if state=="play": return '<span class="media play"><i></i></span><i class="gap"></i>'
    return ""
def bright(level=60): return f'<span class="vol2"><span class="num">{level}</span>{tick(level)}</span>'
BAR_OPT="T"   # spacing option in use, see bar-options
import math as _m
def W(n): return f'display:inline-block;width:{_m.ceil(n*7.8)}px'   # Plex Mono 13px advance = 0.6em = 7.8px; integer boxes stop sub-pixel drift
def bar(ws=("on","occ","empty"),level=40,muted=False,ar=False,music="pause",bl=60,rec=False,opt=None):
    o=opt or BAR_OPT
    R=(f'<span class="rec"><i></i><span class="num" style="{W(4)}">0:42</span></span>' if rec else '')
    m={"pause":'<span class="media pause"><i></i><i></i></span>',"play":'<span class="media play"><i></i></span>'}.get(music,"")
    G=lambda c,*xs:f'<span class="bg {c}">'+"".join(xs)+'</span>'
    vl=f'<span class="num{" mut" if muted else ""}" style="{W(len(str(level)))}">{level}</span><span class="track{" mut" if muted else ""}"><i style="width:{0 if muted else round(24*level/100)}px"></i></span>'
    left=[x for x in (G("g-media",m) if m else "",G("g-vol",vl),G("g-clock",f'<span class="num" style="{W(7)}">9:41<span class="s">:07</span></span>',f'<span class="lab" style="{W(2)}">PM</span>'),G("g-rec",R) if R else "") if x]
    right=[G("g-date",f'<span class="lab" style="{W(3)}">Wed</span>',f'<span class="num" style="{W(5)}">16/12</span>'),G("g-bri",f'<span class="num" style="{W(len(str(bl)))}">{bl}</span>',tick(bl)),G("g-kb",f'<span class="kbi{"" if ar else " on"}" style="{W(2)}">EN</span>',f'<span class="kbi ar{" on" if ar else ""}">ع</span>')]
    return f'<div class="bar o{o}"><div class="side l">{"".join(left)}</div><div class="ws">{marks(ws)}</div><div class="side r">{"".join(right)}</div></div>'

def win(x,y,w,h,inner,f=False): return f'<div class="win{" f" if f else ""}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{inner}</div>'

# ---- terminal bits ----
def P(d="lights",b="main",err=False): return f'<span class="p-d">{d}</span> <span class="p-b">{b}</span> <span class="{"p-err" if err else "p-ok"}">❯</span> '
VOID=open("void.txt").read().rstrip("\n").split("\n")
def void_logo():
    out=[]
    for ln in VOID:
        s="";col="1";i=0
        while i<len(ln):
            if ln[i]=="$" and i+1<len(ln) and ln[i+1] in "12": col=ln[i+1];i+=2;continue
            s+=(f'<span style="color:{"var(--muted)" if col=="1" else "var(--ink)"}">{H.escape(ln[i])}</span>' if ln[i]!=" " else " ");i+=1
        out.append(s)
    return out
def fastfetch():
    logo=void_logo(); vis=[len(l.replace("$1","").replace("$2","")) for l in VOID]; w=max(vis)
    info=['<span style="color:var(--faint)">os    </span>Void Linux','<span style="color:var(--faint)">wm    </span>sway 1.11','<span style="color:var(--faint)">shell </span>bash 5.3','<span style="color:var(--faint)">up    </span>3h 12m']
    pad=(len(logo)-len(info))//2; info=[""]*pad+info+[""]*(len(logo)-len(info)-pad)
    return "\n".join(l+" "*(w-v+4)+"  "+r for l,v,r in zip(logo,vis,info))
EZA=f'''<span style="color:var(--blue)">config</span>  <span style="color:var(--blue)">notes</span>  <span style="color:var(--blue)">wallpapers</span>  <span style="color:var(--green)">install.sh</span>  README.md  <span style="color:var(--magenta)">lights.svg</span>'''
GITLOG=f'''<span style="color:var(--yellow)">a1c9e2f</span> <span style="color:var(--cyan)">(HEAD → main)</span> lights follow the monitor
<span style="color:var(--yellow)">7d03b4c</span> bar sits on the window grid
<span style="color:var(--yellow)">e5f210a</span> <span style="color:var(--magenta)">(tag: v0.1)</span> first sway config'''
P0='<span class="p-d">~</span> <span class="p-ok">❯</span> '
TERM_R=f'<div class="term">{P0}fastfetch\n\n{fastfetch()}\n\n{P("dots")}ls\n{EZA}\n{P("dots")}<i class="beam"></i></div>'

def lazygit():
    # lazygit draws its frames with box characters on foot's cell grid: a frame line runs through the middle of
    # its row (row top + 10), and the panel title sits in the top-border row. Rows: R(k) = 16 + 20k.
    R=lambda k:16+20*k
    def frame(x,w,k0,k1,title,sel=False):
        c="var(--muted)" if sel else "var(--line)"
        tw=round(len(title)*7.8)+8          # title cells plus one blank cell either side
        y=R(k0)+10
        return (f'<div style="position:absolute;left:{x}px;width:{w}px;top:{y}px;height:{R(k1)-R(k0)+1}px;border:1px solid {c};border-top:0"></div>'
                f'<div style="position:absolute;left:{x}px;width:8px;top:{y}px;height:1px;background:{c}"></div>'
                f'<div style="position:absolute;left:{x+8+tw}px;width:{w-8-tw}px;top:{y}px;height:1px;background:{c}"></div>'
                f'<div style="position:absolute;left:{x+12}px;top:{R(k0)}px;height:20px;color:{"var(--ink)" if sel else "var(--faint)"}">{title}</div>')
    def line(x,k,html): return f'<div style="position:absolute;left:{x}px;top:{R(k)}px;height:20px;white-space:pre">{html}</div>'
    LX,LW_,RX_,RW_=16,320,352,390      # inner width 758: 16 + 320 + 16 + 390 + 16
    out=frame(LX,LW_,0,4,"files",True)
    out+=line(LX+13,1,'<span style="color:var(--yellow)">M</span>  <span style="color:var(--ink);font-weight:500">lights.sh</span>')
    out+=line(LX+13,2,'<span style="color:var(--green)">A</span>  monitor.py')
    out+=line(LX+13,3,'<span style="color:var(--faint)">?</span>  notes.md')
    out+=frame(LX,LW_,5,22,"branches")+line(LX+13,6,"main")+line(LX+13,7,'<span style="color:var(--muted)">design</span>')
    out+=frame(RX_,RW_,0,22,"diff")
    out+=line(RX_+13,1,'<span style="color:var(--muted)">lights.sh</span>')
    out+=line(RX_+13,3,'<span style="color:var(--faint)"> 5 </span>ORANGE=f37420')
    out+=line(RX_+13,4,'<span style="color:var(--green)">+6 LEVEL=50</span>')
    out+=line(RX_+13,5,'<span style="color:var(--red)">-6 LEVEL=100</span>')
    return f'<div style="position:absolute;inset:0;font-family:var(--mono);font-size:13px;line-height:20px">{out}</div>'

# ---- herdr (left window): sidebar · neovim pane · claude pane ----
K=lambda s:f'<span style="color:var(--blue)">{s}</span>'
S=lambda s:f'<span style="color:var(--yellow)">{s}</span>'
N=lambda s:f'<span style="color:var(--magenta)">{s}</span>'
C=lambda s:f'<span style="color:var(--faint)">{s}</span>'
T=lambda s:f'<span style="color:var(--cyan)">{s}</span>'
q=chr(34)
CODE=[C('# the lights follow the monitor'),f'{K("from")} subprocess {K("import")} run','',f'{T("ORANGE")} = {S(q+"f37420"+q)}',f'{T("LEVEL")}  = {N("50")}','',
 f'{K("def")} monitor_on() -&gt; {T("bool")}:',f'    out = run([{S(q+"wlr-randr"+q)}],',f'              capture_output={N("True")})',f'    {K("return")} {S("b"+q+"Enabled: yes"+q)} {K("in")} out.stdout','',
 f'{K("def")} main():',f'    last = {N("None")}',f'    {K("while")} {N("True")}:','        now = monitor_on()',f'        {K("if")} now != last:',f'            set_lights(now)','            last = now',f'        time.sleep({N("0.2")})']
def nvim_pane(cur=14):
    nums="".join(f'<div style="height:20px;color:{"var(--ink)" if i==cur else "var(--faint)"}">{(i+1) if i==cur else abs(i-cur)}</div>' for i in range(len(CODE)))
    lines="".join(f'<div style="height:20px;white-space:pre;padding-left:8px;">{c}{"<i class=beam></i>" if i==cur else ""}</div>' for i,c in enumerate(CODE))
    st=f'''<div style="position:absolute;left:0;right:0;top:{16+20*49}px;height:20px;display:flex;align-items:center;gap:16px;padding:0 16px;font-family:var(--mono);font-size:12px;color:var(--faint)"><span style="font-family:var(--sans);font-size:10px;letter-spacing:.16em;font-weight:600;color:var(--ink)">NORMAL</span><span style="color:var(--muted)">monitor.py</span><span style="margin-left:auto">python</span><span style="color:var(--muted)">15:9</span></div>'''
    return f'<div style="position:absolute;inset:0 0 40px 0;padding-top:16px;display:grid;grid-template-columns:44px 1fr;font-family:var(--mono);font-size:13px;line-height:20px"><div style="text-align:right;padding-right:12px">{nums}</div><div>{lines}</div></div>'+st
CLAUDE=f'''<div style="position:absolute;inset:0;padding:16px;font-family:var(--mono);font-size:13px;line-height:20px;white-space:pre-wrap;display:grid;grid-template-rows:1fr auto">
<div><span class="p-d">lights</span> <span class="p-b">main</span> <span class="p-ok">❯</span> claude

<span style="color:var(--muted)">&gt;</span> make the cooler display go dark with the monitor

<span style="color:var(--ink)">●</span> Read(monitor.py)
<span style="color:var(--ink)">●</span> Update(monitor.py)
  <span style="color:var(--faint)">└</span> <span style="color:var(--muted)">1 line changed</span>
    <span><span style="color:var(--green)">16 +</span>            cooler_off() {K("if not")} now {K("else")} {N("None")}</span>

<span style="color:var(--ink)">●</span> The cooler display now turns off in the same
  moment as the lights.</div>
<div style="position:absolute;left:16px;right:16px;top:{16+20*46+10}px;height:40px;border:1px solid var(--line-strong);border-radius:0"></div><div style="position:absolute;left:24px;top:{16+20*47}px;height:20px"><span style="color:var(--muted)">&gt;</span> <i class="beam" style="background:var(--muted)"></i></div><div style="position:absolute;left:24px;top:{16+20*49}px;height:20px;color:var(--faint)">? for shortcuts</div></div></div>'''
def herdr():
    # every line sits on foot's 20px cell rows (pad 16): blank lines are whole rows, never odd paddings
    r=lambda t,c,w="400":f'<div style="height:20px;padding:0 8px;color:var(--{c});font-weight:{w}">{t}</div>'
    blank='<div style="height:20px"></div>'
    rows=[r("SPACES","faint"),blank,r("lights","ink","500"),r("main · 2 panes","muted"),blank,r("dots","muted"),r("main","faint"),blank,r("learn","muted"),r("site","faint"),blank,r("AGENTS","faint"),blank,r("claude","ink"),r("lights · working","muted")]
    side=f'''<div class="tm" style="position:absolute;left:0;top:0;bottom:0;width:208px;border-right:1px solid var(--line);padding:16px 8px;line-height:20px">{"".join(rows)}
<div style="position:absolute;left:16px;right:16px;top:{16+20*49}px;height:20px;display:flex;justify-content:space-between;color:var(--faint)"><span>herdr</span><span>ctrl a ?</span></div></div>'''
    pw=(LW-2-208-1)//2
    return side+f'<div style="position:absolute;left:209px;top:0;bottom:0;width:{pw}px;border-right:1px solid var(--line);overflow:hidden">{nvim_pane()}</div><div style="position:absolute;left:{209+pw+1}px;top:0;bottom:0;right:0;overflow:hidden">{CLAUDE}</div>'
def desktop(extra="",barh=None,focus=True):
    return win(M,TOP,LW,HA,herdr(),focus)+win(RX,TOP,RW,RH,TERM_R)+win(RX,TOP+RH+M,RW,HA-RH-M,lazygit())+extra+(barh if barh is not None else bar())
open("desktop.html","w").write(page("D3 desktop",desktop(),"wave"))

# ---- floating menus (D5) ----
import sys; sys.path.insert(0,".")
from recolor import load as piece_svg
AREA_C=(TOP+BOT)//2
def at(w,h): return (1920-w)//2, (1080-h)//2      # rofi location:center = centre of the monitor; even sizes centre exactly
def panel(w,h,inner,x=None,y=None):
    if x is None: x,y=at(w,h)
    GEOM.append((x,y,w,h))
    return f'<div class="panel" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{inner}</div>'
def row(lab,val="",sel=False,ic=None,center=False,h=32):
    jc="justify-content:center;" if center else ""
    return f'<div class="row{" sel" if sel else ""}" style="height:{h}px;{jc}">'+(f'<img src="{icon(ic)}" width="18" height="18" style="{"" if sel else "opacity:.6"}">' if ic else "")+f'<span>{lab}</span>'+(f'<span class="v">{val}</span>' if val else "")+'</div>'
def field(t,center=False,hint=""):
    # centred entry (rofi horizontal-align 0.5): the text alone is centred; the cursor hangs after it
    if center: return f'<div class="field" style="height:39px;font-size:14px;justify-content:center"><span style="position:relative;top:-1px">{t}<i class="caret" style="position:absolute;left:100%;top:50%;margin:-9px 0 0 1px"></i></span></div>'
    return f'<div class="field" style="height:39px;font-size:14px;{"justify-content:center;" if center else ""}">{t}<i class="caret"></i>'+(f'<span class="hint">{hint}</span>' if hint else "")+'</div>'
D=desktop()
LI=[("Firefox",1,"firefox"),("Files",0,"org.xfce.thunar"),("Transmission",0,"transmission"),("Writer",0,"libreoffice-writer"),("Steam",0,"steam")]
open("launcher.html","w").write(page("D13 launcher",D+panel(280,2+40+16+32*5,field("f")+'<div class="list">'+"".join(row(a,"",b,c) for a,b,c in LI)+'</div>'),"wave"))
CA=panel(240,2+40+64,field("100 usd to aed",True)+'<div style="height:64px;display:flex;align-items:center;justify-content:center;gap:8px;position:relative;top:1px"><span class="mono" style="font-size:24px;font-weight:500">367.25</span><span class="mono" style="font-size:13px;color:var(--muted)">AED</span></div>')
open("calc.html","w").write(page("D13 calculator",D+CA,"wave"))
def crow(lab,val,sel=False,img=None):
    h=56 if img else 32
    return f'<div class="row{" sel" if sel else ""}" style="height:{h}px">'+(f'<img src="wall/{img}.jpg" style="width:64px;height:36px;object-fit:cover;flex:none;{"" if sel else "opacity:.55"}">' if img else "")+f'<span style="white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{lab}</span><span class="v">{val}</span></div>'
CL='<div class="list">'+crow("screenshot","21:38",True,"wave")+crow("kanbara.jpg","20:02",False,"kanbara")+crow("xbps-install -Su","19:41")+crow("docs.voidlinux.org","19:12")+crow("f37420","18:55")+'</div>'
open("clipboard.html","w").write(page("D13 clipboard",D+panel(300,2+16+56*2+32*3,CL),"wave"))
PW='<div class="list">'+row("Lock","",True,None,True)+row("Sleep","",False,None,True)+row("Restart","",False,None,True)+row("Power off","",False,None,True)+'</div>'
open("power.html","w").write(page("D13 power",D+panel(160,2+16+32*4,PW),"wave"))
def notice(t,b,crit=False,x=None,y=None):
    x=(1920-320)//2 if x is None else x; y=TOP+8 if y is None else y
    return f'<div class="panel" style="left:{x}px;top:{y}px;width:320px;padding:12px 16px;{"border-color:var(--accent);" if crit else ""}"><div style="font-size:14px;line-height:20px;font-weight:500">{t}</div><div style="font-size:13px;line-height:20px;color:var(--muted)">{b}</div></div>'
open("notice.html","w").write(page("D13 notice",D+notice("Download finished","void-live-x86_64.iso · 1.1 GB"),"wave"))
# avizo 1.3: icon above a block bar (Cairo-drawn; configured in config.ini, not CSS)
VOL_ICON='<svg width="40" height="40" viewBox="0 0 40 40" fill="none" stroke="#ebd3a2" stroke-width="2" stroke-linejoin="round"><path d="M8 16 H14 L21 10 V30 L14 24 H8 Z"/><path d="M26 15 C28.5 17.5 28.5 22.5 26 25"/><path d="M30 11 C35 16 35 24 30 29"/></svg>'
SUN_ICON='<svg width="40" height="40" viewBox="0 0 40 40" fill="none" stroke="#f5ecc2" stroke-width="2" stroke-linecap="round"><circle cx="20" cy="20" r="6"/><path d="M20 6V9M20 31V34M6 20H9M31 20H34M10.1 10.1L12.2 12.2M27.8 27.8L29.9 29.9M10.1 29.9L12.2 27.8M27.8 12.2L29.9 10.1"/></svg>'
def avizo(level,kind="vol",muted=False,x=None,y=None,pill=True):
    w,h=(176,96) if pill else (152,120)
    x=(1920-w)//2 if x is None else x; y=(810-h//2) if y is None else y
    ic=(VOL_ICON if kind=="vol" else SUN_ICON).replace('#f5ecc2','#ebd3a2').replace('width="40" height="40"','width="28" height="28"' if pill else 'width="40" height="40"')
    if muted: ic=ic.replace('stroke="#ebd3a2"','stroke="#6d6450"')
    col="var(--faint)" if muted else "var(--ink)"
    pad=24; bw=w-2*pad; fill=round(bw*level/100)
    r=h//2 if pill else 0
    bar_y=h-pad-2
    return f'<div class="panel" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{r}px;background:rgba(17,19,20,var(--alpha))"><div style="position:absolute;left:0;right:0;top:{(h-28)//2 if pill else 24}px;display:flex;justify-content:center">{ic}</div><div style="position:absolute;left:{pad}px;top:{bar_y}px;width:{bw}px;height:2px;background:var(--line)"><i style="height:2px;width:{fill}px;background:{col}"></i></div></div>'
WSB=""
for i,(n,st) in enumerate([(3,("on","occ","empty")),(4,("occ","empty","occ","on")),(6,("occ","on","empty","occ","occ","occ"))]):
    WSB+=f'<div style="position:absolute;left:0;top:{860+i*60-1043}px;width:1920px;height:1080px;pointer-events:none">'+bar(st)+f'</div><span class="cap" style="position:absolute;left:24px;top:{840+i*60}px;font-size:10px;color:var(--faint)">{n} workspaces</span>'
open("ws-counts.html","w").write(page("D13 ws_counts",WSB))

# ---- bluetooth: bluetui in a small floating foot window (Super+Shift+B) ----
def bt():
    W,Hh=560,296   # 2 border + 13 rows x 20 + 34 split 17/17 by foot pad=16x16 center; sway: move absolute position center
    t=f'''<div class="term" style="padding:15px 16px 19px;font-size:13px;line-height:20px"><span style="color:var(--faint)">Adapter</span>
<span style="color:var(--ink)">hci0</span>  <span style="color:var(--muted)">powered</span> <span style="color:var(--ink)">on</span>  <span style="color:var(--muted)">scanning</span> <span style="color:var(--faint)">off</span>

<span style="color:var(--faint)">Paired devices</span>
<span style="color:var(--faint)">Name                 Trusted  Connected  Battery</span>
<span style="color:var(--ink);font-weight:500">K617 Fizz            yes      yes        80%</span>
<span style="color:var(--muted)">WH-1000XM5           yes      no         —</span>
<span style="color:var(--muted)">Xbox Controller      yes      no         —</span>

<span style="color:var(--faint)">New devices</span>
<span style="color:var(--muted)">Pixel Buds Pro</span>

<span style="color:var(--faint)">enter connect · s scan · d delete · esc close</span></div>'''
    return f'<div class="win f" style="left:{(1920-W)//2}px;top:{(1080-Hh)//2}px;width:{W}px;height:{Hh}px">{t}</div>'
open("bluetooth.html","w").write(page("D13 bluetooth",desktop(focus=False)+bt(),"wave"))

# ---- rmpc (mpd) in the right-bottom window ----
def rmpc():
    rows=[("01","Says","Nils Frahm","Spaces","8:19",True),("02","Hammers","Nils Frahm","Spaces","5:33",False),("03","More","Nils Frahm","Spaces","6:52",False),("04","Over There, It's Raining","Nils Frahm","Spaces","4:41",False),("05","Ambre","Nils Frahm","Wintermusik","4:02",False)]
    q="".join(f'<div style="display:grid;grid-template-columns:28px 1fr 120px 48px;gap:12px;{"color:var(--ink);font-weight:500" if s else "color:var(--muted)"}"><span style="color:var(--faint)">{n}</span><span>{t}</span><span>{al}</span><span style="text-align:right">{d}</span></div>' for n,t,a,al,d,s in rows)
    # every row is one 20px terminal cell row (pad 16); the tab underline runs through the middle of its own row;
    # the album art (sixel) covers exactly 10 rows x 200px
    R=lambda k:16+20*k
    q="".join(f'<div style="height:20px;display:grid;grid-template-columns:28px 1fr 120px 48px;gap:12px;{"color:var(--ink);font-weight:500" if s else "color:var(--muted)"}"><span style="color:var(--faint)">{n}</span><span>{t}</span><span>{al}</span><span style="text-align:right">{d}</span></div>' for n,t,a,al,d,s in rows)
    return f'''<div class="term" style="position:absolute;inset:0;padding:0;white-space:normal">
<div style="position:absolute;left:16px;right:16px;top:{R(0)}px;height:20px;display:grid;grid-template-columns:1fr auto 1fr"><span style="color:var(--faint)">playing</span><span style="color:var(--ink);font-weight:500">Nils Frahm · Says</span><span style="text-align:right;color:var(--faint)">vol 40</span></div>
<div style="position:absolute;left:16px;right:16px;top:{R(1)}px;height:20px;display:flex;gap:20px"><span style="color:var(--ink);font-weight:500">Queue</span><span style="color:var(--faint)">Directories</span><span style="color:var(--faint)">Artists</span><span style="color:var(--faint)">Albums</span><span style="color:var(--faint)">Search</span></div>
<div style="position:absolute;left:16px;right:16px;top:{R(2)+10}px;height:1px;background:var(--line)"></div>
<img src="wall/kanbara.jpg" style="position:absolute;left:16px;top:{R(3)}px;width:200px;height:200px;object-fit:cover;display:block">
<div style="position:absolute;left:232px;right:16px;top:{R(3)}px">{q}</div>
<div style="position:absolute;left:16px;right:16px;top:{R(22)}px;height:20px;display:grid;grid-template-columns:auto 1fr auto;gap:12px;align-items:center"><span style="color:var(--muted)">3:12</span><span style="height:1px;background:var(--line-strong);position:relative"><i style="position:absolute;left:0;top:0;height:1px;width:38%;background:var(--ink)"></i></span><span style="color:var(--muted)">8:19</span></div></div>'''
RM=win(M,TOP,LW,HA,herdr())+win(RX,TOP,RW,RH,TERM_R)+win(RX,TOP+RH+M,RW,HA-RH-M,rmpc(),True)+bar()
open("rmpc.html","w").write(page("D13 rmpc",RM,"wave"))

# ---- wallpapers: rofi, compact grid, no field; the chosen tile lit, others dim ----
WALLS=[("wave","the great wave"),("kanbara","evening snow"),("annunciation","annunciation"),("tempest","the tempest"),("venus","birth of venus")]
tiles="".join(f'<img src="wall/{f}.jpg" style="width:128px;height:72px;object-fit:cover;display:block;{"outline:1px solid var(--ink);outline-offset:3px" if i==1 else "opacity:.45"}">' for i,(f,n) in enumerate(WALLS))
WPW=5*128+4*12+2*16+2; WPH=20+72+12+20+12+2   # top 20: the chosen tile's ring (4px out) lands 16 from the frame
WP=panel(WPW,WPH,f'<div style="padding:20px 16px 0;display:grid;grid-template-columns:repeat(5,128px);gap:12px">{tiles}</div><div style="text-align:center;font-family:var(--ui);font-size:13px;line-height:20px;color:var(--ink);margin-top:12px">evening snow</div>')
open("wallpapers.html","w").write(page("D13 wallpapers",D+WP,"wave"))

# ---- lock: compact, squarer, translucent; * characters (gtklock layout file sets invisible-char) ----
KAFKA='A cage went in search of a bird.'
def lock(n,wall="annunciation",wrong=False):
    W,Hh=200,40
    bd="rgba(245,142,132,.85)" if wrong else ("rgba(243,116,32,.85)" if n else "rgba(235,211,162,.22)")
    if wrong: inner='<span style="font-family:var(--ui);font-size:13px;color:var(--red)">not quite. again?</span>'
    elif n: inner=f'<span style="font-family:var(--ui);font-size:22px;letter-spacing:4px;color:var(--ink);line-height:1;position:relative;top:4px">{"*"*n}</span><i class="caret" style="margin-left:2px"></i>'
    else: inner='<span style="font-family:var(--ui);font-size:13px;color:var(--muted)">password</span>'
    line=f'<div style="position:absolute;left:0;right:0;top:{520-16-20+1}px;text-align:center;font-family:var(--ui);font-size:15px;line-height:20px;color:var(--muted)">{KAFKA}</div>'
    return page("D13 lock",'<div style="position:absolute;inset:0;background:rgba(17,19,20,.5)"></div>'+line+f'<div style="position:absolute;left:{(1920-W)//2}px;top:{540-Hh//2}px;width:{W}px;height:{Hh}px;border-radius:{Hh//2}px;border:1px solid {bd};background:rgba(17,19,20,.38);display:flex;align-items:center;justify-content:center">{inner}</div>',wall)
open("lock-waiting.html","w").write(lock(0)); open("lock-typing.html","w").write(lock(7))
# ---- learning site: bigger ----
# logo: Void Linux's official mark (void-linux.github.io assets/img/voidlogo.png), recoloured by recolor_logo.py
def lhead(c): return f'<div style="position:absolute;left:0;top:0;width:1920px;height:72px;border-bottom:1px solid var(--line);display:grid;grid-template-columns:1fr auto 1fr;align-items:center;padding:0 64px"><span class="cap">learn</span>{c}<span class="cap" style="text-align:right">wed 16/12</span></div>'
DAY='<span style="display:grid;grid-template-columns:120px 64px 120px;align-items:center;gap:24px"><i style="height:1px;background:var(--line-strong)"></i><span style="display:grid;justify-items:center"><span class="cap" style="font-size:11px;line-height:14px;padding-left:.16em">day</span><span class="mono" style="font-size:24px;font-weight:500;line-height:30px">12</span></span><i style="height:1px;background:var(--line-strong)"></i></span>'
def orow(t,st=""):
    return f'<div style="height:40px;display:flex;align-items:center;padding:0 12px;font-size:17px;{"color:var(--ink);font-weight:500" if st=="now" else ("color:var(--faint)" if st=="done" else "color:var(--muted)")}">{t}</div>'
LEFT=f'<aside style="position:absolute;left:216px;top:136px;width:256px"><div class="cap" style="padding:0 12px 12px">today · 12 of 163</div>{orow("What a service is","done")}{orow("Services with runit","now")}{orow("Logs with svlogd")}{orow("Loops in Python")}<div class="cap" style="padding:32px 12px 12px">review</div>{orow("3 cards waiting")}</aside>'
RIGHT=f'<aside style="position:absolute;left:1448px;top:136px;width:256px"><div class="cap" style="padding:0 12px 12px">on this page</div>{orow("The idea")}{orow("The commands","now")}{orow("Exercise")}{orow("Mistakes")}<div class="cap" style="padding:32px 12px 12px">also today</div>{orow("Typing · stage 3")}{orow("Chess · forks")}</aside>'
MAIN=f'''<main style="position:absolute;left:536px;top:136px;width:848px">
<div class="cap">part 1 · the system</div>
<h1 style="font-family:var(--plex);font-size:48px;line-height:56px;font-weight:500;letter-spacing:-.01em;margin:16px 0 28px">Services with runit</h1>
<p style="font-size:20px;line-height:36px;max-width:680px;color:var(--bwhite)">On Void, a service is a folder. runit starts everything linked into <span class="mono" style="font-size:18px;color:var(--bwhite);white-space:nowrap">/var/service</span> and brings it back if it stops. On is one link; off is removing it.</p>
<div style="margin-top:32px;border:1px solid var(--line);background:var(--sunk)"><div style="height:36px;display:flex;align-items:center;justify-content:space-between;padding:0 20px;border-bottom:1px solid var(--line)"><span class="cap" style="color:var(--faint)">bash</span><span class="cap" style="color:var(--faint)">copy</span></div>
<pre class="mono" style="font-size:17px;line-height:30px;padding:20px 24px">sudo ln -s /etc/sv/dhcpcd /var/service/
sv status dhcpcd
<span style="color:var(--muted)">run: dhcpcd: (pid 812) 4s</span></pre></div>
<div style="margin-top:48px;display:grid;grid-template-columns:1fr auto 1fr;gap:20px;align-items:center"><i style="height:1px;background:var(--line)"></i><span class="cap" style="padding-left:.16em">exercise</span><i style="height:1px;background:var(--line)"></i></div>
<p style="font-size:20px;line-height:36px;margin-top:24px;max-width:680px;color:var(--bwhite)">Stop dhcpcd for a moment, then start it again.</p>
<div style="margin-top:24px;border:1px solid var(--line-strong);background:var(--sunk)"><div style="height:36px;display:flex;align-items:center;justify-content:space-between;padding:0 20px;border-bottom:1px solid var(--line)"><span class="cap" style="color:var(--ink)">answer</span><span class="cap" style="color:var(--faint)">space hides</span></div>
<pre class="mono" style="font-size:17px;line-height:30px;padding:20px 24px">sudo sv down dhcpcd
sudo sv up dhcpcd</pre></div>
<div style="margin-top:24px;display:grid;grid-template-columns:1fr 1fr;gap:16px"><span style="height:52px;display:flex;align-items:center;justify-content:center;border:1px solid var(--ink);font-size:17px;color:var(--ink);font-weight:500">Had it</span><span style="height:52px;display:flex;align-items:center;justify-content:center;border:1px solid var(--line-strong);font-size:17px;color:var(--muted)">Missed it</span></div></main>'''
open("learn.html","w").write(page("D6 learn",lhead(DAY)+LEFT+MAIN+RIGHT))

# ---- typing (bigger) ----
TXT="the quick brown fox jumps over the lazy dog while the night stays quiet and the keys rest"
dn=31
typed="".join(f'<span style="color:{"var(--red)" if k==12 else "var(--ink)"};{"text-decoration:underline;text-underline-offset:6px" if k==12 else ""}">{H.escape(c)}</span>' for k,c in enumerate(TXT[:dn]))
rest="".join(f'<span style="color:var(--faint)">{c}</span>' for c in TXT[dn+1:])
def stat(v,l,dim=False): return f'<div style="display:grid;justify-items:center;gap:8px"><span class="mono" style="font-size:56px;line-height:64px;font-weight:500;color:{"var(--muted)" if dim else "var(--ink)"}">{v}</span><span class="cap" style="padding-left:.16em">{l}</span></div>'
TY=lhead(DAY)+f'''<div style="position:absolute;left:0;right:0;top:160px;text-align:center"><span class="cap" style="padding-left:.16em">typing · stage 3 · home row and top row</span></div>
<div style="position:absolute;left:{(1920-1200)//2}px;top:280px;width:1200px;font-family:var(--mono);font-size:40px;line-height:68px;text-align:center">{typed}<span style="color:var(--ink);box-shadow:inset 0 -3px 0 var(--accent)">{TXT[dn]}</span>{rest}</div>
<div style="position:absolute;left:{(1920-722)//2}px;top:560px;width:722px;display:grid;grid-template-columns:1fr 1px 1fr 1px 1fr;align-items:center">{stat("62","words a minute")}<i style="height:80px;background:var(--line)"></i>{stat("97<span style=&quot;font-size:28px;color:var(--muted)&quot;>%</span>","accuracy")}<i style="height:80px;background:var(--line)"></i>{stat("2:14","time")}</div>
<div style="position:absolute;left:0;right:0;top:800px;text-align:center"><span class="cap" style="color:var(--faint);padding-left:.16em">esc pause · tab restart</span></div>'''
open("typing.html","w").write(page("D13 typing",TY))

# ---- chess (bigger: 96px squares) ----
FEN="r1bqkbnr/pppp1ppp/2n5/4p2Q/2B1P3/8/PPPP1PPP/RNB1K1NR"
bd=[]
for r in FEN.split("/"):
    rr=[]
    for ch in r: rr+= [None]*int(ch) if ch.isdigit() else [ch]
    bd.append(rr)
PIECESET="chessnut"
def piece(p,set_=None,size=88):
    s=set_ or PIECESET; name=("w" if p.isupper() else "b")+p.upper()
    svg=piece_svg(s,name)
    return svg.replace("<svg ",f'<svg width="{size}" height="{size}" style="display:block" ',1)
sq=104; B=sq*8; bx=(1920-B)//2; by=72+(1080-72-B)//2
cells=""
for y in range(8):
    for x in range(8):
        p=bd[y][x]; light=(x+y)%2==0
        bg="var(--band)" if light else "var(--surface)"
        if (y,x) in [(3,7),(7,3)]: bg="var(--line)"
        ring="box-shadow:inset 0 0 0 2px var(--ink);" if (y,x)==(1,6) else ""
        dot='<i style="width:16px;height:16px;border-radius:50%;background:var(--muted)"></i>' if (y,x) in [(2,6),(3,6)] else ""
        cells+=f'<div style="width:{sq}px;height:{sq}px;background:{bg};display:flex;align-items:center;justify-content:center;{ring}">{piece(p) if p else dot}</div>'
CH=lhead(DAY)+f'''<div style="position:absolute;left:{bx}px;top:{by}px;width:{B}px;height:{B}px;display:grid;grid-template-columns:repeat(8,{sq}px)">{cells}</div>
<div class="mono" style="position:absolute;left:{bx}px;top:{by+B+8}px;width:{B}px;display:grid;grid-template-columns:repeat(8,1fr);text-align:center;font-size:13px;color:var(--muted)">{"".join(f"<span>{c}</span>" for c in "abcdefgh")}</div>
<div class="mono" style="position:absolute;left:{bx-28}px;top:{by}px;display:grid;font-size:13px;color:var(--muted)">{"".join(f'<span style="height:{sq}px;line-height:{sq}px">{8-i}</span>' for i in range(8))}</div>
<aside style="position:absolute;left:{bx+B+64}px;top:{by}px;width:300px"><div class="cap" style="margin-bottom:16px">week 2 · defending f7</div><div style="font-size:20px;line-height:32px">Black to move. White threatens Qxf7, mate. Find a move that stops it.</div>
<div class="mono" style="margin-top:28px;font-size:17px;line-height:30px;color:var(--muted)">1. e4  e5<br>2. Bc4 Nc6<br>3. Qh5 <span style="color:var(--ink)">?</span></div>
<div style="margin-top:28px;height:52px;box-sizing:border-box;padding-bottom:2px;border:1px solid var(--line-strong);display:flex;align-items:center;justify-content:center;font-size:17px;color:var(--muted)">Show the answer</div></aside>
<aside style="position:absolute;left:{bx-64-28-300}px;top:{by}px;width:300px"><div class="cap" style="padding:0 12px 12px">chess · you play black</div>{orow("Lesson")}{orow("Puzzle 3 of 5","now")}{orow("Game vs engine · level 4")}{orow("Review last game")}</aside>'''
open("chess.html","w").write(page("D13 chess",CH))

# ---- thunar ----
def ftile(n,sel=False): return f'<div style="display:grid;justify-items:center;gap:8px;padding:12px 4px;{"" if sel else "opacity:.55"}"><img src="{FOLDER}" width="56" height="56"><span style="font-size:13px;color:{"var(--ink)" if sel else "var(--muted)"}">{n}</span></div>'
side=lambda t,s=False:f'<div class="row{" sel" if s else ""}" style="height:32px"><span>{t}</span></div>'
TH_IN=f'''<div style="position:absolute;inset:0;display:grid;grid-template-columns:208px 1fr;grid-template-rows:40px 1fr 32px">
<div style="grid-column:1/3;display:flex;align-items:center;gap:8px;padding:0 12px 4px;border-bottom:1px solid var(--line);font-size:13px"><span style="color:var(--faint)">~</span><span style="color:var(--faint)">/</span><span style="color:var(--muted)">repos</span><span style="color:var(--faint)">/</span><span>dots</span></div>
<div style="border-right:1px solid var(--line);padding:8px 0"><div class="cap" style="height:32px;display:flex;align-items:center;padding:0 12px;color:var(--faint)">places</div>{side("Home")}{side("Downloads")}{side("repos",True)}{side("Music")}{side("Pictures")}<div class="cap" style="height:32px;display:flex;align-items:center;padding:0 12px;margin-top:8px;color:var(--faint)">drives</div>{side("backup · 931 GB")}</div>
<div style="padding:16px;display:grid;grid-template-columns:repeat(auto-fill,112px);gap:8px;align-content:start">{ftile("config",True)}{ftile("notes")}{ftile("wallpapers")}{ftile("sway")}{ftile("waybar")}{ftile("rofi")}</div>
<div style="grid-column:1/3;border-top:1px solid var(--line);display:flex;align-items:center;justify-content:space-between;padding:0 12px 2px"><span style="font-size:13px;color:var(--faint)">6 folders</span><span style="font-size:13px;color:var(--faint)">config selected</span></div></div>'''
open("thunar.html","w").write(page("D13 thunar",win(M,TOP,LW,HA,herdr())+win(RX,TOP,RW,HA,TH_IN,True).replace('class="win f"','class="win f gtk"')+bar(),"wave"))

# ---- grub ----
GH=2+16+32*3
GR=f'<img src="logo/voidlogo-enso.png" style="position:absolute;left:{(1920-58)//2}px;top:{(1080-GH)//2-24-48}px;width:58px;height:48px;object-fit:contain;display:block"><div class="panel" style="left:{(1920-400)//2}px;top:{(1080-GH)//2}px;width:400px;height:{GH}px"><div class="list">{row("Void Linux","",True)}{row("Void Linux · previous kernel")}{row("Firmware settings")}</div></div><div style="position:absolute;left:0;right:0;top:{(1080+GH)//2+15}px;text-align:center"><span class="mono" style="font-size:11px;color:var(--faint)">enter start · ↑↓ choose · 5 s</span></div>'
open("grub.html","w").write(page("D13 grub",GR))



# ---- piece sets comparison ----
def mini(set_,sq2=50):
    c=""
    for y in range(8):
        for x in range(8):
            p=bd[y][x]; bg="var(--band)" if (x+y)%2==0 else "var(--surface)"
            if (y,x) in [(3,7),(7,3)]: bg="var(--line)"
            c+=f'<div style="width:{sq2}px;height:{sq2}px;background:{bg};display:flex;align-items:center;justify-content:center">{piece(p,set_,round(sq2*0.86)) if p else ""}</div>'
    return f'<div style="display:grid;grid-template-columns:repeat(8,{sq2}px)">{c}</div>'
SETS=[("chessnut","Chessnut · Alexis Luengas · Apache 2.0",True),("spatial","Spatial · Maurizio Monge · MIT",False),("firi","Firi · James Faure · CC BY 4.0",False),("shapes","Shapes · flugsio · CC BY-SA 4.0",False)]
PC='<div style="position:absolute;inset:0;display:grid;grid-template-columns:repeat(4,400px);justify-content:center;align-content:center;gap:48px 40px">'+"".join(f'<div style="display:grid;gap:16px;justify-items:center">{mini(s)}<span class="cap" style="padding-left:.16em;color:{"var(--ink)" if pick else "var(--muted)"}">{t}{" · pick" if pick else ""}</span></div>' for s,t,pick in SETS)+'</div>'
# pieces.html (the piece-set comparison) is retired: Chessnut was chosen; see archive/

# ---- type specimen: 3 UI fonts, 3 terminal fonts ----
UIF=[("Inter","'Inter'","font-inter 4.1 · current agreed"),("IBM Plex Sans","'IBM Plex Sans'","font-ibm-plex-ttf 6.4.0 · round 4"),("Fira Sans","'Fira Sans'","font-fira-otf 4.202 · pick")]
def uicol(name,fam,pkg,pick):
    f=f"font-family:{fam},sans-serif"
    pw="".join(f'<div style="height:30px;display:flex;align-items:center;justify-content:center;font-size:14px;{f};{"color:var(--ink);font-weight:500" if i==0 else "color:var(--faint)"}">{t}</div>' for i,t in enumerate(["Lock","Sleep","Restart","Power off"]))
    gr="".join(f'<div style="height:28px;display:flex;align-items:center;padding:0 12px;font-size:14px;{f};{"color:var(--ink);font-weight:500" if i==0 else "color:var(--faint)"}">{t}</div>' for i,t in enumerate(["Void Linux","Void Linux · previous kernel","Firmware settings"]))
    la="".join(f'<div style="height:30px;display:flex;align-items:center;gap:10px;padding:0 12px;font-size:14px;{f};{"color:var(--ink);font-weight:500" if i==0 else "color:var(--faint)"}"><img src="{icon(ic)}" width="18" height="18" style="{"" if i==0 else "opacity:.6"}">{t}</div>' for i,(t,ic) in enumerate([("Firefox","firefox"),("Files","org.xfce.thunar"),("Steam","steam")]))
    br=f'<div style="height:31px;border:1px solid var(--line);display:flex;align-items:center;justify-content:center;gap:20px;font-size:13px;font-weight:500;{f}"><span>40</span><span>9:41<span style="color:var(--muted)">:07</span> <span style="color:var(--muted)">PM</span></span><span><span style="color:var(--muted)">Wed</span> 16/12</span><span>EN</span></div>'
    box=lambda x,w:f'<div class="panel" style="position:relative;width:{w}px;padding:4px 0">{x}</div>'
    return f'''<section style="display:grid;gap:20px;align-content:start;justify-items:center"><div style="text-align:center"><div style="font-size:28px;{f};font-weight:500;color:{"var(--ink)" if pick else "var(--muted)"}">{name}</div><div class="cap" style="font-size:10px;margin-top:6px;color:{"var(--ink)" if pick else "var(--faint)"}">{pkg}</div></div>
<div style="display:flex;gap:16px;align-items:flex-start">{box(pw,140)}{box(la,200)}</div>{box(gr,340)}<div style="width:420px">{br}</div></section>'''
TMF=[("IBM Plex Mono","'IBM Plex Mono'","current"),("Fira Mono","'Fira Mono'","font-fira-otf · pick"),("Source Code Pro","'Source Code Pro'","font-adobe-source-code-pro")]
def tcol(name,fam,pkg,pick):
    f=f"font-family:{fam},monospace;font-size:13px;line-height:20px"
    return f'''<div style="display:grid;gap:8px;justify-items:center"><div class="win" style="position:relative;width:420px;height:150px;display:grid;grid-template-columns:150px 1fr"><div style="border-right:1px solid var(--line);padding:10px;{f}"><div style="color:var(--faint);font-size:11px;letter-spacing:.12em">SPACES</div><div style="color:var(--ink);font-weight:500">lights</div><div style="color:var(--faint)">main · 2 panes</div><div style="color:var(--muted)">dots</div><div style="color:var(--muted)">learn</div></div><div style="padding:10px;{f};white-space:pre"><span style="color:var(--muted)">lights</span> <span style="color:var(--faint)">main</span> ❯ ls
<span style="color:var(--blue)">config</span>  <span style="color:var(--green)">install.sh</span>
<span style="color:var(--yellow)">a1c9e2f</span> lights follow
0O 1lI {{}} [] =&gt; ~/.config</div></div><span class="cap" style="font-size:10px;color:{"var(--ink)" if pick else "var(--faint)"}">{name} · {pkg}</span></div>'''
SP=f'''<div style="position:absolute;inset:0;padding:40px 56px;display:grid;grid-template-rows:auto auto;gap:40px;align-content:center">
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:40px">{"".join(uicol(n,f,p,i==2) for i,(n,f,p) in enumerate(UIF))}</div>
<div style="display:grid;grid-template-columns:1fr auto 1fr;gap:16px;align-items:center"><i style="height:1px;background:var(--line)"></i><span class="cap" style="padding-left:.16em">terminal · herdr space names render in this font</span><i style="height:1px;background:var(--line)"></i></div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:40px;justify-items:center">{"".join(tcol(n,f,p,i==1) for i,(n,f,p) in enumerate(TMF))}</div></div>'''
# fonts.html (the round-4 Inter/Plex/Fira comparison) is retired: the fonts were decided; see archive/

# ---- parts ----
def cell(inner,label,w=300,pick=False):
    return f'<div style="display:grid;gap:8px;justify-items:center"><div style="width:{w}px;height:33px;border:1px solid var(--line);display:flex;align-items:center;justify-content:center;gap:16px;font-family:var(--mono);font-size:13px;font-weight:500">{inner}</div><span class="cap" style="font-size:10px;color:{"var(--ink)" if pick else "var(--faint)"};padding-left:.16em">{label}{" · pick" if pick else ""}</span></div>'
def grp(t,items): return f'<section style="display:grid;gap:16px;align-content:start"><div style="display:grid;grid-template-columns:1fr auto 1fr;gap:16px;align-items:center"><i style="height:1px;background:var(--line)"></i><span class="cap" style="padding-left:.16em">{t}</span><i style="height:1px;background:var(--line)"></i></div>{"".join(items)}</section>'
lab=lambda x,t:f'<div style="display:grid;gap:8px;justify-items:center">{x}<span class="cap" style="font-size:10px;color:var(--faint);padding-left:.16em">{t}</span></div>'
rel=lambda h:h.replace('class="panel" style="left:','class="panel" style="position:relative;left:').replace('<div style="position:absolute;left:0px;top:0px;width:240px','<div style="position:relative;left:0px;top:0px;width:240px',1)
pebbles=lambda st:f'<div class="ws" style="width:104px">{marks(st)}</div>'
numsw=lambda a:'<span style="display:flex;gap:16px">'+"".join(f'<span style="color:{"var(--ink)" if i==a else "var(--faint)"};{"font-weight:500;text-decoration:underline;text-decoration-color:var(--accent);text-underline-offset:4px;text-decoration-thickness:2px" if i==a else ""}">{n}</span>' for i,n in enumerate("123"))+'</span>'
ensos=lambda a:'<span style="display:flex;gap:10px;align-items:center">'+"".join(f'<i style="width:9px;height:9px;border-radius:50%;box-shadow:inset 0 0 0 {"5px var(--accent)" if i==a else "1.5px var(--muted)"}"></i>' for i in range(3))+'</span>'
G1=grp("workspaces · capsule",[cell(pebbles(("on","occ","empty")),"active · occupied · empty",300),cell(pebbles(("occ","on","empty")),"second active",300),cell(pebbles(("occ","on","urgent")),"urgent ring",300)])
G2=grp("volume · design a",[cell(vol(40),"40"),cell(vol(40,True),"muted"),cell(vol(100),"100")])
G3=grp("brightness · design a",[cell(bright(20),"20"),cell(bright(60),"60"),cell(bright(100),"100")])
G4=grp("media button",[cell(media("pause").replace('<i class="gap"></i>',''),"playing: pause"),cell(media("play").replace('<i class="gap"></i>',''),"stopped: resume"),cell('<span style="color:var(--faint);font-family:var(--ui);font-size:11px">nothing playing: hidden</span>',"none")])
MUTE_ICON='<svg width="40" height="40" viewBox="0 0 40 40" fill="none" stroke="#6d6450" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M8 16 H14 L21 10 V30 L14 24 H8 Z"/><path d="M26 16 L34 24M34 16 L26 24"/></svg>'
LV=dict(W=240,H=48,R=16.5,PAD=20,GAP=10,ICON=26,LINE=2)   # icon slot x 20-39, gap 16 (4pt step), line x 56-219
ICON_FIX={"vol":(-4,0),"sun":(-3,0),"mute":(-3,0)}   # measured corrections (dx,dy), set by chk/lvl.py
def lvl(level,kind="vol",muted=False,x=None,y=None,ix=None):
    W,H,R,PAD,GAP,IC=LV["W"],LV["H"],LV["R"],LV["PAD"],LV["GAP"],LV["ICON"]
    x=(1920-W)//2 if x is None else x; y=810-H//2 if y is None else y
    k="mute" if muted else kind
    svg={"vol":VOL_ICON,"sun":SUN_ICON,"mute":MUTE_ICON}[k].replace('#f5ecc2','#ebd3a2').replace('width="40" height="40"',f'width="{IC}" height="{IC}"')
    dx,dy=ICON_FIX[k]
    lx0=PAD+IC+GAP if ix is None else ix; lx1=W-PAD     # line spans [lx0,lx1)
    ly=(H-LV["LINE"])//2
    fg="var(--faint)" if muted else "var(--ink)"; fill=round((lx1-lx0)*level/100)
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{W}px;height:{H}px;box-sizing:border-box;border:1px solid var(--line-strong);border-radius:{R}px;background:rgba(17,19,20,var(--alpha))">'
            f'<div style="position:absolute;left:{PAD-1+dx}px;top:{(H-IC)//2-1+dy}px;width:{IC}px;height:{IC}px;display:flex">{svg}</div>'
            f'<i style="position:absolute;left:{lx0-1}px;top:{ly-1}px;width:{lx1-lx0}px;height:2px;background:var(--line)"></i>'
            f'<i style="position:absolute;left:{lx0-1}px;top:{ly-1}px;width:{fill}px;height:2px;background:{fg}"></i></div>')
open("osd-volume.html","w").write(page("D13 volume_level",desktop(lvl(40,"vol")),"wave"))
open("osd-brightness.html","w").write(page("D13 brightness_level",desktop(lvl(60,"sun")),"wave"))
open("osd-muted.html","w").write(page("D13 muted_level",desktop(lvl(40,"vol",True)),"wave"))
# states sheet at real size (with a bar sample at the same scale for the radius), then a 3x pixel zoom page
G5=grp("levels · one row, bar corners",[f'<div style="display:grid;gap:16px;justify-items:center">{lab(rel(lvl(40,"vol",False,0,0)),"volume 40")}{lab(rel(lvl(60,"sun",False,0,0)),"brightness 60")}{lab(rel(lvl(40,"vol",True,0,0)),"muted")}</div>'])
G6=grp("notices",[lab(rel(notice("Download finished","void-live-x86_64.iso · 1.1 GB",False,0,0)),"normal"),lab(rel(notice("Disk almost full","4 GB left on /",True,0,0)),"critical")])
G7=grp("power",[lab(f'<div class="panel" style="position:relative;width:160px;height:{8+32*4+2}px">{PW}</div>',"super shift e")])
PARTS=f'''<div style="position:absolute;inset:0;padding:40px 64px;display:grid;grid-template-columns:repeat(3,1fr);gap:56px;align-content:center">
<div style="display:grid;gap:28px;align-content:start">{G1}{G4}</div><div style="display:grid;gap:28px;align-content:start">{G2}{G3}</div><div style="display:grid;gap:28px;align-content:start">{G5}{G6}{G7}</div></div>'''
# parts: the real components, as built, on one sheet (no documentation frames around them)
def cap(t,x,y): return f'<span class="cap" style="position:absolute;left:{x}px;top:{y}px">{t}</span>'
def at_bar(top,**kw): return f'<div style="position:absolute;left:0;top:{top-1043}px;width:1920px;height:1080px">'+bar(**kw)+'</div>'
P=cap("bar",64,64)+at_bar(96)+cap("bar · recording",64,160)+at_bar(192,rec=True)+cap("bar · muted, playback stopped, arabic",64,256)+at_bar(288,muted=True,music="play",ar=True)
P+=cap("level pop-ups",64,368)+lvl(40,"vol",False,64,400)+lvl(60,"sun",False,336,400)+lvl(40,"vol",True,608,400)
P+=cap("notices",64,496)+notice("Download finished","void-live-x86_64.iso · 1.1 GB",False,64,528)+notice("Disk almost full","4 GB left on /",True,416,528)
P+=cap("power",960,368)+'<div style="position:absolute;left:960px;top:400px">'+panel(160,2+16+32*4,PW,0,0).replace('class="panel" style="left:0px;top:0px;','class="panel" style="position:relative;left:0;top:0;')+'</div>'
open("parts.html","w").write(page("D13 parts",P))

# ---- D8: kept friendly line + recording ----
PH=panel(280,37,'<div class="field" style="height:36px;font-size:14px;color:var(--faint)"><i class="caret" style="margin-right:4px;margin-left:0"></i>what now?</div>')
open("launcher-empty.html","w").write(page("D13 launcher_empty",desktop(PH),"wave"))
open("recording.html","w").write(page("D13 recording",desktop("",bar(rec=True)),"wave"))


open("osd-volume.html","w").write(page("D13 volume_level",desktop(lvl(40,"vol")),"wave"))
open("osd-brightness.html","w").write(page("D13 brightness_level",desktop(lvl(60,"sun")),"wave"))
open("osd-muted.html","w").write(page("D13 muted_level",desktop(lvl(40,"vol",True)),"wave"))
# real-size states (with a bar end at the same scale for the radius), then 3x pixel zooms of those pixels
ST=[(40,"vol",False),(60,"sun",False),(40,"vol",True)]
cells="".join(lvl(l,k,m,x=360+i*480,y=300) for i,(l,k,m) in enumerate(ST))
cells+='<div style="position:absolute;left:0;top:-583px;width:1920px;height:1080px">'+bar()+'</div>'
open("osd-states-1x.html","w").write(page("D13 osd_states",cells))
def z(x,y,w,h,s): return f'<div style="width:{w*s}px;height:{h*s}px;overflow:hidden;position:relative"><img src="osd-states-1x.png" style="position:absolute;left:{-x*s}px;top:{-y*s}px;width:{1920*s}px;height:{1080*s}px;image-rendering:pixelated"></div>'
names=["volume 40","brightness 60","muted (40)"]
def cap(t): return f'<span class="cap" style="font-size:10px;color:var(--faint)">{t}</span>'
top="".join(f'<div style="display:grid;gap:8px;justify-items:center">{cap(names[i]+" · real size")}{z(360+i*480-8,300-8,256,64,1)}</div>' for i in range(3))
zs=[(names[i]+" · 3×",360+i*480-4,300-4,248,56) for i in range(3)]+[("bar end · 3× (same corner)",4,456,248,41)]
zoom="".join(f'<div style="display:grid;gap:8px;justify-items:center">{cap(t)}{z(x,y,w,h,3)}</div>' for t,x,y,w,h in zs)
open("osd-compare.html","w").write(page("D13 osd_compare",f'<div style="position:absolute;inset:0;display:grid;gap:24px;align-content:center;justify-content:center"><div style="display:flex;gap:64px;justify-content:center">{top}</div><div style="display:grid;grid-template-columns:repeat(2,744px);gap:16px 32px">{zoom}</div></div>'))

# ---- D10 bar spacing options: real size, then 3x pixel zooms of the same pixels ----
OPTS=[("B","D11 · in 8 · out 32"),("T","D13 · in 8 · out 24")]
b1=""
for i,(o,t) in enumerate(OPTS):
    b1+=f'<div style="position:absolute;left:0;top:{100+i*80-1043}px;width:1920px;height:1080px">'+bar(opt=o,rec=True)+'</div>'
open("bar-options-1x.html","w").write(page("D13 bar_options_1x",b1))
def zb(x,y,w,h,s): return f'<div style="width:{w*s}px;height:{h*s}px;overflow:hidden;position:relative;flex:none"><img src="bar-options-1x.png" style="position:absolute;left:{-x*s}px;top:{-y*s}px;width:{1920*s}px;height:{1080*s}px;image-rendering:pixelated"></div>'
rows=""
for i,(o,t) in enumerate(OPTS):
    y=100+i*80
    tag=' <span style="color:var(--ink)">· my pick</span>' if o==BAR_OPT else ''
    rows+=f'<div style="display:grid;gap:8px"><div class="cap" style="padding-left:8px">{o} · {t}{tag}</div>{zb(0,y-4,1920,41,1)}<div style="display:flex;gap:16px">{zb(4,y,300,33,3)}{zb(1616,y,300,33,3)}</div></div>'
open("bar-options.html","w").write(page("D13 bar_options",f'<div style="position:absolute;left:0;top:0;width:1920px;display:grid;gap:16px;padding-top:16px;justify-items:center">{rows}</div>'))
# measuring page: the lock without its painting, so the line and capsule can be measured from pixels
open("probe-lock.html","w").write(lock(0,wall=None).replace("D13 lock","D13 probe_lock"))
# measuring page: every bar state the system can show, one under another
BS=[("default",{}),("muted",dict(muted=True)),("play",dict(music="play")),("arabic",dict(ar=True)),("vol 100 · bright 100",dict(level=100,bl=100)),("vol 0 · bright 0",dict(level=0,bl=0)),("recording",dict(rec=True)),("nothing playing",dict(music=None))]
bs=""
for i,(t,kw) in enumerate(BS):
    bs+=f'<div style="position:absolute;left:0;top:{40+i*100-1043}px;width:1920px;height:1080px">'+bar(**kw)+'</div>'
open("bar-states.html","w").write(page("D13 bar_states",bs))
