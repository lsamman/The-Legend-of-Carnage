"""Flowery and Spamton (their real Deltarune sprites only), Lil Jokez, Dracula Flow"""
from cine import *
import flowery as FY, spamton as SP
from functools import lru_cache
@lru_cache(None)
def fl(n,flip=False): return FY.load(n,flip)
@lru_cache(None)
def jar(i):      # his pixels only: black and white bits further than 5 px from one of his own colours belong to the tree
    p=FY.jarona(i,False); own={q for q,c_ in p.items() if c_ not in ((0,0,0),(255,255,255))}; near={(x+a,y+b) for x,y in own for a in range(-5,6) for b in range(-5,6)}; return {q:c_ for q,c_ in p.items() if q in near}
@lru_cache(None)
def blue(i):
    p=FY.load(f'battle_Jarona_{i:02d}'); return {(x,y):q for (x,y),q in p.items() if q[2]>150 and q[0]<70 and q[1]<120}
@lru_cache(None)
def sp(n,i=0,flip=True): return SP.load(n,i,flip)
Y_='#ffe000'
@lru_cache(None)
def fw(n,i=0):          # the other flowers of Deltarune chapter 5, straight from the game's own sprites
    w,h,b=__import__('pngio').read(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ref','flowers_px',f'{n}_{i:02d}.png'))[:3]; return {(x,y):tuple(b[(y*w+x)*4:(y*w+x)*4+3]) for y in range(h) for x in range(w) if b[(y*w+x)*4+3]>127}
# name, wind-up sprite, strike sprite, frames in the strike, mirror?, colours, start, way in
SEVEN=[('Orange',('Orange_overworld_stick_tongue_out',2),('Orange_battle_idle',4),True,('#5a2606','#a8480c','#ff8a2a')),
 ('Aqua',('Aqua_battle_pose',1),('Aqua_battle_spin',5),True,('#0a3a44','#12707c','#5af0f0')),
 ('Yellow',('Yellow_overworld_point',1),('Yellow_battle_shoot_gun',1),True,('#4a3400','#8a6400','#ffd84a')),
 ('Blue',('Blue_overworld_pose',1),('Blue_overworld_hover',4),False,('#141c5a','#26389a','#8ab4ff')),
 ('Green',('Green_overworld_wave',4),('Green_battle_laurel',1),False,('#123a12','#206a20','#9aee6a')),
 ('Seth',('Seth_battle_shining_glasses',8),('Seth_battle_pirouette',6),False,('#2a0e3e','#4c1c6e','#c07aff')),
 ('Pink',('Pink_overworld_peace_sign',1),('Pink_battle_ball',4),True,('#4a1026','#8e2448','#ff9ab4'))]
def flow():
    S=Scene()
    def tower(v,i,dk=0): grad(v,['#2a0c12','#4a1018','#7a1a1c','#a83020'] if not dk else ['#08060c','#0e0a16','#161022']); [fill(v,'#1a0a10' if not dk else '#0a0810',x,70+(x*7)%40,x+22,FL) for x in range(0,W,30)]; [fill(v,'#ffb040' if (a*3+b)%4==0 else '#3a1418',a*30+4,84+(a*30*7)%40+b*10,a*30+8,88+(a*30*7)%40+b*10) for a in range(10) for b in range(3)] if not dk else None; floor(v,'#241018' if not dk else '#120c1a','#c04a24' if not dk else '#3a2a4a')
    S.run(10,[6]*10,lambda v,i:(tower(v,i),spr(v,fl(f'battle_standing_idle_0{i%5}') if i<3 else fl(f'overworld_condescend_0{min(6,i-3)}'),90,FL+6,2),foe(v,222,FL+6,1.35,'guard',rim='#ff8a40')))
    def eye(v,i): fill(v,'#0c0a08'); i>2 and rays(v,150,90,20,i*.06,['#0c0a08','#3a3000','#6a5800']); spr(v,fl('overworld_condescend_00' if i<4 else 'overworld_condescend_04'),150 if i<4 else 142,88+250,5); cutin(v,min(68,20+i*16))
    S.run(9,[4]*8+[8],eye)
    def power(v,i):
        tower(v,i,1); R=20+i*5; [ring(v,150,FL+6,R+q*22,3,[Y_,'#ff9a24','#fff7a0'][q]) for q in range(3)]; r=random.Random(i); [Pen(v).stroke(Y_,(x:=150+r.randrange(-90,90),y:=r.randrange(20,FL)),(x,y-r.randrange(6,20)),2) for _ in range(14)]; spr(v,fl(f'overworld_powering_up_{min(12,i):02d}'),150,FL+8,2); bars(v,10)
    S.run(13,4,power)
    S.run(8,3,lambda v,i:(fill(v,'#1a1404'),streaks(v,i*5,[Y_,'#a08800','#fff7a0'],34,0,H,(90,240),(1,4)),spr(v,fl(f'overworld_running_0{i}'),150,FL,3),bars(v)))
    def cry(v,i): fill(v,'#1a1404'); radial(v,150,90,36,i,[Y_,'#ff9a24'],60); spr(v,fl('overworld_pose_00'),150,FL+8,2); [dword(v,t,150,y+(i%2)*2,4 if i else 5,Y_,'#8e5a00') for t,y in (('LAST',14),('JARONA!',62))]; bars(v,0) if False else None
    S.run(5,[4,4,4,4,14],cry)
    IX=list(range(0,78,3))
    def slash(v,i):
        j=IX[i]; fill(v,'#07060d'); radial(v,176,86,26,i,['#101a4a','#0c1230'],50); floor(v,'#0c0a18','#1a2a7a'); sh=(-1)**i*2 if 1<i<20 else 0; f=Cv(1,1); foe(f,174+sh*2,FL+2,1.25,'awe' if i<3 else 'fall',0 if i<3 else ((i%3)-1)*14,False,'#5a7aff'); over(v,f)
        for (x,y),q in blue(j).items(): fill(v,'#%02x%02x%02x'%q,x*2-20,y*2-30,x*2-18,y*2-28)
        [fill(v,'#%02x%02x%02x'%q,x*2-20,y*2-30,x*2-18,y*2-28) for (x,y),q in jar(j).items()]
        if 1<i<20 and i%2: a=i*1.3; Pen(v).stroke('#ffffff',(176-math.cos(a)*70,84-math.sin(a)*50),(176+math.cos(a)*70,84+math.sin(a)*50),2)
        shake(v,sh,0)
    S.run(len(IX),[4,4]+[3]*(len(IX)-6)+[4,5,6,10],slash)
    S.run(3,3,lambda v,i:white(v,['#ffffff',Y_,'#ffffff'][i]))
    def seven(v,i):      # each of them takes a turn; six drawings apiece
        q,t=divmod(i,6); nm,wind,go,mir,(d,m_,hi)=SEVEN[q]; fx=-1 if mir else 1; fill(v,d); radial(v,214,92,34,i,[m_,d,m_],24+t*6); floor(v,d,hi); lean=1 if q%2 else -1; f=Cv(1,1); foe(f,214+(0,0,3,16,22,26)[t],FL+4-(0,0,0,8,12,8)[t],1.35,'awe' if t<3 else 'fall',0 if t<3 else lean*(t-2)*9,t<3,hi); over(v,f)
        if t<2: spr(v,fw(wind[0],i%wind[1]),66,FL+6,2,-1 if nm=='Orange' else 1)
        else:
            x=(0,0,150,176,184,186)[t]; y=FL+6
            if nm=='Yellow': x=70; [Pen(v).stroke(c_,(112,61),(206,82),w_) for c_,w_ in ((hi,7),('#ffffff',3))] if t in (2,3) else None
            elif nm=='Blue': x,y=(0,0,150,170,182,196)[t],(0,0,96,130,142,120)[t]
            elif nm=='Orange': x,y=(0,0,150,172,182,190)[t],(0,0,FL-6,FL-44,FL-52,FL-34)[t]
            elif nm=='Green': x,y=196,(0,0,70,FL+6,FL+6,FL+6)[t]
            elif nm=='Pink': x,y=(0,0,130,172,150,120)[t],(0,0,120,118,80,60)[t]
            else: streaks(v,i,[hi,'#ffffff'],10,60,FL,(60,140),(1,3)) if t==2 else None
            spr(v,fw(go[0],i%go[1]),x,y,2,fx)
            if t==3: o=Pen(v); o.part(o.poly(*[(212+math.cos(z/14*2*math.pi)*(34 if z%2 else 17),84+math.sin(z/14*2*math.pi)*(30 if z%2 else 15)) for z in range(14)]),'#ffffff',hi,(2,-2),line=False); ring(v,212,FL+4,44,4,hi)
        dword(v,nm.upper(),6 if nm in('Orange','Blue','Green','Pink') else 294-len(nm)*24,8,3,hi,d,center=False); shake(v,(-1)**i*3 if t==3 else 0,0)
    S.run(42,[4,3,2,3,3,3],seven)
    def end(v,i):
        tower(v,i); [spr(v,fw(n_,(i%k_) if k_>1 else 0),x,y,2,f_) for n_,k_,x,y,f_ in (('Yellow_battle_idle',5,38,FL-2,1),('Blue_battle_idle',8,262,FL-2,1),('Green_battle_idle',30,206,FL,1),('Seth_battle_idle',4,96,FL+2,1),('Pink_battle_laugh',2,72,FL+14,1),('Aqua_battle_idle',8,240,FL+16,1),('Orange_overworld_proud',1,110,FL+22,-1))]
        spr(v,fl(f'battle_idle_0{i%5}'),158,FL+16,2); dword(v,'LAST JARONA',150,8,3,Y_,'#8e5a00')
    S.run(10,[6]*9+[22],end); return S
def spam():
    S=Scene(); GN=['#062a10','#0c5a22','#18c04a','#7affa0']; PK,YL='#ff8ad0','#ffe83a'; NE=[(i*2)%24 for i in range(60)]
    def net(v,i,b=0): fill(v,'#000000'); [fill(v,GN[0],0,(y+i*2)%H,W,(y+i*2)%H+1) for y in range(0,H,16)]; [fill(v,GN[0],x,0,x+1,H) for x in range(6,W,24)]; r=random.Random(5); [fill(v,GN[1+q%2],x:=r.randrange(W),y:=(r.randrange(H)+i*(5+q%5))%H,x+1,y+r.randrange(6,22)) for q in range(30)]; fill(v,'#0a0a0a',0,FL+4,W,H); fill(v,GN[2],0,FL+4,W,FL+5)
    def ad(v,x,y,w,h,t,col,tc='#000000',k=1): fill(v,'#000000',x-1,y-1,x+w+1,y+h+1); fill(v,col,x,y,x+w,y+h); fill(v,'#2a3ad0',x,y,x+w,y+7); fill(v,'#d8d8d8',x+w-7,y+1,x+w-1,y+6); L=t.split('/'); [dtext(v,s,x+w//2,y+10+q*13,k,tc) for q,s in enumerate(L)]
    ADS=[(8,14,74,34,'HOT/DEALS!!',PK),(194,20,96,34,'1997% OFF/KROMER',YL),(110,6,80,26,'[[BIG]]','#7affa0'),(14,70,108,36,'YOU ARE THE/1000TH LOSER','#ffffff'),(200,74,92,37,'CLICK HERE/[[NOW]]','#ff6a5a'),(120,54,70,26,'FREE!!!',YL),(60,112,100,26,'LIL SPONGE?',PK),(180,116,84,26,'[[SPECIL]]','#8ac8ff')]
    S.run(10,[6]*10,lambda v,i:(net(v,i),spr(v,sp('overworld_dance',i*2),84,FL+6,3),foe(v,222,FL+6,1.35,'guard',rim=GN[2])))
    S.run(9,[4]*9,lambda v,i:(net(v,i),foe(v,222,FL+6,1.35,'awe',rim=GN[2]),spr(v,sp('overworld_glitched_laugh',i),84,FL+6,3),[ad(v,*a) for a in ADS[:i]]))
    S.run(7,[4,4,4,4,5,5,10],lambda v,i:(fill(v,'#000000'),i>2 and rays(v,150,90,16,i*.07,['#000000','#3a0a2a','#3a3400']),spr(v,sp('battle_head_enlarge',min(4,i)),150,[156,156,190,196,240,240,240][i],[2,2,3,3,4,4,4][i])))
    def dark(v,i): fill(v,'#000000'); spr(v,sp('overworld_sinister'),150,FL+6,3); [pillar(v,x,0,min(H,i*40),1.2,0,[GN[1]]*4,0) for x in (138,146,155,162)]; 
    S.run(7,[8,4,4,4,4,4,8],dark)
    S.run(4,[3,3,3,3],lambda v,i:(white(v,['#ffffff',PK,YL,'#ffffff'][i]),spr(v,sp('NEO_battle_idle',0),150,FL+16,1,fn=lambda t:shade(t,'#000000'))))
    def neo(v,i): net(v,i); rays(v,150,80,20,i*.04,['#000000','#1a0614','#1a1604']); [fill(v,GN[1],x,0,x+1,60) for x in (140,147,153,160)]; spr(v,sp('NEO_battle_idle',NE[i]),150,FL+8+(-40+i*10 if i<4 else 0),1); i>3 and word(v,'NOW\'S YOUR CHANCE',150,8,2,YL,'#8e1a6a',0) if False else None; bars(v,6)
    S.run(12,[4]*11+[8],neo)
    def big(v,i): fill(v,'#000000'); rays(v,150,70,18,i*.08,['#3a0a2a','#000000','#3a3400']); w,h,b=NEO2; spr(v,neo2(NE[i]),150,H+60,1); cutin(v,min(74,30+i*16))
    S.run(8,[4]*7+[8],big)
    def ball(v,x,y,R,i):
        [disc(v,x,y,R*f+(i%2)*2,cl) for f,cl in ((1.25,'#8e1a6a'),(1.05,PK),(.85,YL),(.55,'#ffffff'))]
        if R>14: k=max(1,int(R/16)); dtext(v,'BIG',int(x)+1,int(y-11*k),k,'#000000'); dtext(v,'SHOT',int(x)+1,int(y+1*k),k,'#000000')
    def charge(v,i): net(v,i); spr(v,sp('NEO_battle_angry',NE[i]),78,FL+10,1); foe(v,250,FL+6,1.3,'awe',rim=YL); r=random.Random(i); R=2+i*2.4; [Pen(v).stroke([PK,YL][q%2],(136+math.cos(a)*(R+30),74+math.sin(a)*(R+30)),(136+math.cos(a)*(R+14),74+math.sin(a)*(R+14)),1) for q,a in enumerate([r.random()*6.3 for _ in range(12)])]; ball(v,136,74,R,i); shake(v,(-1)**i*(i>5),0); bars(v,6)
    S.run(12,4,charge)
    def shot(v,i): net(v,i); spr(v,sp('NEO_battle_angry',NE[i]),70-i*2,FL+10,1); x=150+i*24; foe(v,250,FL+6,1.3,'awe',eyes=True,rim=YL); [ball(v,x-q*18,78,26-q*7,i+1) for q in (2,1)]; ball(v,x,78,32+i*3,i); streaks(v,i,[YL,PK],14,40,120,(40,120),(1,3)); 
    S.run(5,3,shot); S.one(3,lambda v:white(v)); S.one(4,lambda v:(fill(v,YL),foe(v,150,H-20,1.7,'fall',eyes=False,body='#000000',rim='#000000'))); S.one(3,lambda v:white(v,PK))
    def hit(v,i): net(v,i); boom(v,210,90,min(i,7),1.1); [ring(v,210,90,30+i*22+q*20,5,[YL,PK][q],.8) for q in (0,1)]; t=Cv(1,1); foe(t,214+i*8,100-i*10+i*i*1.2,1.3,'fall',i*34,False,YL); over(v,t); dword(v,'BIG SHOT!!!!',150,20+(i%2)*3,3,YL,'#8e1a6a') if i>1 else None; shake(v,(-1)**i*max(0,6-i),0)
    S.run(11,4,hit)
    def end(v,i): net(v,i); foe(v,220,FL+12,1.1,'fall',-84,False,GN[2]); spr(v,sp('overworld_laughing',i%2),110,FL+6,3); r=random.Random(3); [(fill(v,'#0c5a22',x:=r.randrange(W),y:=(r.randrange(H)+i*8)%H,x+15,y+8),fill(v,'#7affa0',x+1,y+1,x+14,y+7),plain(v,'$',x+8,y+1,1,'#0c5a22',5)) for _ in range(16)]
    S.run(9,[6]*8+[18],end); return S
def plain(v,s,x,y,k,col,rows=7):
    L=len(s)*6-1; x0=x-L*k//2
    for n,ch in enumerate(s):
        g=SC.FONT.get(ch)
        if g:
            for q,m in enumerate(g): [fill(v,col,x0+(n*6+q)*k,y+r*k,x0+(n*6+q+1)*k,y+(r+1)*k) for r in range(rows) if m>>r&1]
NEO2=(0,0,0)
@lru_cache(None)
def neo2(i): return {(x*2+a,y*2+b):c_ for (x,y),c_ in sp('NEO_battle_angry',i).items() for a in (0,1) for b in (0,1)}
def jpeg(v,x0,y0,x1,y1,amt,B=8,seed=0,noise=26):
    """what heavy JPEG saving does: whole blocks collapse to a flat tint or a ramp"""
    if slotted(v): push(v,('jpeg',x0,y0,x1,y1,amt,B,seed,noise)); return
    r=random.Random(seed)
    for by in range(int(y0)//B*B,int(y1),B):
        for bx in range(int(x0)//B*B,int(x1),B):
            z=r.random(); n=[r.randrange(-noise,noise+1) for _ in range(3)]; ax,ay=r.choice(((1,0),(0,1),(0,0)))
            if z>=amt: continue
            P=[v.p.get((x,y),K) for x in range(bx,bx+B,max(1,B//4)) for y in range(by,by+B,max(1,B//4))]; m=[sum(p[j] for p in P)//len(P) for j in range(3)]
            for x in range(bx,bx+B):
                for y in range(by,by+B):
                    if x0<=x<x1 and y0<=y<y1: d=int(((x-bx)*ax+(y-by)*ay)*14/B)-7*(ax+ay); v.p[(x,y)]=tuple(max(0,min(255,(m[j]+n[j]//(1 if j!=1 else 2)+d)//8*8)) for j in range(3))
def jokez():
    n='LilJokez'; m=MV[n]; S=Scene(); PU=['#1a0e26','#2c1840','#46265e','#7a3a8e']; GR='#6ae06a'
    def city(v,i): grad(v,['#100a1a','#1a1028','#28183c','#3c2452']); r=random.Random(9); [fill(v,'#0c0814',x,y:=r.randrange(60,110),x+26,FL) or [fill(v,'#ffd84a',x+4+a*7,y+6+b*9,x+7+a*7,y+10+b*9) for a in range(3) for b in range(4) if (a+b*2+x)%5==0] for x in range(0,W,29)]; floor(v,'#160e22','#5a3a7a')
    S.run(8,[5]*8,lambda v,i:(city(v,i),put(v,n,m['run'][i] if i<5 else m['win'][i%4],50+min(i,5)*9,FL+8,1.45),foe(v,226,FL+6,1.35,'guard')))
    laugh=lambda i:dict(m['win'][i%4],face='yell',h=-14+(i%2)*8)
    def face(v,i,q=0): fill(v,PU[1]); rays(v,150,90,18,i*.07,[PU[1],PU[2],'#1f5a30']); head(v,n,D(h=-6+(i%2)*4,face='pain' if i>2 else 'face'),146,96,4.6); r=random.Random(i); i>2 and [plain(v,'HA',r.choice((40,60,246,262)),r.randrange(20,150),2+q%2,GR) for q in range(4)]
    S.run(8,[4]*8,lambda v,i:(face(v,i),cutin(v,min(74,20+i*18))))
    S.run(8,[5]*8,lambda v,i:(face(v,i+3),jpeg(v,0,0,W,H,min(1,.15+i*.13),[8,8,8,8,12,12,16,16][i],i)))
    def win_(v,x,y,w,h,t): fill(v,'#000000',x-2,y-2,x+w+2,y+h+2); fill(v,'#d4d0c8',x-1,y-1,x+w+1,y+h+1); fill(v,'#0a246a',x+1,y+1,x+w-1,y+11); plain(v,t,x+4+len(t)*3,y+3,1,'#ffffff'); [fill(v,'#d4d0c8',x+w-10-q*10,y+2,x+w-3-q*10,y+10) for q in range(3)]; fill(v,'#ffffff',x+3,y+14,x+w-3,y+h-14)
    @lru_cache(None)
    def pic(): t=Cv(W,H); face(t,4); jpeg(t,0,0,W,H,1,8,7,34); return t
    def load(v,i):
        fill(v,'#3a6ea5'); x,y,w,h=60,12,180,154; win_(v,x,y,w,h,'LILJOKEZ_2007.JPG'); rows=min(h-29,[0,8,16,24,40,48,72,88,88,88,104,125][i]); t=pic()
        for yy in range(rows):
            for xx in range(w-6): v.p[(x+3+xx,y+14+yy)]=t.p.get((60+xx,24+yy),K)
        fill(v,'#ffffff',x+4,y+h-11,x+100,y+h-3); fill(v,'#2a3ad0',x+4,y+h-11,x+4+rows*96//125,y+h-3); plain(v,f'{rows*100//125}% 3 KB/S',x+142,y+h-11,1,'#000000')
    S.run(12,[5]*8+[10,5,5,12],load)
    def out(v,i):       # it gets out of the window
        city(v,i); foe(v,226,FL+6,1.35,'awe',rim=GR); X=40+i*24; t=pic()
        for bx in range(0,W,8):
            for by in range(0,H,8):
                r=random.Random(bx*31+by); 
                if bx+r.randrange(-30,30)<X-40: 
                    for a in range(8):
                        for b in range(8): v.p[(bx+a,by+b)]=t.p.get((bx+a,by+b),K)
        jpeg(v,max(0,X-70),0,min(W,X+30),H,.6,8,i,60)
    S.run(9,[4]*9,out)
    def squash(v,i):
        fill(v,PU[0]); foe(v,150,H+16,2.7,'awe' if i<4 else 'fall',eyes=True,rim='#d8d4e0',body='#3a2a5a'); B=[4,6,8,12,16,24,32,48,60][i]; jpeg(v,0,0,W,H,1,B,i,20); w=190; fill(v,'#000000',54,8,54+w+2,44); fill(v,'#d4d0c8',55,9,54+w+1,43); fill(v,'#0a246a',56,10,54+w,20); plain(v,'SAVE AS .JPG',96,12,1,'#ffffff'); q=[90,70,50,30,20,10,5,2,1][i]; plain(v,'QUALITY',84,27,1,'#000000'); fill(v,'#ffffff',112,28,212,33); fill(v,'#0a246a',110+q,25,114+q,36); plain(v,f'{q}%',230,27,1,'#8e1c1c')
    S.run(9,[6,6,5,5,5,5,5,6,12],squash)
    S.one(3,lambda v:white(v)); S.one(3,lambda v:white(v,'#000000')); S.one(3,lambda v:white(v))
    def broken(v,i): fill(v,'#ffffff'); k=2.6; x,y=150,82; o=Pen(v).at(x,y,(i%2)*3-1 if i<5 else 0,k); o.part(o.poly((-22,-26),(12,-26),(22,-16),(22,26),(-22,26)),'#f4f4f4','#c8ccd4',(1,-1)); o.part(o.poly((12,-26),(22,-16),(12,-16)),'#c8ccd4'); o.part(o.poly((-16,-14),(16,-14),(16,18),(-16,18)),'#7ab4e8',line=False); o.part(o.poly((-16,18),(-6,4),(2,12),(8,6),(16,18)),'#5aa84a',line=False); o.part(o.poly((-22,-2),(-10,4),(-2,-4),(8,4),(22,-4),(22,0),(8,8),(-2,0),(-10,8),(-22,2)),'#ffffff',line=False); d=o.at(6,2,20,.42); foe(v,int(x+4),int(y+34),.55,'fall',30,False,'#1a1428'); plain(v,'OPPONENT.JPG',150,160,1,'#6a6a6a')
    S.run(8,[4]*7+[12],broken)
    S.run(9,[5]*8+[18],lambda v,i:(city(v,i),foe(v,226,FL+12,1.1,'fall',-84,False),jpeg(v,170,FL-24,290,H,.75,8,3),put(v,n,laugh(i),110,FL+8,1.45),word(v,'2007 JPEG',150,8,3,GR,'#1f3a5a',0),i<5 and jpeg(v,0,0,W,H,.5-i*.1,8,i))); return S
def drac():
    n='DraculaFlow'; m=MV[n]; a_=A[n]; S=Scene(); R_=['#2a060c','#5a0e1a','#b41a2c','#ff6a5a']
    def cas(v,i): grad(v,['#0a0610','#140a18','#200e22','#2e1228']); disc(v,212,46,30,'#c8283a'); disc(v,212,46,26,'#e84a4a'); o=Pen(v); [o.part(o.poly((x-w,FL),(x+w,FL),(x+w,y),(x,y-22),(x-w,y)),'#0a0610',line=False) for x,w,y in ((24,14,70),(62,10,92),(278,16,80),(244,9,100))]; [fill(v,'#ff9a24',x,y,x+3,y+6) for x,y in ((22,84),(60,104),(276,96))]; floor(v,'#160a14','#5a1626')
    def bats(v,i,L,k=.6): [over(v,a_.bat(i+q,0,k)(a_),x,y) for q,(x,y) in enumerate(L)]
    S.run(7,[6]*7,lambda v,i:(cas(v,i),put(v,n,m['idle'][i%5],96,FL+8,1.7),foe(v,262-i*3,FL+6,1.4,'guard',rim=R_[2])))
    def fist(v,i): fill(v,R_[0]); radial(v,150,90,40,i,[R_[1],R_[2]],40); o=Pen(v); k=1+i*.32; x=214-i*12; o.part(o.limb(((330,40),(x+30*k,86)),(20*k,16*k)),'#120e1e','#0a0812',(3,-3),R_[2],(-2,2)); f=o.at(x,90,0,k); f.part(f.ell(0,0,26,24),'#120e1e','#0a0812',(3,-3),R_[2],(-2,2)); [f.part(f.ell(-22+abs(q-1.5)*2,-15+q*10,8,5.6),'#1e1830','#0a0812',(2,-1),R_[3],(-1,1)) for q in range(4)]
    S.run(7,3,fist)
    S.one(3,lambda v:white(v)); S.one(4,lambda v:(fist(v,6),mono(v,'#ffffff',R_[2]))); S.one(3,lambda v:white(v,'#000000'))
    def smoke(v,i):
        cas(v,i); put(v,n,m['hit'][0] if i<2 else m['idle'][i%5],110,FL+8,1.7); foe(v,184+min(i,6)*6,FL+6,1.4,'awe' if i>4 else 'guard',rim=R_[2]); r=random.Random(5); [disc(v,110+r.randrange(-60,60),FL-r.randrange(0,110)-i*4,max(0,r.randrange(12,26)-i*3),['#6a5a68','#8a7a86','#4a3e4c'][q%3]) for q in range(26) if r.randrange(12,26)-i*3>0]; bars(v,10)
    S.run(11,[5]*10+[10],smoke)
    def face(v,i): fill(v,R_[0]); i>4 and rays(v,150,90,16,i*.04,[R_[0],R_[1]]); head(v,n,D(h=-4),136,96,7); 
    def face2(v,i): face(v,i); i in (3,4,5) and [Pen(v).stroke('#ffffff',(x+(i-4)*14-6,102),(x+(i-4)*14+6,74),3) for x in (126,178)]; cutin(v,min(66,24+i*16))
    S.run(9,[5]*8+[8],face2)
    def line(v,i): face(v,7); T=("AIN'T NOTHING",'TO ME MAN'); [word(v,t,150,124+q*24,3,'#ffffff' if q==0 else R_[3],R_[1],-.1) for q,t in enumerate(T[:1+(i>1)])]
    S.run(5,[5,5,4,4,24],line)
    def charge(v,i): cas(v,i); fill(v,R_[0],0,FL,W,H); op=min(16,i*3); [ring(v,100,FL-46,20+((q*18+i*7)%70),4,R_[1+q%2],.9) for q in range(4)] ; put(v,n,D(open=op,b=(-1)**i*3,h=-6,fa=(84,90),al=(6+min(8,i),7+min(8,i)),lift=2),92,FL+8,1.7); foe(v,240,FL+6,1.4,'awe',rim=R_[3]); disc(v,150,FL-42,3+i*2,R_[2]); disc(v,150,FL-42,1+i*1.3,R_[3]); disc(v,150,FL-42,i*.7,'#ffffff'); bars(v,10)
    S.run(9,4,charge)
    def back(v,i):     # his own hit, sent back with interest: the same fist, in red, made of bats
        fill(v,R_[0]); streaks(v,i*3,[R_[1],R_[2]],24,0,H,(80,200),(1,4)); x=60+i*26; o=Pen(v); f=o.at(x,90,180,1.3+i*.1); f.part(f.ell(0,0,26,24),R_[2],R_[1],(3,-3),R_[3],(-2,2)); [f.part(f.ell(-22+abs(q-1.5)*2,-15+q*10,8,5.6),'#e0342a',R_[1],(2,-1),'#ffffff',(-1,1)) for q in range(4)]; r=random.Random(2); bats(v,i,[(x-40-r.randrange(120),r.randrange(16,160)) for _ in range(12)],.7); foe(v,262+max(0,i-5)*12,FL+10,1.7,'awe' if i<6 else 'fall',max(0,i-5)*20,i<6,R_[3]); bars(v)
    S.run(8,3,back); S.one(3,lambda v:white(v)); S.one(4,lambda v:(back(v,6),mono(v,'#000000',R_[2]))); S.one(3,lambda v:white(v,R_[3]))
    def fly(v,i): cas(v,i); t=Cv(1,1); k=1.4-i*.09; foe(t,170+i*5,110-i*7,max(.2,k),'fall',i*40,False,R_[3]); over(v,t); [ring(v,170,FL+4,30+i*20+q*22,5,R_[2+q]) for q in (0,1)] if i<8 else None; r=random.Random(6); bats(v,i,[(170+math.cos(q)*(20+i*14),100+math.sin(q)*(14+i*8)) for q in range(9)],.55); put(v,n,m['punch'][3],80,FL+8,1.7); shake(v,(-1)**i*max(0,5-i),0)
    S.run(10,4,fly)
    def end(v,i): cas(v,i); r=random.Random(3); put(v,n,m['win'][i%4],130,FL+8,1.7); [(fill(v,'#1a5a2a',x:=r.randrange(W),y:=(r.randrange(H)+i*7)%H,x+15,y+8),fill(v,'#8ad08a',x+1,y+1,x+14,y+7),plain(v,'$',x+8,y+1,1,'#1a5a2a',5)) for _ in range(22)]; foe(v,226,FL+12,1.1,'fall',-84,False,R_[2])
    S.run(8,[6]*7+[18],end); return S
ALL={'Flowery':flow,'Spamton':spam,'LilJokez':jokez,'DraculaFlow':drac}
if __name__=='__main__': main(ALL)
