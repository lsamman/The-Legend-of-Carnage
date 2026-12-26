"""The 6 7 Casino, Freddy Fazbear's Pizza, Cyber City and the Projects."""
import math,random
from scene import *
from stages1 import star,ball,hoop
GO,GD,GL=(222,170,60),(160,112,36),(255,224,130)
# ---------------------------------------------------------------- The 6 7 Casino: home of the 3 Year Contract Plan
def slot(L,x,y,c):
    L.rect(x,y,44,74,c,K,2); L.rect(x+3,y+2,38,18,dk(c,.7)); L.poly([(x-3,y+20),(x+47,y+20),(x+42,y+30),(x+2,y+30)],GO,K,1); L.rect(x+5,y+34,34,22,(20,16,24),K,1)
    for i,n in enumerate("677"): L.rect(x+7+i*11,y+36,9,17,(246,244,236)); L.text(x+8+i*11,y+41,n,(200,40,40) if i==0 else (40,60,160),1)
    L.rect(x+6,y+5,20,9,(30,24,34)); L.ell(x+34,y+10,3,3,GL); L.ell(x+22,y+74,20,13,c,K,2); L.rect(x+3,y+66,38,8,c); L.ctext(x+22,y+65,"OIL",GL,1); L.rect(x+44,y+38,5,3,K); L.rect(x+47,y+38,2,16,(180,180,194)); L.ell(x+48,y+56,3,3,(220,50,40),K)
def casino():
    far=Layer(); far.bands(0,H,[(60,24,40),(74,30,46),(90,36,52)])
    L=Layer(); re,rd=(142,30,42),(116,22,36); L.rect(0,60,W,H-60,re)
    for x in range(0,W,30): L.rect(x,60,15,H-60,rd)
    for y in range(110,H,40):
        for x in range(22+(y//40%2)*30,W,60): L.poly([(x,y-7),(x+5,y),(x,y+7),(x-5,y)],(176,60,62))
    L.rect(0,60,W,30,(92,52,30),K,2); L.rect(0,86,W,5,GO,K,1)
    for x in range(4,W,46): L.frame(x,65,38,18,(126,76,40),1)
    # alcove with the relic
    L.rect(300,60,150,160,GO,K,2); L.ell(375,220,75,44,GO,K,2); L.rect(302,62,146,160,GO); L.rect(312,62,126,156,(40,18,40)); L.ell(375,216,63,34,(40,18,40),None)
    for a in range(-60,241,20):
        an=math.radians(a); p=[(375,150)]+[(375+m*math.cos(math.radians(a+o)),150+m*math.sin(math.radians(a+o))) for m,o in((90,-4),(90,4))]
        L.poly([(max(313,min(437,q[0])),max(63,min(240,q[1]))) for q in p],(66,30,56))
    L.rect(345,60,60,42,(236,228,206),K,2); L.rect(340,98,70,8,(250,244,226),K,2); L.rect(350,106,50,74,(120,200,220),K,2); L.rect(352,108,46,70,(56,60,90)); L.rect(356,112,2,60,(150,210,230)); L.rect(346,178,58,6,GO,K,1); L.ctext(375,76,"RELIC",(140,40,46),1)
    for x in(262,452): L.rect(x,60,36,196,(234,186,80),K,2); L.rect(x+5,62,6,192,GL); L.rect(x+26,62,8,192,GD); L.rect(x-5,60,46,16,GO,K,2); L.rect(x-5,240,46,16,GO,K,2)
    # the marquee
    L.rect(236,262,278,70,(56,16,30),K,3); L.frame(242,268,266,58,GO,3); L.ctext(376,293,"THE 6 7 CASINO",GL,3,(130,20,30)); L.ctext(376,276,"TALLER THAN THE WIDENESS OF THE TALL",(255,150,120),1)
    for i,x in enumerate((6,58,110,162,210)): slot(L,x,62,((58,60,140),(150,40,60),(44,110,80))[i%3])
    for i,x in enumerate((496,548,600,652,704)): slot(L,x,62,((44,110,80),(58,60,140),(150,40,60))[i%3])
    for x,t,c in((28,"ALL IN",(255,120,200)),(150,"NFTS OK",(120,230,255)),(516,"NO PHONES",(255,120,200)),(630,"OIL BAR",(120,230,255))): w=len(t)*12+8; L.rect(x,166,w,24,(34,14,30),K,2); L.frame(x+2,168,w-4,20,c); L.text(x+5,172,t,c,2)
    for x in(140,610):                                                       # chandeliers
        L.rect(x-1,300,3,H-300,GD); 
        for r,y in((44,296),(30,278),(14,262)):
            L.ell(x,y,r,6,GO,K,1)
            for q in range(-r+4,r-2,8): L.rect(x+q,y-11,3,8,(220,240,250)); L.rect(x+q,y+4,3,6,(255,244,190))
    a,b=(150,34,46),(124,26,40); floor(L,58,a,b,None,gap=50,checker=True)
    for k,y,sx in((0,8,60),(1,24,54),(2,38,49),(3,49,45)):
        for i in range(-9,10): x=375+(i+.5*(k%2))*sx; L.poly([(x-9,y),(x,y+4),(x+9,y),(x,y-4)],GO); L.poly([(x-4,y),(x,y+2),(x+4,y),(x,y-2)],(255,234,160))
    L.rect(0,57,W,3,GO,K,1)
    for x0,f in((-40,1),(612,-1)):                                           # roulette and card tables at the edges
        L.rect(x0+30,30,16,30,(92,52,30),K,2); L.rect(x0+130,30,16,30,(92,52,30),K,2); L.ell(x0+88,66,92,16,(92,52,30),K,2); L.ell(x0+88,70,84,13,(30,110,70),K,1)
        X=x0+88+f*20; L.ell(X,73,30,9,(120,70,36),K,1); L.ell(X,75,24,7,(30,26,34))
        for i in range(18): an=i*math.pi/9; L.rect(round(X+20*math.cos(an)),round(75+5.6*math.sin(an)),3,2,(200,40,40) if i%2 else (240,236,224))
        L.ell(X,76,7,3,GO,K)
        for i,c in enumerate(((220,60,50),(60,90,200),(240,240,240))):
            for q in range(3+i): L.ell(x0+88-f*(30+i*13),70+q*3,6,2.5,c,K)
    for x in(222,506):                                                       # oil barrels
        L.rect(x,44,26,38,(44,44,56),K,2); L.rect(x+2,56,22,2,(80,80,96)); L.rect(x+2,68,22,2,(80,80,96)); L.ell(x+13,82,12,4,(70,70,86),K,1); L.ell(x+13,62,4,4,GL); L.poly([(x+9,63),(x+17,63),(x+13,70)],GL)
    fx=[]; b=[]
    for i in range(3):
        q=Layer(w=280,h=72); n=0
        for x in range(2,276,9):
            for y in(3,65): q.rect(x,y,4,4,(255,250,190) if (n//1+i)%3==0 else (200,110,40)); n+=1
        for y in range(12,62,9):
            for x in(2,272): q.rect(x,y,4,4,(255,250,190) if (n+i)%3==0 else (200,110,40)); n+=1
        b.append(q)
    fx.append(("bulbs",b,0,235,261,6,0,0)); c=[]
    for i in range(4):
        q=Layer(w=44,h=64); g=(255,244,170)
        for a in range(0,360,45): an=math.radians(a+i*11); q.line((22+14*math.cos(an),32+18*math.sin(an)),(22+20*math.cos(an),32+27*math.sin(an)),g if (a//45+i)%2 else (250,190,90))
        q.rect(11,16,22,32,(250,240,210),K,1); q.rect(8,46,28,5,(230,210,160),K,1); q.rect(8,13,28,5,(230,210,160),K,1); q.ctext(23,37,"3G",(190,30,40),1); [q.rect(14,33-k*4,16-k%2*4,1,(120,100,90)) for k in range(4)]; c.append(q)
    fx.append(("relic",c,0,353,110,5,0,1.5))
    return [(far,17),(L,0)],fx
# ---------------------------------------------------------------- Freddy Fazbear's Pizza: five nights
def bot(L,x,y,c,kind,ey=(250,250,240)):
    d=dk(c,.68); b=lt(c,.28)
    L.rect(x-13,y,9,26,c,K,2); L.rect(x+4,y,9,26,c,K,2); L.ell(x-9,y+3,8,5,d,K,1); L.ell(x+9,y+3,8,5,d,K,1)
    L.ell(x,y+40,18,20,c,K,2); L.ell(x,y+38,11,13,b)
    for s_ in(-1,1): L.line((x+s_*16,y+50),(x+s_*24,y+32),K,8); L.line((x+s_*16,y+50),(x+s_*24,y+32),c,5); L.ell(x+s_*24,y+30,5,5,c,K,1)
    if kind=='bear': [L.ell(x+s_*13,y+86,6,6,c,K,2) for s_ in(-1,1)]
    if kind=='bunny': [(L.ell(x+s_*8,y+98,5,16,c,K,2),L.ell(x+s_*8,y+97,2,11,b)) for s_ in(-1,1)]
    if kind=='bird': [L.line((x,y+86),(x+o,y+96),c,3) for o in(-5,0,5)]
    L.ell(x,y+72,18,17,c,K,2)
    if kind=='bird': L.poly([(x-9,y+68),(x+9,y+68),(x,y+60)],(240,150,40),K,1); L.rect(x-10,y+40,20,11,(250,250,244)); L.ctext(x,y+42,"EAT",(230,60,120),1)
    else: L.ell(x,y+65,11,8,b,K,1); L.ell(x,y+70,4,3,K); L.rect(x-8,y+59,16,3,(250,250,244),K,1)
    for s_ in(-1,1): L.ell(x+s_*7,y+77,4,4,ey,K,1); L.rect(x+s_*7-1,y+76,2,2,K)
    if kind=='bear': L.rect(x-13,y+88,26,3,K); L.rect(x-8,y+90,16,13,(24,22,30),K,1); L.rect(x-8,y+91,16,2,(150,40,50)); L.poly([(x-8,y+58),(x-8,y+50),(x+8,y+58),(x+8,y+50)],K); L.rect(x+24,y+30,3,14,(90,90,104)); L.ell(x+25,y+46,4,4,(60,60,74),K)
    if kind=='bunny': L.line((x-22,y+26),(x+20,y+44),(130,60,40),4); L.ell(x-16,y+28,10,9,(200,50,50),K,2); L.poly([(x-6,y+58),(x-6,y+51),(x+6,y+58),(x+6,y+51)],(200,40,50),K,1)
def freddy():
    far=Layer((14,12,24)); L=Layer(); wa,wd=(70,62,86),(58,50,74); L.rect(0,58,W,H-58,wa)
    for y in range(104,H,14): L.rect(0,y,W,1,wd); [L.rect(x,y,1,14,wd) for x in range((y//14%2)*14,W,28)]
    for i in range(0,W,12): L.rect(i,88,12,8,(230,226,214) if i//12%2 else (24,22,30)); L.rect(i,96,12,8,(24,22,30) if i//12%2 else (230,226,214))
    L.rect(0,58,W,30,(108,34,44)); L.rect(0,86,W,2,K); L.rect(0,104,W,2,K); L.rect(0,57,W,2,K)
    # show stage
    pu,pd=(104,50,140),(76,34,108); L.rect(236,60,278,176,(26,18,38),K,3)
    for x in range(240,512,17): L.rect(x,96,8,138,(38,26,54))
    for x in(268,320,430,480): star(L,x,206,7,(120,96,60))
    L.rect(226,58,298,40,(120,72,40),K,3); L.rect(229,92,292,5,(170,110,60)); [L.rect(x,60,1,32,(90,52,28)) for x in range(244,520,22)]; L.ctext(376,70,"FREDDY FAZBEAR'S PIZZA",(250,214,110),2,K)
    bot(L,300,98,(92,84,170),'bunny'); bot(L,376,100,(138,86,48),'bear'); bot(L,450,98,(232,196,70),'bird')
    for x,f in((236,1),(514,-1)):
        for i in range(3): X=x+f*i*11; L.poly([(X,234),(X+f*12,234),(X+f*(9-i*2),150),(X+f*(10-i*3),98),(X,98)],pu if i%2==0 else pd,K,1)
        for q in(120,160,200): star(L,x+f*11,q,4,(250,220,120))
    L.rect(226,226,298,22,pu,K,3); [L.ell(x,226,14,9,pu,K,2) for x in range(240,520,27)]; [L.rect(x-13,227,26,10,pu) for x in range(240,520,27)]
    for i,x in enumerate(range(240,520,27)): star(L,x,236,5,(250,220,120))
    # hallway to the office
    L.rect(96,58,70,118,(12,10,18),K,3); L.poly([(106,60),(156,60),(144,100),(118,100)],(34,30,46)); L.rect(118,100,26,56,(24,20,34)); L.rect(127,132,8,8,(250,220,120)); L.rect(100,180,62,16,(24,70,50),K,2); L.ctext(131,185,"OFFICE",(220,255,220),1)
    # Pirate Cove
    L.rect(572,58,138,138,(22,14,34),K,3); L.rect(562,56,158,14,(120,72,40),K,2)
    for i in range(8):
        x=576+i*16; 
        if i in(4,): continue
        L.poly([(x,192),(x+17,192),(x+(15 if i!=3 else 9),70),(x+(0 if i!=5 else 7),70)],pu if i%2 else pd,K,1)
    for x,y in((590,150),(612,108),(626,168),(684,128),(694,166),(668,96)): star(L,x,y,6,(250,240,200))
    L.poly([(560,192),(722,192),(710,214),(572,214)],(120,72,40),K,2); L.ctext(642,199,"PIRATE COVE",(250,220,130),2,K)
    L.rect(546,66,40,30,(236,226,200),K,2); L.ctext(566,83,"OUT OF",(180,40,40),1); L.ctext(566,73,"ORDER",(180,40,40),1); L.rect(564,56,4,10,(120,72,40),K,1)
    for x,t,c in((26,"FUN",(230,90,80)),(60,"EAT",(90,170,230)),(186,"PLAY",(240,200,80))): L.rect(x,122,30,42,(240,236,220),K,2); L.ell(x+15,146,9,9,c,K,1); L.rect(x+11,147,2,2,K); L.rect(x+17,147,2,2,K); L.ctext(x+15,126,t,K,1)
    for x in range(30,W,92):                                                 # paper stars and moons on strings
        y=300+(x//92%3)*22; L.line((x,H),(x,y),(120,112,140)); star(L,x,y-8,10,((240,210,90),(200,210,230),(230,110,120))[x//92%3],K)
    for x in(130,376,622): L.rect(x-1,340,3,H-340,K); L.poly([(x-26,318),(x+26,318),(x+10,340),(x-10,340)],(60,110,80),K,2); L.ell(x,317,14,5,(255,246,190),K,1)
    floor(L,58,(214,208,196),(40,36,50),None,gap=44,checker=True); L.tint(0,0,W,58,.82,to=None)
    for x in(130,376,622): L.tpoly([(x-40,57),(x+40,57),(x+86+(x-375)*.2,8),(x-86+(x-375)*.2,8)],.22,(255,240,170))
    for x0 in(-24,196,488,668):                                              # party tables
        if x0 in(196,488): continue
        L.poly([(x0,34),(x0+106,34),(x0+100,74),(x0+6,74)],(236,232,226),K,2); [L.poly([(x0+6+i*16,36),(x0+14+i*16,36),(x0+14+i*15,72),(x0+8+i*15,72)],(220,80,90)) for i in range(6)]
        L.rect(x0-2,72,110,7,(250,248,240),K,2)
        for i in range(3): X=x0+20+i*32; L.poly([(X-8,79),(X+8,79),(X,100)],((80,150,230),(240,190,60),(110,200,110))[i],K,1); L.ell(X,100,3,3,(255,255,255),K)
        for i in range(2): L.ell(x0+36+i*32,81,9,3,(250,250,250),K); L.poly([(x0+30+i*32,82),(x0+42+i*32,82),(x0+36+i*32,86)],(240,180,70),K)
    fx=[]; e=[]
    for i in range(8):                                                       # lids: they blink, and on the last beat their eyes go out
        q=Layer(w=180,h=24)
        for X,c in((14,(64,58,130)),(90,(100,60,32)),(164,(180,150,46))):
            y=9 if X!=90 else 11
            if i in(3,): [q.ell(X+s_*7,y,4,4,c,K,1) for s_ in(-1,1)]
            elif i==7: [(q.ell(X+s_*7,y,4,4,(16,14,20),K,1),q.rect(X+s_*7-1,y-1,2,2,(255,255,255))) for s_ in(-1,1)]
        if not any(any(r[3::4]) for r in q.b): q.px(0,0,wa) if False else None
        e.append(q)
    fx.append(("eyes",e,0,286,166,2,0,0)); p=[]
    for i in range(6):
        q=Layer(w=40,h=80); 
        if i>=3:
            o=min(i-3,1)*5; q.clip=(5,0,22,80); q.ell(10+o,52,13,14,(176,62,40),K,2); q.poly([(2+o,62),(4+o,76),(12+o,66)],(176,62,40),K,1); q.ell(14+o,54,4,4,(255,240,120),K,1); q.rect(14+o,53,2,2,K); q.ell(16+o,43,7,4,(220,140,100),K,1); q.ring(12+o,22,6,6,(200,204,216),2,-160,90); q.clip=None
        p.append(q)
    fx.append(("foxy",p,0,634,82,1.4,0,0))
    return [(far,17),(L,0)],fx
# ---------------------------------------------------------------- Cyber City: THE [neon] APPLE
def neon(L,x,y,t,c,k=2,bg=(18,14,34),pad=4):
    w=len(t)*6*k-k+pad*2; h=7*k+pad*2; L.rect(x,y,w,h,bg,K,1); L.frame(x+1,y+1,w-2,h-2,c); L.text(x+pad,y+pad,t,c,k); return w
def cyber():
    R=random.Random(12); far=Layer(); far.bands(0,H,[(88,30,110),(66,24,100),(46,20,86),(32,14,68),(20,10,48),(12,6,32),(7,4,20)],d=8); x=0
    for sh,(lo,hi) in(((44,20,84),(170,280)),((30,14,62),(130,230))):
        x=-6
        while x<W:
            w=R.randint(20,46); h=R.randint(lo,hi); far.rect(x,0,w,h,sh); c=((255,80,190),(80,230,255),(250,220,90),(120,255,170))[R.randint(0,3)]
            for y in range(h-8,110,-8):
                for i in range(x+4,x+w-4,6):
                    if R.random()<.3: far.rect(i,y,3,3,dk(c,.7) if R.random()<.7 else c)
            if R.random()<.4: far.rect(x+w//2,h,2,R.randint(8,26),sh); 
            x+=w+R.randint(-2,6)
    # Arasaka Tower, half castle, with the conveniently placed ladder
    t,td=(40,30,78),(28,20,58); far.rect(318,0,112,330,t,K,2); far.rect(402,2,26,326,td)
    for i in range(5): far.rect(312+i*27,326,16,20,t,K,2)
    far.rect(314,324,120,8,t); far.poly([(346,346),(402,346),(374,404)],td,K,2); far.rect(373,404,2,14,K); far.rect(375,408,16,8,(255,60,90))
    for y in range(40,320,16): [far.rect(q,y,7,9,(120,235,255) if R.random()<.35 else (22,14,46)) for q in range(328,398,14)]
    far.rect(336,268,76,20,(18,10,34),K,1); far.ctext(374,274,"ARASAKA",(255,70,90),1); far.rect(433,0,2,326,(170,160,200)); far.rect(441,0,2,326,(170,160,200)); [far.rect(433,y,10,1,(170,160,200)) for y in range(0,326,6)]
    M=Layer(); specs=((-10,120,206,(54,34,92)),(122,86,170,(38,44,96)),(500,96,184,(62,30,84)),(604,160,226,(36,36,86)))
    for x,w,h,c in specs:
        M.rect(x,0,w,h,c,K,2); M.rect(x+w-14,2,12,h-4,dk(c,.7)); M.rect(x-3,h-6,w+6,8,lt(c,.15),K,2)
        for y in range(h-24,70,-14):
            for i in range(x+8,x+w-20,13): M.rect(i,y,8,8,(255,226,130) if R.random()<.28 else (90,210,250) if R.random()<.16 else dk(c,.5),K,1)
    neon(M,6,150,"KROMER",(255,226,80),2); neon(M,18,176,"[BIG] DEALS",(255,90,190),1); neon(M,128,130,"BIT-KROMER",(110,250,170),1); M.rect(126,176,78,46,(14,10,28),K,2); M.frame(128,178,74,42,(255,120,210)); M.ctext(165,198,"GTA 6",(255,170,90),2); M.ctext(165,184,"SOON",(120,230,255),1)
    neon(M,508,140,"HYPERLINK",(120,230,255),1); neon(M,506,160,"BLOCKED",(255,80,90),1); neon(M,620,186,"JUPITER 2011",(190,150,255),1); neon(M,616,142,"SPECIL",(255,226,80),3)
    M.rect(224,190,3,24,K); M.line((60,206),(60,236),K,2); M.rect(56,234,9,4,(255,60,60))
    # the street
    L=Layer(); a,b=(52,46,78),(46,40,70); floor(L,44,a,b,None,rows=(0,8,18,30)); L.rect(0,44,W,16,(84,74,116),K,1); L.rect(0,56,W,3,(116,104,150)); [L.rect(x,45,1,12,(60,52,90)) for x in range(0,W,38)]
    R=random.Random(4); [L.px(R.randint(0,W-1),R.randint(0,43),((70,62,100),(38,32,60))[i%2]) for i in range(420)]
    for i in range(-3,4): x=375+i*130; L.poly([(x-26,20),(x+26,20),(x+24,24),(x-24,24)],(236,200,90))
    for x,y,w in((120,12,52),(290,34,34),(470,9,60),(640,32,40),(210,4,30)):                          # puddles of Baja Blast
        L.ell(x,y,w,w*.13+2,(40,190,176)); L.ell(x-4,y+1,w-8,w*.1+1,(80,230,206)); L.ell(x-w*.3,y+2,w*.2,1.6,(210,255,244)); L.rect(x+w*.2,y-1,w*.3,1,(255,140,220))
    # Flowery Cafe
    L.rect(14,58,176,96,(70,44,60),K,2); L.rect(26,60,30,64,(30,20,34),K,2); L.rect(30,86,22,34,(250,220,130),K,1); L.rect(70,74,108,48,(250,214,120),K,2); [L.rect(q,74,2,48,K) for q in(105,141)]; L.rect(70,96,108,2,(210,160,80)); L.rect(66,68,116,7,(110,70,60),K,1)
    for i in range(12): L.poly([(10+i*15.4,142),(25.4+i*15.4,142),(23+i*16,124),(7+i*16,124)],(250,214,60) if i%2 else (40,36,44),K,1)
    L.rect(26,152,152,22,(30,24,36),K,2); L.text(48,156,"FLOWERY CAFE",(250,224,90),1,kv=2); star(L,38,163,6,(255,240,140),None); star(L,168,163,6,(255,240,140),None)
    for x in(84,120,160): L.ell(x,82,8,6,(50,36,50)); L.rect(x-4,86,8,12,(90,60,80)); L.ell(x,101,5,5,(120,90,100))
    # memorial: the Jupiter 2011 incident
    st,sd=(150,146,172),(106,102,130); L.rect(520,56,96,14,sd,K,2); L.rect(530,68,76,34,st,K,2); L.rect(526,100,84,7,(180,176,200),K,2); L.ctext(568,88,"JUPITER",(60,54,84),1); L.ctext(568,77,"2011",(60,54,84),1); L.rect(565,106,7,12,sd,K,1)
    L.ell(568,142,27,27,(206,160,120),K,2); 
    for y,h,c in((150,6,(236,204,164)),(136,5,(170,110,84)),(126,4,(236,204,164))): [L.span(q,568-math.sqrt(max(0,625-(q-142)**2)),568+math.sqrt(max(0,625-(q-142)**2)),c) for q in range(y,y+h)]
    L.ell(576,133,6,3,(200,70,50)); 
    for x in(534,602): L.rect(x-2,58,5,7,(240,240,230)); L.rect(x-1,65,2,4,(255,190,70))
    # call box and lamps
    L.rect(652,56,38,92,(176,40,60),K,2); L.rect(657,64,28,64,(120,220,240),K,1); L.rect(670,64,2,64,K); L.rect(657,94,28,2,K); L.rect(656,132,30,11,(250,240,230),K,1); L.ctext(671,134,"CALL",(176,40,60),1); L.rect(660,74,8,12,(40,36,50))
    for x in(236,496): L.rect(x,56,5,128,(40,34,60),K,1); L.rect(x-14,180,33,5,(40,34,60),K,1); L.ell(x-10,177,7,5,(255,240,180),K,1); L.ell(x+15,177,7,5,(255,240,180),K,1)
    L.rect(270,56,34,18,(60,130,90),K,2); L.poly([(266,74),(308,74),(304,80),(270,80)],(80,160,110),K,2)
    fx=[]; ap=[]
    for i in range(6):                                                       # the neon apple
        q=Layer(w=110,h=96); on=i!=3; c=(255,70,110) if on else (110,30,60); g=(110,255,150) if on else (40,90,60)
        for r in(0,1): q.ring(42,54,17,19-r,c,2,60,300); q.ring(62,54,17,19-r,c,2,-120,120)
        q.ring(80,62,9,9,(20,10,48),7,100,260); q.line((52,72),(56,84),g,2); q.poly([(56,80),(70,90),(62,78)],g)
        q.ctext(54,22,"THE",(255,226,90) if on else (110,90,50),1); q.ctext(54,8,"[NEON]" if i%2 or not on else "[     ]",(120,240,255) if on else (50,90,110),1); ap.append(q)
    fx.append(("apple",ap,17,398,138,4,0,0)); s_=[]
    for i in range(4):
        q=Layer(w=26,h=74); q.rect(0,0,26,74,(16,10,30),K,1); [q.rect(6,58-k*17-(i%4>=k)*0,14,12,(255,120,220) if (k+i)%4 else (120,240,255)) for k in range(4)]; [q.poly([(9,60-k*17),(17,60-k*17),(13,68-k*17)],(16,10,30)) for k in range(4)]; s_.append(q)
    fx.append(("arrows",s_,17,212,96,5,0,0))
    return [(far,60),(M,17),(L,0)],fx
# ---------------------------------------------------------------- The Projects: gang-army superpower, home of Facebook (Pre-Cringe)
def crown(L,x,y,k,c=(250,206,70),ol=K): L.poly([(x-10*k,y),(x+10*k,y),(x+12*k,y+12*k),(x+5*k,y+6*k),(x,y+14*k),(x-5*k,y+6*k),(x-12*k,y+12*k)],c,ol,1); L.rect(x-10*k,y,20*k,max(1,int(2*k)),dk(c,.75)); [L.ell(x+o*k,y+h*k,1.6*k,1.6*k,(230,70,70)) for o,h in((-12,13),(0,15),(12,13))]
def robot(L,x,y,k,c=(96,110,130)):
    d,l=dk(c,.66),lt(c,.25); R=lambda a,b,w,h,q: L.rect(round(x+a*k),round(y+b*k),round(w*k),round(h*k),q,K,2)
    for s_ in(-1,1): R(-22 if s_<0 else 6,0,16,50,d); R(-26 if s_<0 else 4,0,22,12,c)
    R(-32,48,64,64,c); L.rect(round(x+12*k),round(y+50*k),round(18*k),round(60*k),d); R(-20,74,40,24,(30,34,46)); L.ctext(x,round(y+80*k),"TON",(120,250,160),2 if k>.9 else 1)
    for s_ in(-1,1): R(-52 if s_<0 else 34,58,18,50,d); R(-54 if s_<0 else 32,92,22,24,l); R(-52 if s_<0 else 36,40,16,18,c)
    R(-18,112,36,28,l); L.rect(round(x-14*k),round(y+122*k),round(28*k),round(8*k),(20,20,28)); [L.rect(round(x+o*k),round(y+123*k),round(7*k),round(6*k),(255,90,60)) for o in(-11,4)]; R(-3,140,6,12,d); L.ell(x,y+154*k,4*k,4*k,(255,90,60),K,1)
def projects():
    R=random.Random(21); far=Layer(); far.bands(0,H,[(250,160,90),(246,134,86),(228,106,92),(192,84,102),(146,68,108),(102,56,104),(66,44,90)],d=8)
    far.ell(520,190,44,44,(255,226,150)); far.ell(520,190,50,50,(255,196,120)) if False else None
    for y in range(152,184,7): far.rect(470,y,100,2,(246,134,86))
    for x,y,w in((90,300,120),(250,262,80),(640,290,130),(420,330,90)): [far.rect(x-w*s_/2+o,y+q*5,w*s_,5,(250,170,130) if q==0 else (232,130,120)) for q,(o,s_) in enumerate(((0,1),(8,.7),(-6,.4)))]
    # the National Spaceport over the treetops
    gy=150; far.rect(612,gy-20,64,14,(90,56,86)); far.rect(668,gy-10,10,104,(90,56,86)); [far.line((668,gy-8+i*13),(678,gy+4+i*13),(140,86,110)) for i in range(8)]; [far.rect(650,gy+20+i*28,20,3,(90,56,86)) for i in range(3)]
    far.poly([(628,gy-6),(656,gy-6),(656,gy+66),(642,gy+98),(628,gy+66)],(236,226,226),K,1); far.rect(648,gy-5,7,70,(190,170,184)); far.poly([(628,gy+66),(656,gy+66),(642,gy+98)],(200,60,60),K,1); far.poly([(628,gy+16),(618,gy-6),(628,gy-6)],(200,60,60),K,1); far.poly([(656,gy+16),(666,gy-6),(656,gy-6)],(200,60,60),K,1); far.ell(642,gy+48,5,5,(90,150,200),K,1)
    x=-6
    while x<W: w=R.randint(26,56); h=R.randint(140,206) if not 590<x<690 else R.randint(128,140); far.rect(x,0,w,h,(112,62,98)); [far.rect(R.randint(x+3,x+w-5),R.randint(110,h-6),2,3,(250,190,110)) for _ in range(7)]; x+=w+R.randint(-2,8)
    for x in range(-10,W,15): h=132+R.randint(-6,10); far.ell(x,h-12,14,16,(70,48,80))
    M=Layer(); br=((152,76,62),(134,64,58),(168,92,70))
    for i,(x,w,h) in enumerate(((-20,150,250),(150,104,206),(486,110,222),(612,170,262))):
        c=br[i%3]; M.rect(x,0,w,h,c,K,2); M.rect(x+w-16,2,14,h-4,dk(c,.72)); M.rect(x-3,h-8,w+6,9,dk(c,.6),K,2)
        for y in range(70,h-10,6): [M.rect(q,y,4,1,dk(c,.86)) for q in range(x+4+(y//6%2)*7,x+w-18,14)]
        for y in range(h-34,72,-26):
            for q in range(x+12,x+w-30,24):
                on=R.random(); M.rect(q,y,14,16,(255,216,120) if on<.45 else (70,60,84),K,2); M.rect(q+6,y,2,16,K); M.rect(q-1,y-4,16,3,dk(c,.6))
                if on>.86: M.rect(q+2,y-3,10,7,(120,126,140),K,1)
        M.rect(x+w//2-14,h+1,28,22,(110,76,60),K,2); M.poly([(x+w//2-17,h+22),(x+w//2+17,h+22),(x+w//2,h+36)],(80,54,50),K,2)
    robot(M,302,74,.86); robot(M,440,74,.7,(116,100,120))
    for x,y in((40,120),(660,130)): M.rect(x,y,48,70,(60,40,110),K,2); M.poly([(x+2,y+1),(x+24,y+15),(x+46,y+1)],None); M.line((x+1,y),(x+24,y+15),K,2); M.line((x+24,y+15),(x+47,y),K,2); crown(M,x+24,y+38,1.2)
    M.rect(176,150,60,22,(66,104,170),K,2); M.ctext(206,157,"FB [PRE-CRINGE]"[:2],(255,255,255),2)
    # the block
    L=Layer(); a,b=(96,88,100),(88,80,92); floor(L,46,a,b,None,rows=(0,10,22,34)); [L.px(R.randint(0,W-1),R.randint(0,45),((112,104,116),(74,66,80))[i%2]) for i in range(460)]
    wh=(226,214,204); L.ring(375,22,120,20,wh,2); L.line((375,0),(375,45),wh,2); L.poly([(0,10),(92,10),(78,40),(0,40)],(126,76,72)); L.line((0,10),(92,10),wh,2); L.line((92,10),(78,40),wh,2); L.line((0,40),(78,40),wh,2)
    L.poly([(W,10),(W-92,10),(W-78,40),(W,40)],(126,76,72)); L.line((W,10),(W-92,10),wh,2); L.line((W-92,10),(W-78,40),wh,2); L.line((W,40),(W-78,40),wh,2)
    L.rect(0,46,W,12,(150,138,142),K,1); L.rect(0,55,W,2,(184,172,174)); [L.rect(x,47,1,9,(112,100,108)) for x in range(0,W,44)]
    bw,bd=(172,104,84),(142,82,70); L.rect(150,56,190,54,bw,K,2)                                     # painted wall
    for y in range(60,108,8): L.rect(152,y,186,1,bd); [L.rect(x,y,1,8,bd) for x in range(152+(y//8%2)*8,338,16)]
    L.rect(146,106,198,7,(196,184,180),K,2); crown(L,176,70,1.3); L.text(200,86,"LONG LIVE",(120,240,255),2,K); L.text(200,66,"MF VROOM",(255,130,190),2,K)
    fc=(176,176,190)                                                                                  # chain link
    for x0,x1 in((346,560),):
        for i in range(x0-60,x1,7):
            for q in range(0,58): 
                for d_ in(i+q,i+58-q):
                    if x0<=d_<x1: L.px(d_,57+q,(132,128,146))
        for x in range(x0,x1+1,53): L.rect(x,56,4,62,fc,K,1)
        L.rect(x0,114,x1-x0+4,4,fc,K,1)
    hoop(L,646,-1); L.rect(576,56,4,104,(110,110,124),K,1); L.rect(548,142,60,16,(30,110,70),K,1); L.ctext(578,147,"O BLOCK 2",(255,255,255),1); L.rect(545,122,66,17,(40,80,160),K,1); L.ctext(578,127,"I-38 WEST",(255,255,255),1)
    L.rect(98,54,6,140,(70,66,80),K,1); L.rect(98,190,34,5,(70,66,80),K,1); L.ell(130,187,9,5,(255,236,170),K,1)
    L.rect(44,54,14,18,(206,60,48),K,2); L.ell(51,73,7,6,(206,60,48),K,1); L.rect(40,60,22,6,(206,60,48),K,1)                 # hydrant
    L.rect(392,56,5,14,(60,60,72)); L.rect(462,56,5,14,(60,60,72)); L.rect(384,68,92,6,(150,96,58),K,2); L.rect(384,80,92,6,(150,96,58),K,2); L.rect(390,74,3,12,K); L.rect(466,74,3,12,K); ball(L,430,82,8,t=1)
    L.rect(700,54,30,36,(80,120,96),K,2); L.poly([(696,90),(734,90),(728,97),(702,97)],(100,144,116),K,2); [L.rect(704+i*8,58,2,28,(60,92,74)) for i in range(4)]
    e=[]
    for i in range(4):
        q=Layer(w=26,h=8); 
        if i!=3: [q.rect(2+o,1,6,5,(255,90,60) if i%2==0 else (255,190,90)) for o in(0,13)]
        else: [q.rect(2+o,1,6,5,(70,24,24)) for o in(0,13)]
        e.append(q)
    v=[]
    for i in range(2):                                                       # the van that flies in
        q=Layer(w=96,h=58); q.rect(6,16,78,32,(222,214,196),K,2); q.poly([(64,46),(84,46),(90,30),(84,24),(64,24)],(222,214,196),K,2); q.poly([(68,43),(80,43),(85,31),(68,31)],(110,190,220),K,1); q.rect(8,26,56,5,(180,90,60)); q.rect(14,33,16,10,(110,190,220),K,1); q.rect(36,33,16,10,(110,190,220),K,1)
        [(q.ell(x,15,8,8,(40,38,46),K,1),q.ell(x,15,3,3,(180,180,190))) for x in(22,70)]; q.poly([(6,24),(0 if i else 3,20),(6,16)],(255,170,70)); q.rect(20,48,30,4,(180,170,150),K,1); v.append(q)
    return [(far,60),(M,17),(L,0)],[("eyesA",e,17,290,181,3,0,0),("van",v,40,80,238,8,7,4)]
