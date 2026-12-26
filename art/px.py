"""Tiny pixel-art rig: parts are drawn back to front, each with the game's black
outline and hard two-tone shading. No anti-aliasing, no semi-transparency."""
import math, struct, zlib
K=(0,0,0)
def rgb(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
class Cv:
    body=None; far=None; soft=False      # filled in while a figure is being drawn: see body.torso_on
    def __init__(s,w,h): s.w,s.h,s.p=w,h,{}
    def part(s,mask,base,shade=None,sh=(2,-1),hi=None,hs=(-2,1),line=True):
        """fill mask; outline it in black; shade the back/under side, highlight the front/top"""
        if line:
            for (x,y) in mask:
                for d in ((1,0),(-1,0),(0,1),(0,-1)):
                    q=(x+d[0],y+d[1])
                    if q not in mask: s.p[q]=K
        for (x,y) in mask:
            c=base
            if shade and (x-sh[0],y-sh[1]) not in mask: c=shade
            elif hi and (x-hs[0],y-hs[1]) not in mask: c=hi
            s.p[(x,y)]=c
    def dots(s,pts,c):
        for q in pts: s.p[q]=c
    def art(s,x0,y0,rows,pal):
        w={len(r) for r in rows}; assert len(w)==1,('ragged rows',[len(r) for r in rows])
        m={(x0+i,y0+j) for j,r in enumerate(rows) for i,ch in enumerate(r) if ch!='.'}
        for (x,y) in m:
            for d in ((1,0),(-1,0),(0,1),(0,-1)):
                q=(x+d[0],y+d[1])
                if q not in m: s.p[q]=K
        for (x,y) in m: s.p[(x,y)]=pal[rows[y-y0][x-x0]]
    def outer(s):
        """the game's silhouettes carry a heavier outside line than the inside ones"""
        add=set()
        for (x,y) in s.p:
            for d in ((1,0),(-1,0),(0,1),(0,-1)):
                q=(x+d[0],y+d[1])
                if q not in s.p: add.add(q)
        for q in add: s.p[q]=K
def poly(*pts):
    m=set(); ys=[p[1] for p in pts]
    for y in range(int(min(ys)),int(max(ys))+1):
        xs=[]; yy=y+.5
        for (x1,y1),(x2,y2) in zip(pts,pts[1:]+pts[:1]):
            if (y1<=yy<y2) or (y2<=yy<y1): xs.append(x1+(yy-y1)*(x2-x1)/(y2-y1))
        xs.sort()
        for a,b in zip(xs[::2],xs[1::2]):
            for x in range(math.ceil(a-.5),math.ceil(b-.5)): m.add((x,y))
    return m
def ell(cx,cy,rx,ry):
    return {(x,y) for x in range(int(cx-rx)-1,int(cx+rx)+2) for y in range(int(cy-ry)-1,int(cy+ry)+2) if ((x+.5-cx)/rx)**2+((y+.5-cy)/ry)**2<=1}
def cap(a,b,r1,r2=None):
    r2=r1 if r2 is None else r2; m=set(); (ax,ay),(bx,by)=a,b; L=(bx-ax)**2+(by-ay)**2 or 1; R=max(r1,r2)+1
    for x in range(int(min(ax,bx)-R),int(max(ax,bx)+R)+1):
        for y in range(int(min(ay,by)-R),int(max(ay,by)+R)+1):
            px,py=x+.5,y+.5; t=max(0,min(1,((px-ax)*(bx-ax)+(py-ay)*(by-ay))/L)); r=r1+(r2-r1)*t
            if (px-ax-t*(bx-ax))**2+(py-ay-t*(by-ay))**2<=r*r: m.add((x,y))
    return m
def line(a,b):
    n=int(max(abs(b[0]-a[0]),abs(b[1]-a[1]))) or 1
    return [(round(a[0]+(b[0]-a[0])*i/n),round(a[1]+(b[1]-a[1])*i/n)) for i in range(n+1)]
def png(path,w,h,get):
    raw=b''.join(b'\0'+b''.join(bytes(get(x,y)) for x in range(w)) for y in range(h))
    ch=lambda t,d: struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
    open(path,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,h,8,6,0,0,0))+ch(b'IDAT',zlib.compress(raw,9))+ch(b'IEND',b''))
