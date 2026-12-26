"""The Court, the Shadow Realm, the Galactic Senate and the Twelve Towers. Each function returns (layers far->near [(Layer,z)], fx [(name,[Layer..],z,x,y,fps,drift,bob)])."""
import math,random
from scene import *
# ---------------------------------------------------------------- The Court: where Chris must be beaten
def ball(L,x,y,r,c=(226,120,44),d=(182,82,28),h=(250,160,72),ol=K,t=2):
    L.ell(x,y,r,r,c,ol,t)
    for q in range(int(y-r+t),int(y+r-t)):
        k=(r-t)**2-(q+.5-y)**2
        if k>0:
            e=math.sqrt(k); a=max(-e,.35*e+ (y-q)*.25); L.span(q,round(x+a),round(x+e),d)
    L.ell(x-r*.4,y+r*.45,r*.22,r*.15,h)
    L.line((x-r+t,y),(x+r-t,y),ol,t); L.line((x,y-r+t),(x,y+r-t),ol,t)
    for sg in(-1,1):                                                         # the two curved seams, kept inside the ball
        for i in range(400):
            a=math.radians(i*.9); X=x+sg*r*1.25+r*.85*math.cos(a); Y=y+r*.95*math.sin(a)
            if (X-x)**2+(Y-y)**2<(r-t)**2: L.rect(round(X)-t//2,round(Y)-t//2,t,t,ol)
def hoop(L,x,f=1):
    st,sd=(150,150,166),(96,96,112)
    L.rect(x-f*26-9,56,18,12,(60,60,74),K,2); L.rect(x-f*26-4,66,8,96,st,K,2); L.rect(x-f*26,68,2,92,sd)
    L.poly([(x-f*26,150),(x-f*26,162),(x,176),(x,166)],st,K,2)
    L.poly([(x,146),(x+f*7,140),(x+f*7,208),(x,214)],(238,238,246),K,2); L.poly([(x+f*2,158),(x+f*5,155),(x+f*5,178),(x+f*2,181)],(238,238,246),(206,60,44),1)
    a,b=(x+f*8,x+f*34); lo,hi=min(a,b),max(a,b)
    for i in range(0,27,4): L.line((lo+i,156),(lo+4+i*.68,136),(236,236,240)); L.line((lo+26-i,156),(lo+22-i*.68,136),(206,206,216))
    L.rect(lo,155,hi-lo+1,4,(224,84,40),K,1)
def court():
    far=Layer(); far.bands(0,H,[(196,84,40),(222,108,44),(240,138,52),(248,170,72),(252,200,104),(254,220,140),(255,234,172)])
    ball(far,375,210,84,(250,150,58),(226,112,44),(255,204,120),(150,62,30),4)
    for r,n in((96,2),(108,3)): far.ring(375,210,r,r,(255,226,150),n)
    for i,(x,y,w) in enumerate(((90,240,90),(180,286,60),(560,262,100),(650,214,80),(300,322,70),(470,336,54))):
        for q,(o,s_) in enumerate(((0,1),(6,.7),(-8,.55))): far.rect(x-w*s_/2+o,y+q*5,w*s_,5,(255,240,196) if q else (246,196,124))
    L=Layer(); wall,wd,wl=(214,138,46),(176,104,34),(238,172,70)
    L.rect(0,60,W,H-60,wall)
    for y in range(84,H,24):
        L.rect(0,y,W,1,wd)
        for x in range((y//24%2)*30,W,60): L.rect(x,y,1,24,wd)
    L.rect(0,60,W,20,wd); L.rect(0,78,W,3,wl); L.rect(0,59,W,2,K)
    for x in (20,138,492,610):                                               # tall windows onto the sunset
        if x==138: x=126
        if x==492: x=504
        x0,x1=x+16,x+78; L.rect(x0-6,98,x1-x0+12,190,wd); L.ell((x0+x1)/2,288,37,40,wd); L.rect(x0-3,101,x1-x0+6,187,K); L.ell((x0+x1)/2,288,34,37,K)
        L.rect(x0,104,x1-x0,184,None); L.ell((x0+x1)/2,288,31,34,None)
        for q in (150,196,242,288): L.rect(x0,q,x1-x0,3,K)
        L.rect((x0+x1)/2-1,104,3,218,K); L.rect(x0-10,92,x1-x0+20,8,wl,K,1)
    L.clip=(0,98,W,H); L.ell(375,196,135,135,wd); L.rect(240,92,270,104,wd); L.ell(375,196,130,130,K); L.rect(245,98,260,98,K); L.ell(375,196,126,126,None); L.rect(249,102,252,94,None); L.clip=None
    for a in(60,120): L.line((375,196),(375+126*math.cos(math.radians(a)),196+126*math.sin(math.radians(a))),K,3)
    for a in(300,450): L.rect(a-1,102,3,94,K)
    L.rect(249,195,252,3,K); L.rect(232,92,286,10,wl,K,1)
    for x in (-39,79,207,513,641,759):                                       # columns
        L.rect(x+3,60,30,H-60,(232,162,60),K,2); L.rect(x+7,62,6,H-64,(250,198,102)); L.rect(x+25,62,6,H-64,(182,108,36))
        for q in (18,): L.rect(x+q,62,1,H-64,(196,124,42))
        L.rect(x-3,60,42,14,(196,116,38),K,2); L.rect(x-1,300,38,10,(196,116,38),K,2)
    for i,(x,a,b,c) in enumerate(((40,"BALLED","FROM THE GRAVE",(150,40,52)),(222,"CHRIS","WAR CRIMES MVP",(44,74,132)),(528,"CHRIS","GOD MODE 2008",(44,74,132)),(710,"THE","DROUGHT",(150,40,52)))):
        x=x-23; L.poly([(x,218),(x+46,218),(x+46,150),(x+23,138),(x,150)],c,K,2); L.rect(x-3,217,52,4,(240,210,110),K,1); L.ctext(x+23,204,a,(250,230,150),1)
        for k,w in enumerate(b.split(' ')): L.ctext(x+23,192-k*10,w,(255,255,255),1)
    # jumbotron
    L.rect(300,414,4,H-414,K); L.rect(446,414,4,H-414,K); L.rect(270,338,210,76,(44,38,52),K,3); L.rect(276,344,198,64,(20,18,28)); L.rect(276,404,198,4,(80,70,92))
    L.ctext(320,392,"CHRIS",(250,176,60),1); L.ctext(430,392,"YOU",(90,220,240),1); L.ctext(320,362,"99",(250,90,60),3); L.ctext(430,362,"0",(90,220,240),3); L.ctext(375,368,"4TH",(255,255,255),1); L.ctext(375,348,"IT'S STILL YOU",(250,220,120),1)
    c1,c2=(206,136,70),(194,124,60); floor(L,62,c1,c2,(164,98,44),gap=30)
    for x0 in (36,142,250,344,438,520,626):                                               # window light on the boards
        L.tpoly([(x0,61),(x0+62,61),(x0+62+(x0+31-375)*.35,0),(x0+(x0+31-375)*.35,0)],.32,(255,232,150))
    wh=(250,240,220); L.rect(0,56,W,2,wh); L.line((375,0),(375,57),wh,2); L.ring(375,30,86,22,wh,2); L.ell(375,30,34,9,(206,60,44)); L.ring(375,30,34,9,wh,2)
    for f,x in((1,0),(-1,W)): L.poly([(x,14),(x+f*130,14),(x+f*112,48),(x,48)],(176,52,46)); L.line((x,14),(x+f*130,14),wh,2); L.line((x+f*130,14),(x+f*112,48),wh,2); L.line((x,48),(x+f*112,48),wh,2)
    hoop(L,112,1); hoop(L,638,-1)
    for x in(168,190,556,578,600): ball(L,x,64,7,t=1)
    L.rect(156,55,56,3,(90,90,104),K,1); L.rect(544,55,68,3,(90,90,104),K,1)
    fx=[]; m=[]
    for i in range(4):
        q=Layer(w=202,h=68)
        for k in range(26): q.rect(4+k*8 if k<26 else 0,64,3,3,(255,240,150) if (k+i)%4==0 else (150,90,40))
        m.append(q)
    fx.append(("bulbs",m,0,274,342,5,0,0))
    return [(far,60),(L,0)],fx
# ---------------------------------------------------------------- The Shadow Realm: where the universes went
def universe(r,c,seed):
    R=random.Random(seed); L=Layer(w=2*r+4,h=2*r+4); o=r+2; L.ell(o,o,r,r,dk(c,.42),lt(c,.35),1)
    for a in range(2):
        for i in range(int(r*4)):
            t=i/(r*4); an=a*math.pi+t*7; d=t*r*.78; L.rect(round(o+d*math.cos(an)),round(o+d*.62*math.sin(an)),2 if t<.6 else 1,2 if t<.4 else 1,mix((255,255,255),c,min(1,t*1.3)))
    for i in range(r): x,y=R.uniform(-.8,.8)*r,R.uniform(-.8,.8)*r; (x*x+y*y<(r*.8)**2) and L.px(o+x,o+y,(255,255,255))
    L.ring(o,o,r-3,r-3,lt(c,.7),1,110,160); return L
def shadow():
    R=random.Random(5); far=Layer(); far.bands(0,H,[(30,18,52),(24,14,46),(18,10,38),(13,8,30),(9,6,22),(6,4,16)],d=8)
    for i in range(9):
        x,y,w=R.randint(0,W),R.randint(90,360),R.randint(60,170)
        for k in range(5): far.dither(x-w*(1-k*.18)/2,y+k*4,w*(1-k*.18),4,(52,26,84) if i%2 else (30,30,84),4 if k in(0,4) else 2)
    for i in range(46): far.px(R.randint(0,W-1),R.randint(80,H-1),(96,80,140))
    for x,y,r,c,s_ in((120,300,20,(90,120,220),1),(250,212,13,(200,90,160),2),(330,330,26,(110,200,180),3),(470,250,17,(220,150,70),4),(560,322,30,(150,90,220),5),(660,228,14,(90,200,110),6),(60,204,11,(220,90,90),7),(420,180,9,(150,150,220),8),(700,360,18,(200,200,110),9)):
        u=universe(r,c,s_); far.paste(u,x-r-2,y-r-2)
    # what is left of Club Shadowban, on a rock
    M=Layer(); rk,rd,rl=(52,42,74),(34,27,52),(76,62,104)
    def rock(x,y,w,h):
        R2=random.Random(x); p=[(x-w/2,y),(x+w/2,y)]; n=7
        for i in range(n+1): t=1-i/n; p.append((x-w/2+w*t+R2.uniform(-6,6)*(0<i<n),y-(h*(1-abs(2*t-1)**1.6))*R2.uniform(.72,1)-6))
        M.poly(p,rk,K,2)
        for i in range(6): a=x-w*.36+i*w*.14; M.poly([(a,y-8),(a+w*.05,y-8),(a+w*.02,y-h*R2.uniform(.3,.7))],rd)
        M.rect(x-w/2+2,y-4,w-4,4,rl)
    rock(375,112,330,74); rock(110,196,90,40); rock(655,176,110,46); rock(620,318,60,26); rock(150,322,50,22)
    wa,wd,wl=(68,48,92),(46,32,66),(98,70,126)
    M.rect(250,112,250,112,wa,K,2)
    for y in range(116,224,12):
        M.rect(252,y,246,1,wd)
        for x in range(252+(y//12%2)*12,498,24): M.rect(x,y,1,12,wd)
    M.poly([(420,226),(438,196),(452,208),(470,168),(488,180),(504,150),(504,230)],None); M.line((420,224),(438,196),K,2); M.line((438,196),(452,208),K,2); M.line((452,208),(470,168),K,2); M.line((470,168),(488,180),K,2); M.line((488,180),(499,154),K,2)
    M.rect(346,112,58,70,(12,8,20),K,3); M.rect(350,112,24,66,(38,26,56),K,1); M.rect(368,142,3,6,(200,170,90))
    for x in(270,304): M.rect(x,140,22,30,(16,10,26),K,2); M.line((x+2,142),(x+19,166),(60,44,84)); M.line((x+12,142),(x+4,160),(60,44,84))
    M.rect(262,190,146,30,(26,18,40),K,2); M.frame(264,192,142,26,(90,60,120)); M.text(270,205,"CLUB",(108,84,140),1); M.text(270,195,"SHADOWBAN",(108,84,140),1)
    for x,y,a in((214,112,0),(520,112,1)): M.rect(x,y,16,60-a*24,(80,64,108),K,2); M.rect(x-4,y,24,7,(98,80,128),K,2); M.rect(x+3,y+8,3,46-a*24,(116,96,148))
    M.line((110,198),(110,240),K,4); M.poly([(104,238),(140,246),(136,222),(106,216)],(70,40,84),K,2); M.poly([(630,178),(684,178),(676,212),(640,206)],(44,60,84),K,2); M.text(644,186,"RIP",(120,140,170),1)
    # the dance floor
    L=Layer(); T=[(58,34,92),(28,18,46)]; floor(L,60,T[0],T[1],(16,10,28),gap=40,rows=(0,10,21,33,43,52),checker=True)
    for x in range(0,W,3):
        h=58+int(3*math.sin(x*.11)+3*math.sin(x*.37+1)); 
        for y in range(h,70): L.span(y,x,x+3,None)
        L.rect(x,h-2,3,2,K); L.rect(x,h-5,3,3,(104,72,150))
    for x in range(60,W,150): L.tpoly([(x,57),(x+36,57),(x+50+(x-375)*.3,0),(x-16+(x-375)*.3,0)],.16,(150,90,220))
    for x,y in((196,18),(212,26),(300,10),(318,16),(446,24),(462,14),(566,20),(580,28)):            # outlines of feet in the dust
        for o in(0,8): L.ring(x+o,y+(o//4),4,2,(140,120,170),1); L.rect(x+o+5,y+(o//4)-1,2,2,(140,120,170))
    R=random.Random(9)
    for i in range(170): L.px(R.randint(0,W-1),R.randint(2,52),(120,100,150))
    def speaker(x,h,f):
        L.rect(x,44,44,h,(34,28,46),K,2); L.rect(x+3,46,38,h-6,(46,38,62)); 
        for y,r in((64,14),(94,14),(120,9)):
            if y+r<44+h: L.ell(x+22,y,r,r,(22,18,30),K,2); L.ell(x+22,y,r-5,r-5,(64,54,84)); L.ell(x+22,y,3,3,(22,18,30))
        L.line((x+4,44+h-10),(x+20,44+h-26),K); L.line((x+20,44+h-26),(x+14,44+h-40),K)
    speaker(30,100,0); speaker(78,64,0); speaker(676,100,0); speaker(628,70,0)
    # the phone that made the realm weep
    L.rect(520,42,36,20,(74,60,102),K,2); L.rect(516,60,44,7,(100,84,132),K,2)
    fx=[]; ph=[]
    for i in range(4):
        q=Layer(w=60,h=70); g=(150,230,255); r=24+(0,2,4,2)[i]
        for a in range(0,360,30): q.line((30+r*.72*math.cos(math.radians(a+i*8)),36+r*math.sin(math.radians(a+i*8))),(30+(r+4)*.72*math.cos(math.radians(a+i*8)),36+(r+4)*math.sin(math.radians(a+i*8))),g)
        q.rect(18,18,24,38,(24,24,30),K,1); q.rect(20,19,20,36,(200,200,212)); q.rect(21,24,18,27,(120,214,255)); q.rect(28,20,4,3,(120,120,134))
        for a in range(3):
            for b in range(4): q.rect(23+a*5,26+b*6,4,4,((250,120,90),(120,220,110),(250,220,90),(230,120,220))[(a+b+i)%4])
        ph.append(q)
    fx.append(("phone",ph,0,508,50,6,0,2))
    sg=[]
    for i in range(6):
        q=Layer(w=140,h=24); on=i not in(2,4)
        if on: q.text(8,13,"CLUB",(255,120,230),1); q.text(8,3,"SHADOWBAN" if i!=5 else "SHADOW",(130,230,255),1)
        else: q.text(8,3,"SHADOW",(80,120,160),1)
        sg.append(q)
    fx.append(("sign",sg,17,262,192,7,0,0))
    db=[]
    for i in range(4):
        q=Layer(w=44,h=60); q.rect(21,36,2,24,K); q.ell(22,22,17,17,(150,140,180),K,2)
        for y in range(8,38,5):
            for x in range(6,38,5):
                if (x+2-22)**2+(y+2-22)**2<200: q.rect(x,y,4,4,((238,236,255),(120,108,150),(180,150,220),(96,150,190))[(x//5+y//5*2+i)%4])
        db.append(q)
    fx.append(("disco",db,17,440,222,5,0,1.5))
    for j,(x,y,r,c) in enumerate(((210,268,16,(230,110,180)),(520,160,11,(110,220,230)),(610,250,20,(240,180,90)))): fx.append((f"uni{j}",[universe(r,c,20+j)],40,x,y,1,(.5,-.7,.35)[j],3))
    return [(far,60),(M,17),(L,0)],fx
# ---------------------------------------------------------------- The Galactic Senate, on the planet of Patrick
def pod(k=1.0,c=(206,112,140),who=None,num=''):
    w,h=int(74*k),int(44*k); L=Layer(w=w+6,h=h+34); x=w/2+3; by=4+h*.36
    L.poly([(x-w*.18,4),(x+w*.18,4),(x+w*.44,by),(x-w*.44,by)],dk(c,.6),K,2)
    L.ell(x,by+h*.18,w/2,h*.3,dk(c,.45),K,2)
    if who:
        s,sh=who; L.ell(x,by+h*.52,w*.11,h*.26,s,K,1); L.rect(x-w*.17,by+h*.04,w*.34,h*.28,sh,K,1)
    L.poly([(x-w/2+1,by+h*.2),(x+w/2-1,by+h*.2),(x+w*.44,by-h*.06),(x+w*.2,by-h*.16),(x-w*.2,by-h*.16),(x-w*.44,by-h*.06)],c,K,2)
    L.rect(x-w*.42,by+h*.13,w*.84,2,lt(c,.45)); star(L,x,by+h*.0,h*.11,(250,226,120)); return L
def star(L,x,y,r,c,ol=None,a0=90):
    p=[]
    for i in range(10): a=math.radians(a0+i*36); q=r if i%2==0 else r*.45; p.append((x+q*math.cos(a),y+q*math.sin(a)))
    L.poly(p,c,ol,1)
def senate():
    far=Layer((78,40,78)); base=[(66,32,70),(84,42,82),(104,54,94),(126,68,106),(150,84,118),(176,104,132)]
    far.bands(0,H,base,d=6)
    for i in range(-14,15): far.line((375+i*20,60),(375+i*66,H),(92,46,86),2)                         # ribs of the bowl
    for r,(y,n,k) in enumerate(((92,17,.42),(132,15,.52),(178,13,.62),(230,11,.74),(290,9,.88),(356,8,1.0),(430,7,1.14))):
        far.rect(0,y-6,W,3,(58,28,62)); far.rect(0,y-3,W,2,(200,130,150))
        for i in range(n):
            x=(i+.5+(r%2)*.25)*W/n; q=pod(k,mix((150,78,112),(206,112,140),r/6)); far.paste(q,int(x-q.w/2),int(y-10+abs(x-375)*.05))
    star(far,375,252,46,(250,170,180),(150,70,100)); far.ell(362,258,4,6,(255,255,255),K); far.ell(388,258,4,6,(255,255,255),K); far.px(363,257,K); far.px(387,257,K); far.ring(375,246,10,7,(120,40,70),2,200,340)
    M=Layer()
    for x,y,k,w in((92,128,1.25,((236,196,160),(90,90,110))),(236,96,1.0,None),(520,102,1.0,((150,210,120),(110,60,130))),(664,140,1.3,None),(20,214,1.1,None),(730,226,1.1,((230,180,150),(150,60,60)))):
        q=pod(k,(214,120,150),w); M.paste(q,x-q.w//2,y); M.poly([(x-6,y),(x+6,y),(x+3,y-14),(x-3,y-14)],(150,220,250)); 
    L=Layer(); a,b=(168,92,122),(150,78,110); floor(L,62,a,b,(112,54,86),gap=48)
    L.ell(375,24,250,34,(196,116,142)); L.ring(375,24,250,34,(250,226,160),2); L.ring(375,24,214,28,(140,70,102),2); star(L,375,0,1,(0,0,0))
    p=[]
    for i in range(10): an=math.radians(90+i*36); q=1 if i%2==0 else .45; p.append((375+120*q*math.cos(an),24+21*q*math.sin(an)))
    L.poly(p,(250,206,120),(140,70,102),1)
    L.rect(0,60,W,4,K); L.rect(0,64,W,5,(250,226,160)); L.rect(0,69,W,2,K)                             # rail round the platform
    for x in range(8,W,34): L.rect(x,58,6,34,(206,112,140),K,1); L.rect(x+1,59,1,31,(240,170,190))
    L.rect(0,90,W,6,(226,136,160),K,1); L.rect(0,93,W,1,(255,206,216))
    for y in range(64,90):
        for x in range(0,W): pass
    L.rect(332,58,86,60,(120,62,94),K,2); L.poly([(326,118),(424,118),(412,132),(338,132)],(150,82,114),K,2); star(L,375,86,18,(250,226,120),K); L.rect(356,132,3,18,(70,70,84)); L.rect(390,132,3,14,(70,70,84)); L.ell(357,152,4,5,(40,40,50),K); L.ell(391,148,4,5,(40,40,50),K); L.rect(368,132,14,3,(250,250,240),K)
    for x,c in((70,(140,220,90)),(596,(140,220,90))):                                                  # drapes: green with purple flowers
        L.poly([(x,H+3),(x+84,H+3),(x+84,150),(x+63,140),(x+42,150),(x+21,140),(x,150)],c,K,2)
        for i in range(10):
            for j in range(3):
                fx_,fy=x+16+j*27+(i%2)*9,172+i*36
                if fx_<x+76:
                    for an in range(0,360,72): L.ell(fx_+5*math.cos(math.radians(an)),fy+5*math.sin(math.radians(an)),3,3,(150,80,190))
                    L.ell(fx_,fy,2,2,(200,150,230))
        L.tint(x+58,142,20,H-142,.86)
    g=(190,40,50)                                                                                      # Bon Jovi left his guitar
    L.line((196,60),(216,140),(120,72,40),5); L.poly([(204,136),(224,130),(226,152),(212,152)],(60,30,24),K,1); L.ell(192,62,15,15,g,K,2); L.ell(198,82,11,11,g,K,2); L.ell(195,68,4,4,(20,16,20)); L.line((190,54),(218,146),(230,230,230))
    q=pod(1.15,(226,130,156)); fx=[("podA",[q],8,150,186,1,.9,3),("podB",[pod(.95,(206,112,140),((240,220,200),(70,80,140)))],30,560,200,1,-.7,4)]
    return [(far,60),(M,17),(L,0)],fx
# ---------------------------------------------------------------- The Twelve Towers: Hank stands on the twelfth
def tower(L,x,w,h,n,c,seed,big=False):
    R=random.Random(seed); d=dk(c,.72); L.rect(x,0,w,h,c,K,1); L.rect(x+w-w//4,0,w//4-1,h-1,d); L.rect(x+2,h-6,w-4,2,lt(c,.18))
    for y in range(h-46,20,-9):
        for i in range(x+5,x+w-6,7):
            on=R.random(); L.rect(i,y,4,5,(250,214,120) if on<.34 else (170,210,240) if on<.4 else dk(c,.5))
    k=2; L.rect(x+w//2-15,h-30,30,20,dk(c,.45),K,1); L.ctext(x+w//2,h-27,str(n),(250,236,190),k)
    if seed%3==0: L.rect(x+w//2-1,h,2,22,K); L.rect(x+w//2-2,h+22,4,4,(240,60,50))
    elif seed%3==1: L.rect(x+6,h,w-12,7,d,K,1)
    else: L.poly([(x+4,h),(x+w-4,h),(x+w//2,h+16)],d,K,1)
def towers():
    R=random.Random(3); far=Layer(); far.bands(0,H,[(56,44,92),(44,40,90),(34,36,84),(26,30,74),(18,22,60),(12,16,46),(8,11,34)],d=8)
    for i in range(130): far.px(R.randint(0,W-1),R.randint(190,H-1),(200,210,240) if i%4 else (255,255,255))
    far.ell(596,318,36,36,(236,234,214),(120,124,150),1); far.ell(584,326,7,6,(212,208,186)); far.ell(606,306,9,8,(212,208,186)); far.ell(604,334,4,4,(212,208,186))
    x=0
    while x<W: w=R.randint(18,40); h=R.randint(120,170); far.rect(x,0,w,h,(24,24,54)); [far.px(R.randint(x+2,x+w-3),R.randint(100,h-4),(150,130,90)) for _ in range(5)]; x+=w-2
    for i,(x,w,h) in enumerate(((24,48,226),(158,52,268),(262,44,232),(356,48,282),(474,48,250))): tower(far,x,w,h,i+1,(52,54,96),i+11)
    M=Layer()
    for i,(x,w,h) in enumerate(((66,62,206),(196,66,176),(290,60,214),(404,64,182),(520,70,210),(640,62,172))): tower(M,x,w,h,i+6,((70,74,122),(84,70,116))[i%2],i+30)
    L=Layer(); a,b=(98,98,112),(90,90,104); floor(L,60,a,b,(76,76,90),gap=54); R=random.Random(8)
    for i in range(500): L.px(R.randint(0,W-1),R.randint(0,57),((120,120,134),(72,72,86))[i%2])
    ye=(236,196,70); L.ring(375,28,150,25,ye,3); L.ring(375,28,138,22,ye,1); L.ctext(376,18,"12",ye,6,kv=3)
    L.rect(0,58,W,26,(120,112,124),K,2); L.rect(0,80,W,8,(154,146,158),K,2)
    for x in range(20,W,40): L.rect(x,60,1,20,(96,88,102))
    # propane tank
    def tank(x,y,w,h,t):
        L.rect(x+14,y-12,8,14,(70,70,84),K,2); L.rect(x+w-22,y-12,8,14,(70,70,84),K,2)
        L.ell(x+h/2,y+h/2,h/2,h/2,(226,226,232),K,2); L.ell(x+w-h/2,y+h/2,h/2,h/2,(226,226,232),K,2); L.rect(x+h/2,y,w-h,h,(226,226,232)); L.rect(x+h/2,y,w-h,2,K); L.rect(x+h/2,y+h-2,w-h,2,K)
        L.rect(x+h/2-4,y+2,w-h+8,h*.24,(172,172,186)); L.rect(x+h/2,y+h-9,w-h,3,(255,255,255)); L.ctext(x+w/2,y+h*.34,t,(200,50,40),2); L.rect(x+w/2-8,y+h-1,16,8,(150,150,164),K,2)
    tank(34,68,150,46,"PROPANE"); 
    for i,x in enumerate((560,588,616)): L.rect(x,60,22,32,(232,232,238),K,2); L.rect(x+15,62,5,28,(180,180,194)); L.ell(x+11,92,11,7,(232,232,238),K,2); L.rect(x+6,98,10,6,(120,120,134),K,1); L.rect(x+2,74,18,6,(206,50,40))
    L.rect(654,60,70,40,(134,136,150),K,2); L.ell(689,80,16,16,(60,62,76),K,2)                         # air conditioner
    for an in range(0,180,45): L.line((689-13*math.cos(math.radians(an)),80-13*math.sin(math.radians(an))),(689+13*math.cos(math.radians(an)),80+13*math.sin(math.radians(an))),(150,152,168),2)
    # sign on struts
    for x in(30,196): L.rect(x,84,5,64,(80,76,92),K,1)
    L.rect(14,142,204,58,(186,44,38),K,3); L.frame(19,147,194,48,(250,226,150),2); L.ctext(116,173,"HANK HILL",(255,255,255),2,K); L.ctext(116,152,"PROPANE EMPIRE",(250,214,90),2,K)
    # grill
    L.rect(224,58,4,26,(60,60,72)); L.rect(242,58,4,26,(60,60,72)); L.ell(235,90,18,12,(196,50,40),K,2); L.rect(216,89,38,3,K); L.rect(231,102,8,3,K); L.rect(530,58,5,120,(80,76,92),K,1); L.rect(522,150,21,3,(80,76,92)); L.rect(525,162,15,3,(80,76,92))
    beam=[]
    for i in range(1):
        q=Layer(w=250,h=400); 
        for y in range(400):
            w=6+y*.16; x=20+y*.42
            for xx in range(int(x),int(x+w)):
                if (xx+y)%2==0 and (y<200 or (xx//2+y//2)%2==0 or y<300 and y%4<2): q.px(xx,y,(150,166,214) if y<200 else (110,126,180))
        beam.append(q)
    b2=Layer(w=250,h=400); b2.paste(beam[0],0,0,True)
    he=[]
    for i in range(2):
        q=Layer(w=84,h=40); g=(66,84,70); q.ell(34,18,20,12,g,K,2); q.poly([(50,20),(78,24),(78,28),(50,26)],g,K,1); q.rect(74,22,5,14,g,K,1); q.ell(24,19,9,7,(150,200,220),K,1); q.rect(20,4,30,2,K); q.line((26,6),(28,10),K); q.line((42,6),(40,10),K); q.rect(33,29,3,5,K)
        q.rect(4 if i else 20,34,62 if i else 28,2,(180,186,196)); q.text(32,14,"DOD",(230,230,210),1); he.append(q)
    fx=[("beamA",beam,60,60,120,1,5,0),("beamB",[b2],60,430,120,1,-6,0),("heli",he,40,430,262,14,-3,4)]
    r=[Layer(w=6,h=6),Layer(w=6,h=6)]; r[0].ell(3,3,3,3,(255,80,60)); r[1].ell(3,3,2,2,(120,30,30)); fx.append(("lamp",r,0,530,178,2,0,0))
    return [(far,60),(M,17),(L,0)],fx
