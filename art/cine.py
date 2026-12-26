"""Shared kit for the full-screen ultimates: 300x178, 60 ticks a second. A scene is a list of (draw, ticks)."""
import math,random,sys,os
from body import *; from human import D; import bodies, dunk as U, scene as SC, cast1, cast2, slot
from slot import foe,mono,over,shake,push,slotted
from dunk import W,H,FL,fill,dither,streaks,radial,flame,boom,dust,bars,glass,HOT
A={n:C() for n,C in {**cast1.CAST,**cast2.CAST}.items()}; MV={n:a.moves() for n,a in A.items()}
class Scene(list):
    marks=None
    def mark(s): s.marks=(s.marks or [])+[len(s)]
    def run(s,n,t,f):          # n drawings; f(v,i)
        s.mark()
        for i in range(n): s.append(((lambda v,i=i,f=f:f(v,i)),t[i%len(t)] if isinstance(t,(list,tuple)) else t))
    def one(s,t,f): s.mark(); s.append(((lambda v:f(v)),t))
def draw(n,P,k=2,fx=1,at=(0,0)):
    t=Cv(1,1); A[n].figure({**(dict(near=(-6,0),far=(6,0),na=(-10,10),fa=(10,10)) if hasattr(A[n],'drawarm') else {}),**P},t,at,k,fx,g=False); t.outer(); return t
def shade(t,col): col=c(col); t.p={q:col for q in t.p}
def put(v,n,P,x,y,k=2,fx=1,col=None,rim=None,rd=(-1,-1),fn=None):      # stand a fighter with the feet on row y
    t=draw(n,P,k,fx); low=max(b for _,b in t.p)
    if col: tint(t,col,rim,rd)
    if fn: fn(t)
    over(v,t,x,y-low); return t
def tint(t,col,rim=None,rd=(-1,-1),w=2):    # a silhouette with light on one edge
    S=set(t.p); a=c(col); b=c(rim) if rim else a; t.p={(x,y):(b if rim and (x+rd[0]*w,y+rd[1]*w) not in S else a) for x,y in S}
def head(v,n,P,cx,cy,k=6,fx=1,fn=None):      # close-up: put the middle of the head at cx,cy
    a=A[n]; nx,ny=getattr(a,'neck',(0,-12)); t=draw(n,P,k,fx,(cx-nx*k*fx,cy-(ny-10)*k)); t.p={q:p for q,p in t.p.items() if -2<=q[0]<W+2 and -2<=q[1]<H+2}
    if fn: fn(t)
    over(v,t); return t
def grad(v,cols,y0=0,y1=H):
    n=len(cols); 
    for i,s in enumerate(cols): a,b=y0+(y1-y0)*i//n,y0+(y1-y0)*(i+1)//n; fill(v,s,0,a,W,b); i and dither(v,cols[i-1],a,3)
def stars(v,seed,n=50,y1=110,cols=('#ffffff','#9c86c8')): r=random.Random(seed); [v.p.__setitem__((r.randrange(W),r.randrange(y1)),c(cols[r.random()<.5])) for _ in range(n)]
def ring(v,x,y,R,w,col,sq=.3):
    o=Pen(v); m=o.ell(x,y,R,R*sq)-(o.ell(x,y,R-w,max(1,R*sq-w*.6)) if R>w else set()); o.part({z for z in m if 0<=z[0]<W and 0<=z[1]<H},col,line=False)
def disc(v,x,y,R,col,ry=None):
    if R<.6: return
    o=Pen(v); o.part({z for z in o.ell(x,y,R,ry or R) if 0<=z[0]<W and 0<=z[1]<H},col,line=False)
def rays(v,cx,cy,n,ang,cols,r0=0):
    for y in range(H):
        for x in range(W):
            d=math.hypot(x-cx,y-cy)
            if d<r0: continue
            k=(math.atan2(y-cy,x-cx)+ang)/(2*math.pi)*n; f=k-math.floor(k); v.p[(x,y)]=c(cols[int(f*len(cols))])
def beam(v,x0,x1,y,h,i,cols,wob=2):          # horizontal beam, widest colour first
    for q,(col,f) in enumerate(zip(cols,(1,.78,.55,.3))):
        for x in range(max(0,int(x0)),min(W,int(x1))):
            a=h*f+math.sin(x*.11+i*1.9+q)*wob*(1-q*.2)+math.sin(x*.043-i*2.6)*wob*.7
            for yy in range(max(0,int(y-a)),min(H,int(y+a)+1)): v.p[(x,yy)]=c(col)
def pillar(v,x,y0,y1,h,i,cols,wob=2):
    for q,(col,f) in enumerate(zip(cols,(1,.78,.55,.3))):
        for y in range(max(0,int(y0)),min(H,int(y1))):
            a=h*f+math.sin(y*.11+i*1.9+q)*wob
            for xx in range(max(0,int(x-a)),min(W,int(x+a)+1)): v.p[(xx,y)]=c(col)
def lerp(a,b,t): a,b=c(a),c(b); return tuple(int(a[j]+(b[j]-a[j])*t+.5) for j in range(3))
DR=__import__('json').load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ref/font/glyphs.json')))
def dtext(v,s,x,y,k,col,center=True):
    """Deltarune's own dialogue font (8bitoperator JVE), pixel for pixel: 8 wide, capitals 10 high"""
    x0=int(x-(len(s)*8-2)*k/2) if center else int(x); fn=col if callable(col) else (lambda r,q=c(col):q)
    for n,ch in enumerate(s):
        for r,row in enumerate(DR.get(ch,[0]*16)):
            for q in range(8):
                if row>>q&1: cl=fn(r); v.p.update({(X,Y):cl for Y in range(int(y)+(r-2)*k,int(y)+(r-1)*k) for X in range(x0+(n*8+q)*k,x0+(n*8+q+1)*k)})
def dword(v,s,x,y,k=3,col='#ffd84a',sh='#8e5a00',hi='#ffffff',center=True):
    """the same letters the way the game sets them in a dark world: fading fill, coloured shadow, black edge"""
    t=Cv(1,1); g=lambda r:lerp(hi,col,min(1,max(0,(r-2)/9))); dtext(t,s,x+k/2,y+k/2,k,sh,center); m=set(t.p); dtext(t,s,x,y,k,g,center); m|=set(t.p)
    for (X,Y) in m:
        for q in ((X+1,Y),(X-1,Y),(X,Y+1),(X,Y-1),(X+1,Y+1),(X-1,Y-1),(X+1,Y-1),(X-1,Y+1)):
            if q not in m: v.p[q]=(0,0,0)
    v.p.update(t.p)
def word(v,s,x,y,k=3,col='#ffd84a',sh='#8e1c1c',skew=-.15,hi=None,center=True,d=2):
    """block lettering with a thick black edge and a drop side"""
    L=len(s)*6-1; x0=int(x-L*k/2) if center else int(x); y=int(y); m=set()
    for n,ch in enumerate(s):
        g=SC.FONT.get(ch)
        if not g: continue
        for q,colm in enumerate(g):
            for r in range(7):
                if colm>>r&1:
                    for a in range(k):
                        for e in range(k): Y=r*k+e; m.add((x0+(n*6+q)*k+a+math.floor(skew*(Y-3.5*k)+.5),y+Y))
    b=set()
    for (X,Y) in m:
        for e in range(d+1): b.add((X+e,Y+e))
    for (X,Y) in b:
        for i,j in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)): v.p[(X+i,Y+j)]=K
    for q in b: v.p[q]=c(sh)
    for (X,Y) in m: v.p[(X,Y)]=c(hi) if hi and Y<y+3*k else c(col)
def floor(v,col,line=None,y=FL,seams=None,cam=0):
    fill(v,col,0,y,W,H); line and fill(v,line,0,y,W,y+2)
    if seams: [Pen(v).stroke(seams,(150+(x-150)*.7,y+2),(150+(x-150)*1.6,H),1) for x in range(-300-int(cam)%40,640,40)]
def spr(v,px,x,y,k=3,fx=1,fn=None,anchor='foot'):  # px: {(x,y):rgb}, stands on y, centred on x; whole-pixel scaling only
    X=[q[0] for q in px]; Yy=[q[1] for q in px]; w=max(X)+min(X)+1; bx=math.floor(x-w*k/2); by=math.floor(y-(max(Yy)+1)*k) if anchor=='foot' else math.floor(y-(max(Yy)+min(Yy)+1)*k/2); t=Cv(1,1)
    for (a,b),p in px.items():
        if fx<0: a=w-1-a
        for i in range(k):
            for j in range(k): t.p[(bx+a*k+i,by+b*k+j)]=p
    if fn: fn(t)
    over(v,t)
def cutin(v,h,mid=88): fill(v,'#000000',0,0,W,mid-h); fill(v,'#000000',0,mid+h,W,H)
def white(v,col='#ffffff'): fill(v,col)
def debris(v,x,y,t,n=16,cols=('#6a6478','#8d879c','#4a4456'),s=1.0,seed=4):
    r=random.Random(seed); o=Pen(v)
    for i in range(n): a=-math.pi*r.random(); d=r.randrange(8,20)*t*s; z=r.randrange(2,6)*s; q=o.at(x+math.cos(a)*d,y+math.sin(a)*d*.9+t*t*1.4*s,t*35+i*50); q.part(q.poly((-z,-z*.7),(z,-z),(z*.6,z),(-z*.8,z*.6)),cols[i%len(cols)],line=False)
def crater(v,x,y,R=46,col='#2a2030',lip='#5a5068'): ring(v,x,y,R+4,6,lip,.2); disc(v,x,y,R,col,R*.18)
def wrap(L): S=Scene(L); S.marks=__import__('sfx').marks('Chris'); return S
def flat(B):
    b=bytearray(W*H*4)
    for i in range(3,W*H*4,4): b[i]=255
    for (x,y),p in B.items():
        if 0<=x<W and 0<=y<H: q=(y*W+x)*4; b[q:q+3]=bytes(p)
    return b
def clear(B):
    b=bytearray(W*H*4)
    for (x,y),p in B.items():
        if 0<=x<W and 0<=y<H: q=(y*W+x)*4; b[q:q+4]=bytes((*p,255))
    return b
def render(fn,i=0,who=None): v=Cv(W,H); fn(v); return flat(slot.fill_slots(v,i,who))
def layers(fn):      # what the mod needs: pictures, slots and whole-picture effects in drawing order
    v=Cv(W,H); fn(v); L=slot.ops(v)+([('img',v.p)] if v.p else []); out=[]; first=True
    for o in L:
        if o[0]=='img': 
            B={q:p for q,p in o[1].items() if 0<=q[0]<W and 0<=q[1]<H}
            if B or first: out.append(('img',bytes(flat(B) if first and not getattr(v,'see',0) else clear(B))))
        elif o[0]=='tear': out.append(('tear',bytes(flat(o[1])),o[2],o[3],o[4]))
        else:
            if first: out.append(('img',bytes(flat({}))))
            out.append(o)
        first=False
    return out
_S={}
def _job(a): return render(_S[a[0]][a[1]][0],a[1],a[2])
def _lay(a): return layers(_S[a[0]][a[1]][0])
def main(scenes):
    """look <png> <name> [indexes] [opponent] | make <names...>"""
    import pngio,supers_out,sfx,time; from multiprocessing import get_context; want=[sys.argv[3]] if sys.argv[1]=='look' else sys.argv[2:] or list(scenes); _S.update({n:scenes[n]() for n in want}); cx=get_context('fork')
    if sys.argv[1]=='look':
        n=sys.argv[3]; L=_S[n]; ix=[int(a) for a in sys.argv[4].split(',')] if len(sys.argv)>4 and sys.argv[4]!='-' else [round(j*(len(L)-1)/19) for j in range(20)]; who=sys.argv[5] if len(sys.argv)>5 else ('Flowery' if n=='Chris' else 'Chris')
        with cx.Pool(4) as P: R=P.map(_job,[(n,i,who) for i in ix],1)
        pngio.montage(sys.argv[2],[(W,H,b) for b in R],5,W,H,(74,76,90)); print(n,len(L),'drawings',sum(t for _,t in L),'ticks'); return
    for n in want:
        L=_S[n]; t0=time.time()
        with cx.Pool(4) as P: R=P.map(_lay,[(n,i) for i in range(len(L))],2)
        print(n,supers_out.save(n,W,H,R,[t for _,t in L],sfx.track(n,[t for _,t in L],L.marks)),f'{time.time()-t0:.0f}s')
