"""Scenery painter for stages. One layer is 750x525 game pixels (950 wide once exported); y counts UP from the bottom, fighters stand on y=21.
Rules: flat tones, black outlines on near things, checker dither between bands, no see-through pixels."""
import math,pngio
W,H,GY=750,525,21; SIDE=100          # each side gets SIDE more pixels when a stage is exported, so a widescreen window never sees past it
K=(12,10,16)
_F="A7E1111117E B7F49494936 C3E41414122 D7F4141221C E7F49494941 F7F09090901 G3E4149497A H7F0808087F I00417F4100 J2040413F01 K7F08142241 L7F40404040 M7F020C027F N7F0408107F O3E4141413E P7F09090906 Q3E4151215E R7F09192946 S4649494931 T01017F0101 U3F4040403F V1F2040201F W3F4038403F X6314081463 Y0708700807 Z6151494543 03E5149453E 100427F4000 24261514946 3214145 4B31 41814127F10 52745454539 63C4A494930 70171090503 83649494936 90649 49291E !00005F0000 .0060600000 -0808080808 '0005030000 $242A7F2A12 ?0201510906 &3649552250 /2010080402 :0036360000 %2313086462 #147F147F14 +08083E0808 [007F414100 ]0041417F00"
FONT={}
for g in _F.replace('3214145 4B31','32141454B31').replace('90649 49291E','9064949291E').split(): FONT[g[0]]=[int(g[1+i*2:3+i*2],16) for i in range(5)]
def mix(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
def dk(c,f=.75): return tuple(int(v*f) for v in c)
def lt(c,f=.25): return mix(c,(255,255,255),f)
class Layer:
    backwards=False      # letters drawn mirrored in place, so that they read normally in the mirrored sides
    def __init__(s,fill=None,w=W,h=H): s.w,s.h=w,h; s.b=[bytearray(bytes((*fill,255))*w if fill else 4*w) for _ in range(h)]; s.clip=None
    def span(s,y,a,b,c):
        y=int(y); a=int(a); b=int(b)
        if s.clip: a=max(a,s.clip[0]); b=min(b,s.clip[2]); 
        if s.clip and not s.clip[1]<=y<s.clip[3]: return
        a=max(a,0); b=min(b,s.w)
        if 0<=y<s.h and b>a: s.b[y][a*4:b*4]=bytes((*c,255))*(b-a) if c else bytes(4*(b-a))
    def px(s,x,y,c): s.span(y,x,x+1,c)
    def get(s,x,y): q=s.b[y][x*4:x*4+4]; return tuple(q[:3]) if q[3] else None
    def rect(s,x,y,w,h,c,ol=None,t=1):
        if ol: s.rect(x,y,w,h,ol); x+=t; y+=t; w-=2*t; h-=2*t
        for q in range(int(y),int(y+h)): s.span(q,x,x+w,c)
    def frame(s,x,y,w,h,c,t=1): s.rect(x,y,w,t,c); s.rect(x,y+h-t,w,t,c); s.rect(x,y,t,h,c); s.rect(x+w-t,y,t,h,c)
    def poly(s,p,c,ol=None,t=1):
        for y in range(int(min(q[1] for q in p)),int(max(q[1] for q in p))+1):
            X=[]; Y=y+.5
            for i in range(len(p)):
                (x1,y1),(x2,y2)=p[i],p[(i+1)%len(p)]
                if (y1<=Y)!=(y2<=Y): X.append(x1+(Y-y1)*(x2-x1)/(y2-y1))
            X.sort()
            for a,b in zip(X[::2],X[1::2]): s.span(y,round(a),round(b),c)
        if ol:
            for i in range(len(p)): s.line(p[i],p[(i+1)%len(p)],ol,t)
    def line(s,a,b,c,t=1):
        n=int(max(abs(b[0]-a[0]),abs(b[1]-a[1])))or 1; o=t//2
        for i in range(n+1):
            x=round(a[0]+(b[0]-a[0])*i/n)-o; y=round(a[1]+(b[1]-a[1])*i/n)-o
            for j in range(t): s.span(y+j,x,x+t,c)
    def ell(s,x,y,rx,ry=None,c=None,ol=None,t=1):
        ry=rx if ry is None else ry
        if ol: s.ell(x,y,rx,ry,ol); rx-=t; ry-=t
        for q in range(int(y-ry),int(y+ry)+1):
            k=1-((q+.5-y)/ry)**2 if ry>0 else -1
            if k>0: d=rx*math.sqrt(k); s.span(q,round(x-d),round(x+d),c)
    def ring(s,x,y,rx,ry,c,t=2,a0=0,a1=360):
        n=int(6.3*max(rx,ry)*(a1-a0)/360)+8
        for i in range(n+1): a=math.radians(a0+(a1-a0)*i/n); s.rect(round(x+rx*math.cos(a))-t//2,round(y+ry*math.sin(a))-t//2,t,t,c)
    def bands(s,y0,y1,cols,x0=0,x1=None,d=5):
        """vertical colour steps, bottom colour first, with a checker seam"""
        x1=s.w if x1 is None else x1; n=len(cols); h=(y1-y0)/n
        for i,c in enumerate(cols):
            a=int(y0+i*h); b=int(y0+(i+1)*h); s.rect(x0,a,x1-x0,b-a,c)
            if i:
                for q in range(a-d,a):
                    e=a-q
                    for x in range(x0+((q&1) if e<4 else (q&1)*2),x1,2 if e<4 else 4): s.px(x,q,c)
    def dither(s,x,y,w,h,c,step=2,on=None):
        for q in range(int(y),int(y+h)):
            for x_ in range(int(x)+((q//1)%2)*(step//2),int(x+w),step):
                if 0<=x_<s.w and 0<=q<s.h and (on is None or s.get(x_,q) in on): s.px(x_,q,c)
    def tint(s,x,y,w,h,f,only=None,to=None):
        """multiply (or pull toward a colour) what is already there"""
        for q in range(max(0,int(y)),min(s.h,int(y+h))):
            r=s.b[q]; cache={}
            for i in range(max(0,int(x))*4,min(s.w,int(x+w))*4,4):
                if r[i+3]:
                    k=bytes(r[i:i+3]); v=cache.get(k)
                    if v is None: v=cache[k]=bytes(min(255,int(z*f)) for z in k) if to is None else bytes(mix(tuple(k),to,f))
                    r[i:i+3]=v
    def tpoly(s,p,f,to=None):
        m=Layer(w=s.w,h=s.h); m.poly(p,(1,1,1))
        for y in range(max(0,int(min(q[1] for q in p))),min(s.h,int(max(q[1] for q in p))+1)):
            r=m.b[y]; a=None
            for x in range(s.w+1):
                on=x<s.w and r[x*4+3]
                if on and a is None: a=x
                elif not on and a is not None: s.tint(a,y,x-a,1,f,to=to); a=None
    def text(s,x,y,t,c,k=1,ol=None,sp=1,kv=None):
        """5x7 letters, x,y = lower left; returns the width"""
        kv=kv or k; w=len(t)*(5+sp)*k-sp*k
        for pas in ((ol,c) if ol else (c,)):
            X=x
            for ch in (t.upper()[::-1] if s.backwards else t.upper()):
                g=FONT.get(ch,[0]*5); g=g[::-1] if s.backwards else g
                for i in range(5):
                    for j in range(7):
                        if g[i]>>j&1:
                            if pas is ol and ol: s.rect(X+i*k-1,y+(6-j)*kv-1,k+2,kv+2,ol)
                            else: s.rect(X+i*k,y+(6-j)*kv,k,kv,c)
                X+=(5+sp)*k
        return w
    def ctext(s,x,y,t,c,k=1,ol=None,sp=1,kv=None): s.text(int(x-(len(t)*(5+sp)*k-sp*k)/2),y,t,c,k,ol,sp,kv)
    def paste(s,o,x,y,flip=False):
        for j in range(o.h):
            for i in range(o.w):
                q=o.b[j][(o.w-1-i if flip else i)*4:(o.w-1-i if flip else i)*4+4]
                if q[3]: s.px(x+i,y+j,tuple(q[:3]))
    def edge(s,c=K):
        """black line round everything drawn so far"""
        o=[bytes(r) for r in s.b]
        for y in range(s.h):
            for x in range(s.w):
                if not o[y][x*4+3] and any(0<=x+i<s.w and 0<=y+j<s.h and o[y+j][(x+i)*4+3] for i,j in((1,0),(-1,0),(0,1),(0,-1))): s.px(x,y,c)
    def widen(s,o,n=SIDE):
        """n more pixels on both sides, folded over from o: the same layer with its letters backwards"""
        q=Layer(w=s.w+2*n,h=s.h); m=lambda r,a,b: b''.join(bytes(r[i*4:i*4+4]) for i in range(b-1,a-1,-1)); q.b=[bytearray(m(k,0,n)+bytes(r)+m(k,s.w-n,s.w)) for r,k in zip(s.b,o.b)]; return q
    def crop(s):
        ys=[y for y in range(s.h) if any(s.b[y][3::4])]; xs=[x for x in range(s.w) if any(s.b[y][x*4+3] for y in ys)]; a,b,c,d=min(xs),min(ys),max(xs)+1,max(ys)+1
        o=Layer(w=c-a,h=d-b); o.b=[bytearray(s.b[y][a*4:c*4]) for y in range(b,d)]; return o,a,b
    def save(s,p): pngio.write(p,s.w,s.h,b''.join(bytes(r) for r in reversed(s.b)))
def floor(L,top,c1,c2,line,vx=375,vy=230,rows=(0,9,20,33,46,57),gap=46,checker=False):
    """a floor in perspective: boards or checker tiles running to a vanishing point"""
    R=[r for r in rows if r<top]+[top]
    for k in range(len(R)-1):
        for y in range(R[k],R[k+1]):
            f=(vy-y)/vy; L.span(y,0,L.w,c1)
            if checker:
                n=int(L.w/2/(gap*f))+3
                for i in range(-n,n):
                    if (i+k)&1: L.span(y,round(vx+i*gap*f),round(vx+(i+1)*gap*f),c2)
            elif k&1: L.span(y,0,L.w,c2)
    if line:
        for r in R[1:-1]: L.span(r,0,L.w,line)
        for i in range(-24,25): L.line((vx+i*gap,0),(vx+i*gap*(vy-top)/vy,top-1),line)
