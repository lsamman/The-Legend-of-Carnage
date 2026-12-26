"""Drawing engine for fighters who each have their OWN body. Nothing here knows what a person looks like:
a fighter file supplies head(), torso(), limbs and poses. Shapes are placed with a real transform, so any
part can lean, spin, flip or be blown up for a close-up and still get clean hard pixels and a black line."""
import math
from px import Cv,K,rgb,poly,cap,line
c=rgb
def seg(p,a,l): a=math.radians(a); return (p[0]+l*math.sin(a),p[1]+l*math.cos(a))   # 0 down, 90 forward, 180 up
def rot(u,w,a): a=math.radians(a); return (u*math.cos(a)-w*math.sin(a),u*math.sin(a)+w*math.cos(a))
N4=((1,0),(-1,0),(0,1),(0,-1))
def mixc(a,b,t): return tuple(round(i+(j-i)*t) for i,j in zip(a,b))
def grow(m,n):
    e=m; m=set(m)
    for _ in range(n): e={(x+i,y+j) for x,y in e for i,j in N4}-m; m|=e
    return m
def close(m,n):                    # fill notches up to about 2n wide, leave the outside where it is
    g=grow(m,n)
    for _ in range(n): g={(x,y) for x,y in g if (x+1,y) in g and (x-1,y) in g and (x,y+1) in g and (x,y-1) in g}
    return g|m
# An arm belongs to its body. The torso is drawn on its own layer so we know which pixels are body; at the shoulder the two share one
# outline and one shading, and further down, where the arm crosses the chest, there is a crease in the cloth's own dark, not a black line.
def fresh(v): v.body=None; v.far=[]; v.soft=False
def alone(v,fn):
    old=v.p; v.p={}
    try: fn(); return v.p
    finally: v.p=old
def torso_on(v,fn,k=1.0):
    L=alone(v,fn); n=max(1,round(k)); B=close({q for q,c_ in L.items() if c_!=K},n); p=v.p
    for m,(X,Y),R,base,dark in v.far or ():
        near=lambda q,r=R:(q[0]+.5-X)**2+(q[1]+.5-Y)**2<=r*r
        for q in [q for q in L if q in m and q not in B and L[q]==K]:
            if near(q): del L[q]
            else: L[q]=dark
        U=m|B; add={q for q in close({q for q in U if near(q,R+4*k)},round(3*k)) if near(q)}-U
        for q in add: L[q]=base
        for x,y in add:
            for i,j in N4:
                z=(x+i,y+j)
                if z not in U and z not in add and z not in p: L[z]=K
    p.update(L); v.body=B
def worn(v,fn):                    # a head or a collar: hides body pixels, so an arm in front of it keeps its line
    L=alone(v,fn); v.p.update(L)
    if getattr(v,'body',None): v.body=v.body-set(L)
class Pen:
    def __init__(s,v,m=(1,0,0,1,0,0),k=1.0): s.v,s.m,s.k=v,m,k; a,b,C,d,_,_=m; D=a*d-b*C; s.i=(d/D,-b/D,-C/D,a/D)
    def at(s,x,y,ang=0,k=1.0,fx=1,sy=1.0):
        a,b,C,d,e,f=s.m; r=math.radians(ang); ca,sa=math.cos(r)*k,math.sin(r)*k; A,B,G,D=ca*fx,-sa*sy,sa*fx,ca*sy
        return Pen(s.v,(a*A+b*G,a*B+b*D,C*A+d*G,C*B+d*D,a*x+b*y+e,C*x+d*y+f),s.k*k)
    def P(s,q): a,b,C,d,e,f=s.m; return (a*q[0]+b*q[1]+e,C*q[0]+d*q[1]+f)
    def L(s,X,Y): X-=s.m[4]; Y-=s.m[5]; a,b,C,d=s.i; return (a*X+b*Y,C*X+d*Y)
    def poly(s,*pts): return poly(*[s.P(p) for p in pts])
    def ell(s,x,y,rx,ry=None):
        ry=ry or rx; X,Y=s.P((x,y)); R=max(rx,ry)*s.k*1.15+2; m=set()
        for i in range(int(X-R),int(X+R)+1):
            for j in range(int(Y-R),int(Y+R)+1):
                u,w=s.L(i+.5,j+.5)
                if ((u-x)/rx)**2+((w-y)/ry)**2<=1: m.add((i,j))
        return m
    def cap(s,a,b,r1,r2=None): return cap(s.P(a),s.P(b),r1*s.k,(r1 if r2 is None else r2)*s.k)
    def limb(s,pts,rs):
        m=set()
        for a,b,r,q in zip(pts,pts[1:],rs,rs[1:]): m|=s.cap(a,b,r,q)
        return m
    def curve(s,a,q,b,r1,r2,n=8):      # bendy limb: a -> b bulging toward q
        pt=[((1-t)**2*a[0]+2*t*(1-t)*q[0]+t*t*b[0],(1-t)**2*a[1]+2*t*(1-t)*q[1]+t*t*b[1]) for t in [i/n for i in range(n+1)]]; return s.limb(pt,[r1+(r2-r1)*i/n for i in range(n+1)])
    def part(s,mask,base,shade=None,sh=(2,-1),hi=None,hs=(-2,1),line=True,lw=None):
        p=s.v.p; k=s.k; lw=lw or max(1,round(k*.8)); base=c(base) if isinstance(base,str) else base; shade=c(shade) if isinstance(shade,str) else shade; hi=c(hi) if isinstance(hi,str) else hi
        soft=s.v.body if getattr(s.v,'soft',False) else None; dark=mixc(shade or base,K,.4)
        if line:
            D=N4 if lw==1 else [(i,j) for i in range(-lw,lw+1) for j in range(-lw,lw+1) if 0<i*i+j*j<=lw*lw+1]
            edge=[(x,y) for x,y in mask if any((x+i,y+j) not in mask for i,j in N4)]
            for x,y in edge:
                for i,j in D:
                    if (x+i,y+j) not in mask: p[(x+i,y+j)]=K if not soft or (x+i,y+j) not in soft else dark
        a,b=round(sh[0]*k),round(sh[1]*k); d,e=round(hs[0]*k),round(hs[1]*k)
        for x,y in mask: p[(x,y)]=shade if shade and (x-a,y-b) not in mask else hi if hi and (x-d,y-e) not in mask else base
        return mask
    def arm(s,mask,joint,base,shade=None,sh=(2,-1),hi=None,hs=(-2,1),r=6.5,gus=3):
        """a sleeve or bare upper arm that grows out of the torso at joint"""
        v=s.v; p=v.p; k=s.k; B=getattr(v,'body',None); X,Y=s.P(joint); R=r*k; base,shade,hi=[c(q) if isinstance(q,str) else q for q in (base,shade,hi)]; dark=mixc(shade or base,K,.4)
        if B is None:
            s.part(mask,base,shade,sh,hi,hs)
            if v.far is not None: v.far.append((set(mask),(X,Y),R*.9,base,dark))
            return mask
        near=lambda q,r_=R:(q[0]+.5-X)**2+(q[1]+.5-Y)**2<=r_*r_
        U=mask|B; add={q for q in close({q for q in U if near(q,R+4*k)},round(gus*k)) if near(q)}-mask; V=U|add
        for x,y in mask:
            for i,j in N4:
                z=(x+i,y+j)
                if z in mask or z in add: continue
                if z in B:
                    if not near(z): p[z]=dark
                else: p[z]=K
        for x,y in add:
            for i,j in N4:
                z=(x+i,y+j)
                if z not in V: p[z]=K
        a,b=round(sh[0]*k),round(sh[1]*k); d,e=round(hs[0]*k),round(hs[1]*k)
        for q in mask|{q for q in add if q not in B or p.get(q,K)==K}:
            W=V if near(q,R*1.15) else mask; x,y=q; p[q]=shade if shade and (x-a,y-b) not in W else hi if hi and (x-d,y-e) not in W else base
        return mask
    def ink(s,col,*cells,on=None):     # single game pixels in local coordinates; they grow into squares in close-ups
        col=c(col) if isinstance(col,str) else col; p=s.v.p
        for x,y in cells:
            q=[tuple(math.floor(t) for t in s.P((x+.5,y+.5)))] if s.k<1.4 else s.poly((x,y),(x+1,y),(x+1,y+1),(x,y+1))
            for z in q:
                if on is None or z in on: p[z]=col
    def stroke(s,col,a,b,w=1.0,on=None):
        col=c(col) if isinstance(col,str) else col; A,B=s.P(a),s.P(b); m=line((math.floor(A[0]),math.floor(A[1])),(math.floor(B[0]),math.floor(B[1]))) if s.k*w<1.6 else cap(A,B,s.k*w/2)
        for q in m:
            if on is None or q in on: s.v.p[q]=col
def ground(v,g=0,lift=0,ignore=()):    # stand the drawing on row g
    low=max(y for (x,y),p in v.p.items() if p not in ignore); s=g-lift-low; v.p={(x,y+s):p for (x,y),p in v.p.items()}; return v
def cells(v,W=100,H=96,g=2):
    b=bytearray(W*H*4)
    for (x,y),p in v.p.items():
        if -W//2<=x<W//2 and g-H<=y<g: q=((y+H-g)*W+x+W//2)*4; b[q:q+4]=bytes((*p,255))
    return W,H,b
