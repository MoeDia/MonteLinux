import re,os
INK="#ebd3a2";GROUND="#111314";MUTED="#aa9977"
def lum(h):
    h=h.lstrip("#")
    if len(h) in (3,4): h="".join(c*2 for c in h[:3])
    h=h[:6]
    r,g,b=(int(h[i:i+2],16)/255 for i in (0,2,4)); return .2126*r+.7152*g+.0722*b
def recolor(svg,white):
    body=INK if white else MUTED
    def col(m):
        v=m.group(0)
        if v.startswith("url("): return body
        if v.lower() in ("none","currentcolor","transparent"): return v
        try: L=lum(v)
        except Exception: return v
        if white: return INK if L>0.45 else GROUND
        else: return GROUND if L>0.45 else MUTED
    svg=re.sub(r'url\(#[^)]*\)|#[0-9a-fA-F]{3,8}\b|\bwhite\b|\bblack\b',lambda m: col(re.match(r'.*',{'white':'#ffffff','black':'#000000'}.get(m.group(0),m.group(0))) ) if True else m.group(0),svg)
    svg=re.sub(r'<\?xml[^>]*>','',svg)
    svg=svg.replace('<svg ',f'<svg fill="{GROUND if white else MUTED}" ',1)
    svg=re.sub(r'style="color-scheme:light only"','',svg)
    return svg
def load(s,p):
    t=open(f"pieces/{s}/w{p[1]}.svg").read()  # black pieces reuse the outline geometry of the white set
    t=recolor(t,p[0]=="w")
    # give each a unique id namespace to avoid clashes
    t=re.sub(r'id="([^"]+)"',lambda m:f'id="{s}{p}{m.group(1)}"',t)
    t=re.sub(r'#([A-Za-z][\w-]*)\)',lambda m:f'#{s}{p}{m.group(1)})',t)
    t=re.sub(r'(xlink:href|href)="#([^"]+)"',lambda m:f'{m.group(1)}="#{s}{p}{m.group(2)}"',t)
    return t
