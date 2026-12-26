"""FS Martin Genius, Claude, Plankton, Boe Jiden, Tung Tung Tung Sahur"""
from cine import *
def martin():
    n='FSMartinGenius'; m=MV[n]; S=Scene(); NE=['#ff4fd8','#49f0ff','#b6ff3a','#ffd84a']; TW=A[n].TW
    def rave(v,i,cam=0): 
        grad(v,['#0a0614','#120a22','#1a0e30']); o=Pen(v)
        for q in range(4): a=math.sin(i*.7+q*1.6)*.5; x=40+q*74; o.part({z for z in o.poly((x-3,0),(x+3,0),(x+math.tan(a)*150+22,FL),(x+math.tan(a)*150-22,FL)) if (z[0]+z[1])%2==0},NE[q],line=False)
        floor(v,'#160c28','#ff4fd8'); [fill(v,NE[(q+i//2)%4] if (q+i//2)%3==0 else '#241640',q*30-8,FL+8,q*30+18,FL+12) for q in range(11)]; [fill(v,'#0c0818',x,70,x+38,FL) or disc(v,x+19,92,11+i%2,'#2a1c4a') or disc(v,x+19,126,15+(i+1)%2,'#2a1c4a') or disc(v,x+19,126,6,'#0c0818') for x in (0,262)]
    S.run(8,[4,4],lambda v,i:(rave(v,i),put(v,n,m['idle'][i%4],110,FL+8,2.0),foe(v,226,FL+6,1.3,'guard',rim='#49f0ff')))
    def tw(v,i): fill(v,'#0a0614'); i>3 and radial(v,176,70,30,i,NE,30); head(v,n,dict(TW,na=(100,170 if i<3 else 178)),150,96,5.6); i>3 and [ring(v,176,72,8+((i*7+q*14)%44),3,NE[q],1) for q in range(3)]; cutin(v,min(72,20+i*18))
    S.run(10,[3,3,3,5,4,4,4,4,4,6],tw)
    def glitch(t,amt,seed):
        r=random.Random(seed); sh={}; q={}
        for (x,y),p in t.p.items():
            b=y//7; sh.setdefault(b,(r.randrange(-amt,amt+1) if r.random()<.8 else 0,r.random())); d,z=sh[b]
            if z<amt/90: continue
            q[(x+d,y)]=p
            if d and (x+y)%2==0: q[(x+d-(9 if d>0 else -9),y)]=c('#49f0ff' if d>0 else '#ff4fd8')
        t.p=q
    S.run(6,3,lambda v,i:(rave(v,i),foe(v,226,FL+6,1.3,'guard',rim='#49f0ff'),put(v,n,TW,110,FL+8,2.0,fn=lambda t:glitch(t,8+i*16,i))))
    S.run(4,[7,7,7,6],lambda v,i:(rave(v,i),foe(v,226+(i%2)*3,FL+6,1.3,'guard',rim='#49f0ff'),word(v,'?',226,20-(i%2)*3,4,'#ffffff','#5a3a8a',0)))
    def server(v,x,y,k,i,ang=0):
        o=Pen(v).at(x,y,ang,k); o.part(o.poly((-26,-60),(26,-60),(26,0),(-26,0)),'#3a4a7a','#222c50',(4,-1),'#6a80c0',(-2,1)); o.part(o.poly((-22,-57),(22,-57),(22,-46),(-22,-46)),'#e8edf5',line=False)
        for a in range(5): o.part(o.poly((-22,-42+a*8),(22,-42+a*8),(22,-36+a*8),(-22,-36+a*8)),'#141a30',line=False); [o.part(o.poly((-20+b*5,-40+a*8),(-18+b*5,-40+a*8),(-18+b*5,-38+a*8),(-20+b*5,-38+a*8)),NE[(a*3+b+i)%4] if (a+b*2+i)%3 else '#2a3458',line=False) for b in range(8)]
        t=Cv(1,1); word(t,'MYSPACE',0,0,1,'#1a4ab0','#1a4ab0',0,d=0); X=[z for z,p in t.p.items() if p!=K]; [o.part(o.poly((a*1.0,-55+b),(a+1.05,-55+b),(a+1.05,-54+b+.05),(a,-54+b+.05)),'#1a4ab0',line=False) for a,b in X]
    def above(v,i): rave(v,i); foe(v,190,FL+34,1.5,'awe',rim='#ff4fd8'); y=78 if i>3 else 78; t=Cv(1,1); server(t,190,58,1.25,i); put(t,n,D(near=(-30,-60,20),far=(50,-40,10),na=(-130,-160),fa=(130,160),h=10),96,120,1.6); i<4 and glitch(t,(4-i)*14,i+9); over(v,t); bars(v,8)
    S.run(9,[3,3,3,3,5,5,5,5,6],above)
    def fallv(v,i): fill(v,'#1a0e30'); streaks(v,1,[],0); [Pen(v).stroke(NE[q%4],(q*23%W,(q*47+i*40)%H-30),(q*23%W,(q*47+i*40)%H+30),2) for q in range(20)]; server(v,150,[70,110,160,230][i],1.6+i*.35,i,(-1)**i*2)
    S.run(4,3,fallv); S.one(3,lambda v:white(v)); S.one(3,lambda v:(fill(v,'#000000'),server(v,150,150,2.1,0),mono(v,'#ff4fd8','#0a0614',60))); S.one(3,lambda v:white(v,'#49f0ff'))
    def crash(v,i):
        sh=(-1)**i*max(0,7-i); rave(v,i); crater(v,190,FL+8,60,'#0a0614','#ff4fd8'); server(v,190,FL+8,1.35,i,-6); [ring(v,190,FL+8,50+i*16+q*24,4,NE[q]) for q in range(2)] if i<7 else None; debris(v,190,FL,i,16,('#3a4a7a','#49f0ff','#ff4fd8')); r=random.Random(i)
        i<7 and [fill(v,NE[r.randrange(4)],x:=r.randrange(W),y:=r.randrange(H),x+r.randrange(10,60),y+r.randrange(1,4)) for _ in range(9)]; t=Cv(1,1); foe(t,236,FL+14,.9,'fall',-84,False,'#49f0ff'); over(v,t); shake(v,sh,0)
    S.run(9,[3,3,3,4,4,4,4,4,4],crash)
    def dance(v,i): rave(v,i); crater(v,190,FL+8,60,'#0a0614','#ff4fd8'); server(v,190,FL+8,1.0,i,-4); put(v,n,m['win'][i%4],186,FL-52,1.25); put(v,n,m['win'][(i+2)%4],0,0,1,col='#000000') if False else None; [word(v,t,66,16+q*24,2,NE[i%4],'#3a1a5a',0) for q,t in enumerate(('NEW','FRIEND','ADDED'))]; foe(v,66,FL+10,1.0,'fall',-84,False,'#49f0ff')
    S.run(8,[6]*7+[16],dance); return S
def claude():
    n='Claude'; m=MV[n]; S=Scene(); O=['#5a1c08','#c04a10','#ff7a1e','#ffe0a0']; I=m['idle']; W_=m['win']
    def bayou(v,i,dark=0):
        grad(v,['#3a5a6a','#5a7a7a','#8a9a7a','#c0b080'] if not dark else ['#0a1018','#121c24','#1c2a30','#2a3a38'],0,118); r=random.Random(6)
        for q in range(9): x=q*38-6+r.randrange(12); h=r.randrange(46,80); cl='#2a4438' if not dark else '#0c1614'; Pen(v).part(Pen(v).poly((x-3,118),(x+3,118),(x+1,118-h),(x-1,118-h))|Pen(v).ell(x,118-h,17,9)|Pen(v).ell(x+8,126-h,13,7),cl,line=False); [Pen(v).stroke(cl,(x-12+j*6,120-h),(x-12+j*6,134-h+j%3*4),1) for j in range(5)]
        fill(v,'#4a6a5a' if not dark else '#16241e',0,116,W,H); [fill(v,'#6a8a72' if not dark else '#24382e',(q*41+i*3)%W,120+q*5%34,(q*41+i*3)%W+18,121+q*5%34) for q in range(10)]; fill(v,'#3a4a38' if not dark else '#101a14',0,FL-4,W,H)
    S.run(7,[6]*7,lambda v,i:(bayou(v,i),put(v,n,I[i%5],86,FL+8,1.6),foe(v,228,FL+6,1.25,'guard')))
    def eye(v,i): fill(v,'#120a08'); i>2 and rays(v,150,90,16,i*.05,['#120a08','#2c1208','#421a0a']); head(v,n,D(h=0),150,96,7.4,fn=(lambda t:t.p.update({q:p if p not in(c('#ff7a1e'),c('#ffe0a0')) else c('#3a1a10') for q,p in t.p.items()})) if i<3 else None); i>2 and [disc(v,x,92,2+i%3,'#ffffff') for x in (133,187)]; cutin(v,min(70,22+i*18))
    S.run(9,[4,4,5,3,4,4,4,4,8],eye)
    S.run(6,[4,4,4,4,4,8],lambda v,i:(bayou(v,i,1),put(v,n,W_[i%4],110,FL+8,1.6),pillar(v,110,0,FL-64,2+i*2,i,O,1),foe(v,238,FL+6,1.2,'guard' if i<3 else 'awe',rim=O[2]),i>2 and [disc(v,238,FL+8,20+i*9,'#060a0a',5+i)]))
    def dc(v,x,y,k,i,ang=0,label=True):     # the building
        o=Pen(v).at(x,y,ang,k); o.part(o.poly((-70,-54),(70,-54),(70,0),(-70,0)),'#8d95a6','#5a6172',(6,-1),'#c4cbd8',(-3,2)); o.part(o.poly((-74,-60),(74,-60),(74,-53),(-74,-53)),'#5a6172','#3a4050',(0,-3))
        for a in range(4): o.part(o.poly((-58+a*32,-72),(-38+a*32,-72),(-38+a*32,-60),(-58+a*32,-60)),'#6a7284','#444b5c',(3,0)); o.part(o.ell(-48+a*32,-70,8,2.4),'#2a303c',line=False)
        for a in range(10):
            for b in range(4): o.part(o.poly((-64+a*13,-48+b*11),(-54+a*13,-48+b*11),(-54+a*13,-41+b*11),(-64+a*13,-41+b*11)),'#141822',line=False); [o.part(o.poly((-63+a*13+q*3,-45+b*11),(-61.4+a*13+q*3,-45+b*11),(-61.4+a*13+q*3,-43.4+b*11),(-63+a*13+q*3,-43.4+b*11)),['#ff7a1e','#49f0ff','#6ae06a'][(a+b*2+q+i)%3] if (a*3+b+q+i)%4 else '#2a303c',line=False) for q in range(3)]
    def under(v,i): grad(v,['#0a0c12','#141822','#1e2430']); r=random.Random(3); [disc(v,r.randrange(W),r.randrange(60),r.randrange(14,34),'#1a202c',r.randrange(6,12)) for _ in range(14)]; y=30+i*10; dc(v,150,y+8*i*.4,.9+i*.17,i); [flame(v,150+q*(50+i*9),y+10+i*4,6+i,i*3+q,(0,1),7,1.6) for q in (-1,0,1)]; foe(v,150,H+40,1.7,'awe',rim=O[2]); bars(v,8)
    S.run(9,[5,5,5,4,4,4,4,4,4],under)
    S.one(3,lambda v:white(v,O[3])); S.one(4,lambda v:(fill(v,'#000000'),dc(v,150,130,1.7,0),mono(v,'#ffffff','#5a1c08',90))); S.one(3,lambda v:white(v))
    def slam(v,i): sh=(-1)**i*max(0,8-i); bayou(v,i,1); [dust(v,214+q*70,FL+4,min(i,6),9,2.0+i*.1,('#8a8a7a','#5a5a50')) for q in (-1,0,1)]; dc(v,200,FL+8,1.15,i); [ring(v,200,FL+8,80+i*20+q*26,6,['#ffe0a0','#ff7a1e'][q],.2) for q in (0,1)] if i<8 else None; debris(v,200,FL,i,24,('#3a4a38','#5a6172','#8d95a6'),1.3); shake(v,sh,abs(sh)//2)
    S.run(10,4,slam)
    def end(v,i): bayou(v,i,1); dc(v,214,FL+8,1.05,i); [Pen(v).stroke('#0a0c10',(60+q*8,FL+4+q),(142,FL-6-q*6),2) for q in range(3)]; put(v,n,I[i%5] if i<2 else W_[i%4],214,FL-52,.95) ; t=Cv(1,1); foe(t,42,FL+12,1.0,'fall',-84,False,O[2]); over(v,t); i>2 and [word(v,t,92,12+q*24,2,O[2],O[0],0,O[3]) for q,t in enumerate(('THE GREAT','DATA CENTER'))]
    S.run(8,[5]*7+[18],end); return S
def plankton():
    n='Plankton'; m=MV[n]; S=Scene(); a_=A[n]
    def sea(v,i): grad(v,['#2a9ac0','#3ab0cc','#54c4d4','#7ad8dc'],0,120); r=random.Random(2); [Pen(v).part(Pen(v).ell(x:=r.randrange(W),y:=r.randrange(8,90),R:=r.randrange(8,18))-Pen(v).ell(x,y,R-3),'#6ad0dc',line=False) for _ in range(9)]; fill(v,'#e8d890',0,118,W,H); fill(v,'#d0bc70',0,118,W,120); [disc(v,r.randrange(W),r.randrange(124,H),r.randrange(2,6),'#d8c880',2) for _ in range(20)]; [disc(v,(q*37+11)%W,(q*53-i*7)%118,2+q%3,'#c0f0f0') for q in range(9)]
    def chair(v,x,y,ang,k):
        q=Pen(v).at(x,y,ang,k)
        for c0,c1 in (((-5,-14),(-5,14)),((5,-14),(5,14))): q.part(q.cap(c0,c1,1),'#a9b0ba','#6c7480',(1,0))
        q.part(q.poly((-6,-16),(6,-16),(6,-7),(-6,-7)),'#c9d0da','#838b98',(2,-1),'#eef2f8',(-1,1)); q.part(q.poly((-6,-1),(6,-1),(7,3),(-7,3)),'#c9d0da','#838b98',(2,-1),'#eef2f8',(-1,1))
    S.run(8,[6]*8,lambda v,i:(sea(v,i),foe(v,206,H+10,2.6,'guard'),put(v,n,m['idle'][i%5] if i>1 else m['walk'][3],70,FL+8,1.0)))
    def eye(v,i): fill(v,'#12302a'); i>2 and rays(v,150,90,20,i*.07,['#12302a','#1c4a3e','#c23030'] if i>5 else ['#12302a','#1c4a3e']); t=draw(n,D(face='yell' if i>5 else 'face',ant=(-1)**i*8,look=0),7,1,(140,196)); over(v,t); cutin(v,min(74,20+i*18))
    S.run(10,[4]*9+[8],eye)
    def meas(v,i):     # it really is average sized
        fill(v,'#e8edf5'); [fill(v,'#c4d4ea',x,0,x+1,H) for x in range(0,W,14)]; [fill(v,'#c4d4ea',0,y,W,y+1) for y in range(0,H,14)]; chair(v,120,92,0,4.2); o=Pen(v); fill(v,'#ffd84a',196,18,212,152); fill(v,K and '#000000',196,18,197,152); [fill(v,'#000000',197,20+q*11,197+(9 if q%3==0 else 5),21+q*11) for q in range(12)]
        i>0 and [Pen(v).stroke('#d83a2a',(120,24),(194,24),2),Pen(v).stroke('#d83a2a',(120,152),(194,152),2)]; i>1 and word(v,'AVERAGE',150,70,5,'#d83a2a','#5a1210',-.1)
    S.run(4,[8,8,6,22],meas)
    def jump(v,i): fill(v,'#2a9ac0'); radial(v,150,170,30,i,['#54c4d4','#7ad8dc','#ffffff'],40); foe(v,214,H+24,2.3,'awe'); t=Cv(1,1); y=150-i*13; put(t,n,D(a=-10-i*3,chair=(-8,-34,-40-i*6),face='yell',ant=-30,near=(-16,-46),far=(26,-30)),84+i*7,y,1.4+i*.14); over(v,t); bars(v,8)
    S.run(7,[4,4,4,4,4,4,12],jump)
    def spin(v,i): fill(v,'#0a2a3a'); streaks(v,i*4,['#54c4d4','#7ad8dc','#ffffff'],30,0,H,(100,260),(1,3)); [chair(v,70+i*18-g*16,100-i*2+g*3,i*70-g*30,2.4+i*.45) for g in (0,)]; bars(v)
    S.run(9,2,spin)
    S.one(3,lambda v:(white(v),foe(v,170,H+10,2.6,'awe',rim='#ffffff',body='#000000'),chair(v,150,70,70,5.4))); S.one(3,lambda v:(foe(v,170,H+10,2.6,'awe',rim='#ffffff',body='#000000') or (white(v),foe(v,170,H+10,2.6,'awe',rim='#ffffff',body='#000000'),chair(v,150,70,70,5.4),mono(v,'#ffd84a','#b4141c')))); S.one(3,lambda v:white(v,'#000000')); S.one(3,lambda v:white(v))
    def clang(v,i): sea(v,i); sh=(-1)**i*max(0,7-i); foe(v,206+i*3,H+10+i*6,2.6,'fall',i*9,False); chair(v,170-i*9,70-i*7+i*i*1.3,i*50,2.6); r=random.Random(1); o=Pen(v); i<6 and (o.part(o.poly(*[(196+math.cos(q/16*2*math.pi)*(66 if q%2 else 40),62+math.sin(q/16*2*math.pi)*(46 if q%2 else 28)) for q in range(16)]),'#ffd84a','#ff9a24',(2,-2),lw=2),word(v,'CLANG!',196,48,4,'#d83a2a','#5a1210',-.15)); shake(v,sh,0)
    S.run(9,[4]*9,clang)
    def end(v,i): sea(v,i); foe(v,190,FL+16,1.5,'fall',-84,False); chair(v,190,FL-30,0,1.7); put(v,n,m['win'][i%4],190,FL-28,1.35); i>1 and [word(v,t,96,10+q*20,2,'#ffffff','#1a5a6a',0) for q,t in enumerate(('AVERAGE SIZED','METAL CHAIR'))]
    S.run(8,[6]*7+[18],end); return S
def boe():
    n='BoeJiden'; m=MV[n]; S=Scene(); B=['#0a2a7a','#2a6ae0','#8ac8ff','#ffffff']; Rr=['#7a1010','#e0342a','#ffa08a','#ffffff']
    def lawn(v,i,dk=0): grad(v,['#8ac0e8','#a4d0ee','#c0e0f4'] if not dk else ['#0c1230','#141c48','#1e2a62'],0,112); o=Pen(v); w=lambda a:'#f2f2ee' if not dk else '#5a6496'; fill(v,w(0),96,62,204,112); o.part(o.poly((120,62),(180,62),(150,44)),w(0),'#c4c6ce' if not dk else '#444c7a',(0,-3)); [fill(v,'#c4c6ce' if not dk else '#444c7a',x,64,x+3,110) for x in range(124,180,10)]; [fill(v,'#3a5a8a' if not dk else '#ffd84a',x,78,x+6,92) for x in (102,111,186,195)]; fill(v,'#5aa850' if not dk else '#16304a',0,112,W,H); fill(v,'#4a9444' if not dk else '#10243c',0,136,W,H)
    punch=dict(m['punch'][1]); hands=D(a=6,h=-6,near=(-34,-10),far=(38,4),na=(-50,10),fa=(-60,-10)); fire=D(a=14,h=-8,near=(-44,-20),far=(46,0),na=(80,90),fa=(86,94),al=(12,12))
    S.run(7,[6]*7,lambda v,i:(lawn(v,i),put(v,n,m['walk'][0] if i<3 and i%2 else m['idle'][i%5],80,FL+8,1.8),foe(v,226,FL+6,1.3,'guard')))
    def face(v,i): fill(v,'#0c1230'); i>3 and rays(v,150,90,18,i*.06,B[:2]+['#0c1230']); head(v,n,D(h=-4),150,94,7); i>3 and [disc(v,x,98,2+i%3,B[3]) for x in (150,205)]; cutin(v,min(66,20+i*14))
    S.run(9,[4]*8+[8],face)
    def charge(v,i): lawn(v,i,1); R=3+i*1.7; x,y=52,FL-40; [disc(v,x,y,R*f+(i%2),cl) for f,cl in ((1.5,B[0]),(1.15,B[1]),(.8,B[2]),(.45,B[3]))]; put(v,n,hands,84,FL+8,1.8); r=random.Random(i); [Pen(v).stroke(B[2],(x+math.cos(a)*(R+26),y+math.sin(a)*(R+26)),(x+math.cos(a)*(R+12),y+math.sin(a)*(R+12)),1) for a in [r.random()*6.3 for _ in range(9)]]; foe(v,240,FL+6,1.3,'guard',rim='#ffa08a'); debris(v,84,FL-4,(i%5)*.6,8,('#16304a','#24487a')); bars(v,8)
    S.run(10,4,charge)
    def clash(v,i):       # the other beam comes first, and it is not enough
        lawn(v,i,1); mid=[260,200,150,128,124,128,150,196,250,320][i]; put(v,n,fire,62,FL+8,1.8); foe(v,262,FL+6,1.3,'guard' if i<7 else 'awe',rim=Rr[2]); 
        if i<9: beam(v,min(mid,250),250,FL-52,14+(i%2)*2,i,Rr,2)
        if i>1: beam(v,116,mid,FL-52,16+i*2.2,i+3,B,2); [disc(v,mid,FL-52,R_+(i%2)*3,cl) for R_,cl in ((26+i,B[1]),(18+i,B[2]),(11+i,B[3]))]; r=random.Random(i); [Pen(v).stroke('#ffffff',(mid,FL-52),(mid+math.cos(a)*50,FL-52+math.sin(a)*44),1) for a in [r.random()*6.3 for _ in range(8)]]
        shake(v,(-1)**i*2,0); bars(v,8)
    S.run(10,[4,4,4,5,5,5,4,4,4,4],clash)
    def shout(v,i): fill(v,B[0]); radial(v,150,90,40,i,B[1:],46); head(v,n,D(h=-10+i%2*3,a=0),46,112,4.4); word(v,'JIDEN',206,34,5-(i<1)*2,'#ffffff',B[0],-.15,B[2]); i>1 and word(v,'JLAST!!!!',206,88,3+(i==2),'#ffd84a','#8e1c1c',-.15,'#fff0a0'); shake(v,(-1)**i*2,0)
    S.run(8,[4,4,4,4,4,4,4,12],shout)
    def huge(v,i): fill(v,B[0]); beam(v,0,W,90,30+i*16,i,B,5); f=Cv(1,1); foe(f,150+i*18,150-i*4,1.6,'fall',i*20,False,B[3],mix=(B[2],.4)); over(v,f); shake(v,(-1)**i*4,(i%3-1)*2)
    S.run(6,3,huge); S.one(4,lambda v:white(v))
    def end(v,i): lawn(v,i,1); fill(v,'#0a1424',90,FL-6,W,FL+2); boom(v,262,FL-10,min(i,5),.8) if i<6 else [disc(v,240+q*14,FL-((i*6+q*11)%70),5-(q%3),'#3a4470') for q in range(5)]; foe(v,214,FL+12,1.0,'fall',-84,False,B[2]); P=m['walk'][1+i%2] if i>4 else fire; put(v,n,P,74,FL+8,1.8)
    S.run(12,[5]*11+[14],end); return S
def tung():
    n='TungTungTungSahur'; m=MV[n]; S=Scene(); lie=m['dead'][1]; GO=['#5a3a08','#c08a1a','#ffd84a','#fff7d0']
    def night(v,i): grad(v,['#0c0a1c','#16122c','#221a3e','#30244e'],0,124); stars(v,3,60,100); disc(v,236,40,20,'#f0e8c8'); disc(v,229,36,17,'#16122c'); fill(v,'#1a1428',0,122,W,H); o=Pen(v); [o.part(o.poly((x-9,124),(x+9,124),(x+9,106),(x-9,106))|o.ell(x,106,9,8),'#2c2444',line=False) for x in (30,84,262)]
    S.run(7,[8,8,8,8,8,8,14],lambda v,i:(night(v,i),put(v,n,lie,130,FL+4,1.7),foe(v,238,FL+6,1.3,'guard'),word(v,'R.I.P.',130,46,3,'#9c8ac0','#2c2444',0) if i>1 else None,[disc(v,130+math.sin(i*1.4+q)*40,86+math.cos(i+q*2)*10,1.4,'#000000') for q in range(3)]))
    def eyes(v,i): fill(v,'#0c0a1c'); t=draw(n,dict(spin=-90,near=(80,90),far=(96,90),face='shut' if i<4 else 'angry',look=0),5,1,(350,100)); over(v,t); cutin(v,34 if i<4 else 60); i==4 and white(v)
    S.run(8,[8,8,6,4,3,4,4,10],eyes)
    def rise(v,i): fill(v,'#16122c'); i>2 and rays(v,150,150,20,i*.05,['#16122c','#221a3e',GO[0]]); fill(v,'#1a1428',0,FL,W,H); put(v,n,[lie,m['getup'][3],m['getup'][3],m['idle'][0],m['idle'][1],m['win'][0],m['win'][1]][i],150,FL+6,1.55,col='#0a0812' if i<5 else None,rim=GO[2]); i>2 and foe(v,262,FL+6,1.1,'awe',rim='#5a4a8a'); bars(v,8)
    S.run(7,[6,5,5,6,5,6,10],rise)
    def mog(v,i):      # the mog: hard top light, sparkle, meter goes off the scale
        fill(v,'#07060c'); i>2 and rays(v,104,70,16,i*.03,['#07060c','#120e1c']); t=draw(n,D(face='angry' if i>5 else 'face',near=(0,0),far=(0,0),look=-.6),4.6,1,(104,262)); S_=set(t.p); t.p={(x,y):p if y<96 or (x+y)%2==0 or x<110 else c('#2a1408') for (x,y),p in t.p.items()}; over(v,t)
        i>3 and [Pen(v).part(Pen(v).poly((x-R,y-1),(x+R,y-1),(x+R,y+1),(x-R,y+1))|Pen(v).poly((x-1,y-R),(x+1,y-R),(x+1,y+R),(x-1,y+R)),'#ffffff',line=False) for x,y,R in ((146,128,6+(i%3)*4),)]
        fill(v,'#ffffff',206,24,232,152); fill(v,'#0c0a14',208,26,230,150); h=min(120,6+i*13); fill(v,GO[1] if i<7 else '#e0342a',210,148-h,228,148); word(v,'MOG',262,26,3,GO[2],GO[0],0); foe(v,266,FL+18-i*0,max(.35,1.0-i*.07),'awe',eyes=True)
    S.run(11,[5]*10+[10],mog)
    B=m['punch']
    def swing(v,i): fill(v,GO[0]); radial(v,190,90,30,i,GO[1:],50); put(v,n,B[0] if i<2 else B[1],96,FL+12,1.75); t=Cv(1,1); foe(t,214+(i-2)*30 if i>2 else 210,FL+6-(i-2)*30 if i>2 else FL+6,1.4,'awe' if i<3 else 'fall',(i-2)*30 if i>2 else 0,False); over(v,t); bars(v,8)
    S.run(3,[8,5,3],swing); S.one(3,lambda v:(swing(v,2),mono(v,'#ffffff','#000000'))); S.one(3,lambda v:(swing(v,2),mono(v,GO[2],'#8e1c1c'))); S.one(3,lambda v:white(v)); S.run(3,3,lambda v,i:swing(v,i+3))
    def fly(v,i): night(v,i); x,y=150+i*11,110-i*10; k=max(.12,1.2-i*.14); [disc(v,150+q*11*i/8,110-q*10*i/8,max(1,5-q*.4),'#4a3a70') for q in range(8)]; t=Cv(1,1); foe(t,x,y,k,'fall',i*50,False,GO[3]); i<8 and over(v,t); 
    def fly2(v,i): fly(v,min(i,8)); i>7 and (lambda R:(Pen(v).part(Pen(v).poly((238-R,30),(238,29),(238+R,30),(238,31.6))|Pen(v).poly((236.6,30-R),(238,30),(239.4,30-R)) |Pen(v).poly((236.8,30),(239.4,30),(238,30+R)),'#ffffff',line=False)))([4,12,20,10,3][min(i-8,4)])
    S.run(13,[3]*8+[3,3,5,3,5],fly2)
    def end(v,i): night(v,i); put(v,n,m['win'][i%4],150,FL+10,1.45); word(v,'STARTS MOGGING',150,8,3,GO[2],GO[0],-.12,GO[3])
    S.run(6,[6]*5+[18],end); return S
ALL={'FSMartinGenius':martin,'Claude':claude,'Plankton':plankton,'BoeJiden':boe,'TungTungTungSahur':tung}
if __name__=='__main__': main(ALL)
