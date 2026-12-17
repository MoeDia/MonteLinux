import struct,zlib,sys,json
def load(p):
    d=open(p,'rb').read();i=8;dat=b''
    while i<len(d):
        l=struct.unpack('>I',d[i:i+4])[0];t=d[i+4:i+8];c=d[i+8:i+8+l]
        if t==b'IHDR': w,h=struct.unpack('>II',c[:8]);ct=c[9]
        if t==b'IDAT': dat+=c
        i+=12+l
    raw=zlib.decompress(dat);bpp=4 if ct==6 else 3;st=w*bpp;prev=bytearray(st);rows=[];o=0
    for y in range(h):
        f=raw[o];line=bytearray(raw[o+1:o+1+st]);o+=1+st
        if f:
            for x in range(st):
                a=line[x-bpp] if x>=bpp else 0;b=prev[x];c2=prev[x-bpp] if x>=bpp else 0
                if f==1:line[x]=(line[x]+a)&255
                elif f==2:line[x]=(line[x]+b)&255
                elif f==3:line[x]=(line[x]+(a+b)//2)&255
                elif f==4:
                    pa=abs(b-c2);pb=abs(a-c2);pc=abs(a+b-2*c2);line[x]=(line[x]+(a if pa<=pb and pa<=pc else (b if pb<=pc else c2)))&255
        prev=line;rows.append(line)
    return w,h,bpp,rows
def bbox(R,bpp,col,region,tol=6):
    x0,y0,x1,y1=region;xs=[];ys=[]
    for y in range(y0,y1):
        r=R[y]
        for x in range(x0,x1):
            if abs(r[x*bpp]-col[0])<=tol and abs(r[x*bpp+1]-col[1])<=tol and abs(r[x*bpp+2]-col[2])<=tol: xs.append(x);ys.append(y)
    if not xs: return None
    return min(xs),min(ys),max(xs),max(ys)
if __name__=="__main__":
    LS=(0x52,0x4d,0x3f);AC=(0xf3,0x74,0x20)
    spec={ # screen: (colour, region, expected centre)
     "launcher":(LS,(500,150,1420,900),(959.5,523.0)),"calc":(LS,(500,150,1420,900),(959.5,523.0)),"clipboard":(LS,(500,150,1420,900),(959.5,523.0)),
     "power":(LS,(700,200,1220,860),(959.5,523.0)),"wallpapers":(LS,(500,300,1420,760),(959.5,523.0)),"bluetooth":(AC,(600,300,1320,760),(959.5,523.0)),
     "osd-volume":(LS,(800,700,1120,920),(959.5,None)),"osd-brightness":(LS,(800,700,1120,920),(959.5,None)),"grub":(LS,(600,400,1320,700),(959.5,539.5)),
    }
    out={}
    for s,(col,reg,exp) in spec.items():
        w,h,bpp,R=load(f"{s}.png"); b=bbox(R,bpp,col,reg)
        if b is None: out[s]="no frame found"; continue
        cx=(b[0]+b[2])/2; cy=(b[1]+b[3])/2
        out[s]=dict(frame=b,centre=(cx,cy),expected=exp,dx=cx-exp[0],dy=(cy-exp[1]) if exp[1] else None)
    if __name__=="__main__": print(json.dumps(out,indent=0))
