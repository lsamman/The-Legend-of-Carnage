"""The opponent in an ultimate is whoever you are fighting, so the scenes never contain them: foe() leaves a slot, and
everything drawn before and after it is stored as separate layers. The mod fills the slot in the game (mod/src/Scenes.cs);
fill_slots() below does the same thing here, for previews, with one of our own fighters standing in."""
import os,math,random
from px import K
W,H=300,178; HERE=os.path.dirname(os.path.abspath(__file__)); STAND_IN='Chris'
rgb=lambda s:tuple(int(s.lstrip('#')[i:i+2],16) for i in (0,2,4))
def ops(v): return v.__dict__.setdefault('ops',[])
def slotted(v): return any(o[0]!='img' for o in ops(v))
def push(v,o):
    if v.p: ops(v).append(('img',v.p)); v.p={}
    ops(v).append(o)
def foe(v,x,y,k=1.0,pose='guard',ang=0,eyes=True,rim='#8a6ad0',body='#140e26',mix=None,dis=0,fr=None):
    if pose=='fall' and abs(ang)==84: pose,ang,x='lie',0,x-26*k
    push(v,('foe',dict(x=x,y=y,k=k,pose=pose,ang=ang,rim=None if rim=='#8a6ad0' else rim,solid='#000000' if body=='#000000' else None,mix=mix,dis=dis,fr=fr)))
def mono(v,a,b,thr=120):
    if slotted(v): push(v,('mono',a,b,thr))
    else: a,b=rgb(a),rgb(b); v.p={q:(a if (p[0]*3+p[1]*6+p[2])/10>thr else b) for q,p in v.p.items()}
def over(v,t,dx=0,dy=0):
    dx,dy=round(dx),round(dy)
    for o in t.__dict__.get('ops',[]):
        if o[0]=='img': v.p.update({(x+dx,y+dy):p for (x,y),p in o[1].items()})
        elif o[0]=='foe': push(v,('foe',dict(o[1],x=o[1]['x']+dx,y=o[1]['y']+dy)))
        else: push(v,o)
    v.p.update({(x+dx,y+dy):p for (x,y),p in t.p.items()})
def shake(v,dx,dy):
    if not dx and not dy: return
    mv=lambda d:{(x+dx,y+dy):p for (x,y),p in d.items()}
    v.ops=[('img',mv(o[1])) if o[0]=='img' else ('foe',dict(o[1],x=o[1]['x']+dx,y=o[1]['y']+dy)) if o[0]=='foe' else o for o in ops(v)]; v.p=mv(v.p)
# ---- the same drawing rules as the mod ---------------------------------------------------------------------------
_P={}
def pose(who,n,fr=0):
    import pngio
    f={'guard':f'idle_{fr%5}','awe':'reel_0','fall':'hit_0','lie':'kdown_2'}[n]; q=(who,f)
    if q not in _P:
        try: w,h,b=pngio.read(f'{HERE}/out/{who}/{f}.png')[:3]
        except Exception: return pose(who,'guard',0) if n!='guard' else pose(who,n,0)
        _P[q]=(w,h,w//2,h,b)
    return _P[q]
def draw_foe(B,o,who,i):
    w,h,px,py,b=pose(who,o['pose'],o['fr'] if o['fr'] is not None else i//2); k=o['k']; a=math.radians(o['ang']); C,Sn=math.cos(a),math.sin(a); fl=1 if o['pose']=='lie' else -1; m=set(); sol=o['solid'] and rgb(o['solid']); mx=o['mix'] and (rgb(o['mix'][0]),o['mix'][1]); R=math.hypot(max(px,w-px),h)*k+2
    for Y in range(max(0,int(o['y']-R)),min(H,int(o['y']+R))):
        for X in range(max(0,int(o['x']-R)),min(W,int(o['x']+R))):
            dx,dy=X+.5-o['x'],Y+.5-o['y']; u=(dx*C+dy*Sn)/k*fl; q=(-dx*Sn+dy*C)/k; sx,sy=math.floor(px+u),math.floor(py+q)
            if not(0<=sx<w and 0<=sy<h) or b[(sy*w+sx)*4+3]<128 or (X*7+Y*13)%17<o['dis']: continue
            p=tuple(b[(sy*w+sx)*4:(sy*w+sx)*4+3]); p=sol or (tuple(int(p[j]+(mx[0][j]-p[j])*mx[1]) for j in range(3)) if mx else p); B[(X,Y)]=p; m.add((X,Y))
    if o['rim']:
        r=rgb(o['rim'])
        for X,Y in m:
            for q in ((X+1,Y),(X-1,Y),(X,Y-1),(X,Y+1)):
                if q not in m and 0<=q[0]<W and 0<=q[1]<H: B[q]=r
def fill_slots(v,i=0,who=None):
    B={}; v2=type(v)(W,H)
    for o in ops(v)+[('img',v.p)]:
        if o[0]=='img': B.update({q:p for q,p in o[1].items() if 0<=q[0]<W and 0<=q[1]<H})
        elif o[0]=='foe': draw_foe(B,o[1],who or STAND_IN,i)
        elif o[0]=='mono': v2.p=B; v2.ops=[]; mono(v2,*o[1:]); B=v2.p
        elif o[0]=='jpeg': v2.p=B; v2.ops=[]; __import__('supers3').jpeg(v2,*o[1:]); B=v2.p
        elif o[0]=='tear': B=tear(B,*o[1:])
    return B
def tear(B,back,d,cuts,line):
    out=dict(back); ln=rgb(line)
    for (x,y),p in B.items():
        k=0; dx=dy=0
        for (a,b) in cuts: L=math.hypot(b[0]-a[0],b[1]-a[1]); s=((b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0]))/L; nx,ny=-(b[1]-a[1])/L,(b[0]-a[0])/L; g=1 if s>0 else -1; dx+=nx*g*d*.35; dy+=ny*g*d*.35; k|=abs(s)<1.2
        q=(round(x+dx),round(y+dy))
        if 0<=q[0]<W and 0<=q[1]<H: out[q]=ln if k else p
    return out
