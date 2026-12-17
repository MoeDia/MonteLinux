import struct,zlib,sys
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
w,h,bpp,R=load(sys.argv[1]); Y0,Y1=int(sys.argv[2]),int(sys.argv[3])
px=lambda x,y:R[y][x*bpp:x*bpp+3]
ink=lambda x,y:sum(px(x,y))-(0x11+0x13+0x14)>90
cols=[x for x in range(30,1890) if any(ink(x,y) for y in range(Y0,Y1))]
runs=[];s=cols[0];p=cols[0]
for x in cols[1:]:
    if x-p>6: runs.append((s,p));s=x
    p=x
runs.append((s,p))
print("rows",Y0,"-",Y1-1,"centre",(Y0+Y1-1)/2)
for a,b in runs:
    ys=[y for y in range(Y0,Y1) if any(ink(x,y) for x in range(a,b+1))]
    print(f"x {a:4d}-{b:4d}  y {min(ys)}-{max(ys)}  centre {(min(ys)+max(ys))/2:.1f}")
# frame rows
col=[sum(px(960,y)) for y in range(1030,1080)]
print("x=960 column brightness rows 1030-1079:",[ (1030+i) for i,v in enumerate(col) if v>130])
