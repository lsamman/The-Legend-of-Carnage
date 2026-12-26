"""Character-select art for all 14: banner tiles (34x102, the game's own shape), pixel name logos, and wiki cutouts sized like the game's photos."""
import os,sys,math,random,subprocess,json
from body import *; import pngio
HERE=os.path.dirname(os.path.abspath(__file__)); TXT=os.environ.get('TXT','/private/tmp/claude-501/s/940870951540/scratchpad/txt/txt')
NAMES=['Kanye','SteveJobs','Chris','RFK','HankHill','FSMartinGenius','Claude','Flowery','Plankton','BoeJiden','Spamton','TungTungTungSahur','LilJokez','DraculaFlow']
# ---- banners
def shape(x,y):   # 0 outside, 1 white rim, 2 inside
    d=min(x,33-x)
    def ins(x,y,m):
        d=min(x,33-x)-m; top=1+m*2.24; e=16-(y-top)/2 if y<top+32 else 0
        if y<1+m*2.2 or d<max(0,math.floor(e+.5)): return False
        n=69-m*2.24                    # notch
        return not (y>=n and d>16-m-(y-n)/2) and y<=100
    return 0 if not ins(x,y,0) else 2 if ins(x,y,2) else 1
TG={'Kanye':('#ff9a3c','#7a2a10'),'SteveJobs':('#e8ecf2','#7d8794'),'Chris':('#ffd27a','#c46a1c'),'RFK':('#58e07a','#0d4a24'),'HankHill':('#ffe06a','#c98a1c'),'FSMartinGenius':('#ff4fd8','#2a1060'),'Claude':('#e2743a','#5a1c0c'),'Flowery':('#fff07a','#4a8a2c'),'Plankton':('#8ad0ff','#1c3f8a'),'BoeJiden':('#ff6a6a','#1c2f7a'),'Spamton':('#ff7ad0','#ffd02a'),'TungTungTungSahur':('#ffc88a','#5a2c10'),'LilJokez':('#b8f06a','#3a7a2c'),'DraculaFlow':('#c2243a','#2a0610')}
def native(path,s,dx,dy,crop=None):
    w,h,b=pngio.read(path); out={}
    for y in range(h):
        for x in range(w):
            q=(y*w+x)*4
            if b[q+3]>127:
                for i in range(s):
                    for j in range(s): out[(x*s+i+dx,y*s+j+dy)]=tuple(b[q:q+3])
    return out
def tile(n):
    import cast1,cast2,chris,human
    a,z=[c(v) for v in TG[n]]; px={}
    for y in range(102):
        for x in range(34):
            k=shape(x,y)
            if k==1: px[(x,y)]=(255,255,255)
            elif k==2: t=min(1,max(0,(y+((x-16)**2)*.02)/72)); q=math.floor(t*6)/6; px[(x,y)]=tuple(int(a[i]+(z[i]-a[i])*q) for i in range(3))
    v=Cv(1,1); P={'Kanye':(2.0,1),'SteveJobs':(2.0,1),'RFK':(2.0,1),'HankHill':(2.0,1),'FSMartinGenius':(2.0,1)}
    A={**cast1.CAST,**cast2.CAST}
    if n in ('Flowery','Spamton'):
        f=f'ref/{"flowery_native.png" if n=="Flowery" else "spamton_native.png"}'; f=f if os.path.exists(f) else f'out/{n}/idle_0.png'
        w,h,b=pngio.read(f); xs=[x for y in range(h//2) for x in range(w) if b[(y*w+x)*4+3]>127]; top=min(y for y in range(h) if any(b[(y*w+x)*4+3]>127 for x in range(w))); s=2 if n=='Spamton' else 2; hx=(min(xs)+max(xs)+1)/2 if n=='Spamton' else FL_X; art=native(f,s,int(17-hx*s),26-top*s)
    else:
        if n=='Chris': fr=chris.figure(chris.IDLE[0],None,(0,0),2.0,g=False); k=2.0
        else:
            K_={'Claude':1.9,'Plankton':2.1,'BoeJiden':2.0,'TungTungTungSahur':1.75,'LilJokez':1.8,'DraculaFlow':2.0}.get(n,2.0); o=A[n](); k=K_; pose=dict((o.IDLE if hasattr(o,'IDLE') else o.moves()['idle'])[0]); pose['h']=0
            if n in('LilJokez','BoeJiden'): pose['a']=0
            fr=o.figure(pose,None,(0,0),K_,1,False)
        top=min(y for _,y in fr.p); band=[x for x,y in fr.p if top+10<=y<=top+34]; band.sort(); hx=(o.J(*o.neck)[0]+DX.get(n,.5))*k if n!='Chris' and hasattr(o,'J') else HX[n] if n in HX else (band[len(band)//20]+band[-len(band)//20-1])/2; dy={'Plankton':2,'Chris':24,'LilJokez':16,'Claude':20}.get(n,22)-top; art={(int(x-hx+17),y+dy):p for (x,y),p in fr.p.items()}
    out=dict(px)
    for q,p in art.items():
        if 0<=q[0]<34 and 0<=q[1]<102 and shape(*q)==2: out[q]=p
    return out
HX={'Chris':19}; DX={'Boe':1,'LilJokez':1.5,'BoeJiden':.5}; FL_X=11
def save(path,px,w,h):
    b=bytearray(w*h*4)
    for (x,y),p in px.items():
        if 0<=x<w and 0<=y<h: q=(y*w+x)*4; b[q:q+4]=bytes((*p[:3],255))
    pngio.write(path,w,h,b)
# ---- name logos
def word(font,size,s):
    f=f'/tmp/_x.png'; f=os.path.join(os.environ.get('TMPDIR','/tmp'),f'ectag_{os.getpid()}.png'); subprocess.run([TXT,font,str(size),s,f],check=True,stdout=subprocess.DEVNULL); w,h,b=pngio.read(f); os.remove(f); m={(x,y) for y in range(h) for x in range(w) if b[(y*w+x)*4+3]>127}; y0=min(y for _,y in m); x0=min(x for x,_ in m); return {(x-x0,y-y0) for x,y in m}
def grow(m,r=1): return {(x+i,y+j) for x,y in m for i in range(-r,r+1) for j in range(-r,r+1) if i*i+j*j<=r*r+.5}
def size(m): return max(x for x,_ in m)+1,max(y for _,y in m)+1
def warp(m,f): 
    inv={}; w,h=size(m)
    for x,y in m: u,v=f(x,y,w,h); inv[(int(round(u)),int(round(v)))]=1
    return set(inv)
def grad(m,cols): 
    y0=min(y for _,y in m); y1=max(y for _,y in m)+1; return {(x,y):c(cols[min(len(cols)-1,int((y-y0)/(y1-y0)*len(cols)))]) for x,y in m}
def shift(m,dx,dy): return {(x+dx,y+dy) for x,y in m}
def lay(m,W=220,H=96,dy=0): w,h=size(m); return shift(m,(W-w)//2,(H-h)//2+dy)
def flat(m,col): col=c(col); return {q:col for q in m}
def blob(pts,r): return set().union(*[Pen(Cv(1,1)).ell(x,y,r*k) for x,y,k in pts])
def poly_(*p): return Pen(Cv(1,1)).poly(*p)
def tag(n,W=220,H=100):
    o={}; R=random.Random(n)
    def put(m,cols,ol='#000000',r=2,sh=None):
        if sh: o.update(flat(grow(shift(m,*sh),r),ol))
        o.update(flat(grow(m,r),ol)); o.update(grad(m,cols) if isinstance(cols,(list,tuple)) else flat(m,cols))
    if n=='Kanye':                       # gothic lettering in front of the beam
        for i in range(9): a=math.radians(-60+i*15); x=110+math.sin(a)*150; o.update({q:c('#ffe9a8' if i%2 else '#ffb347') for q in poly_((108,2),(112,2),(x+7,96),(x-7,96))})
        put(lay(word('Luminari-Regular',62,'KANYE'),W,H,-12),['#ffffff','#ffe9a8','#ffb347','#e2701c'],sh=(3,3)); put(lay(word('Luminari-Regular',30,'WEST'),W,H,30),['#ffffff','#ffe9a8'],sh=(2,2))
    elif n=='SteveJobs':                 # a glossy iPhone slab
        s=poly_((8,26),(14,20),(206,20),(212,26),(212,74),(206,80),(14,80),(8,74)); o.update(flat(grow(s,2),'#000000')); o.update(grad(s,['#5a616e','#2c3038','#17191e','#0c0d10'])); o.update(flat(poly_((14,23),(206,23),(212,44),(14,50)),'#6d7584')); put(lay(word('HelveticaNeue-CondensedBlack',42,'Steve Jobs'),W,H),['#ffffff','#f0f3f7','#c4ccd8','#8d97a8'],r=1)
    elif n=='Chris':                     # a basketball with speed lines
        for i in range(7): o.update(flat(poly_((0,18+i*11),(120,22+i*9),(120,25+i*9)),['#ffd84a','#ff9a24','#ee4a1c'][i%3]))
        b=Pen(Cv(1,1)).ell(160,48,44); o.update(flat(grow(b,2),'#000000')); o.update({q:c('#e8782a' if (q[0]-150)**2+(q[1]-38)**2<38**2 else '#b4501a') for q in b}); o.update(flat({q for q in b if abs(q[0]-160)<2 or abs(q[1]-48)<2 or abs(math.hypot(q[0]-104,q[1]-48)-36)<1.6 or abs(math.hypot(q[0]-216,q[1]-48)-36)<1.6},'#2a1208'))
        put(lay(warp(word('Phosphate-Solid',76,'CHRIS'),lambda x,y,w,h:(x+(h-y)*.22,y)),W,H),['#ffffff','#d8fff2','#9be6d2','#5cb8a2'],sh=(3,3))
    elif n=='RFK':
        o.update(flat(poly_((14,80),(196,68),(196,74),(14,86)),'#0a5a24')); g=poly_((18,79),(200,67),(204,70),(200,75),(18,87)); o.update(flat(grow(g,3),'#17c44a')); o.update(flat(g,'#e4ffe9')); h=poly_((0,78),(20,77),(20,89),(0,90)); o.update(flat(grow(h,1),'#000000')); o.update(flat(h,'#aeb4c0')); put(lay(word('Superclarendon-Black',66,'RFK'),W,H,-14),['#5f7fd0','#3a56a4','#24377a','#16224f'],ol='#ffffff',r=2); 
        m=lay(word('Superclarendon-Black',66,'RFK'),W,H,-14); [o.__setitem__(q,c('#000000')) for q in grow(m,4)-grow(m,2) if q not in o]
    elif n=='HankHill':                  # propane flame behind a stencil
        f=set().union(*[poly_((x-16,92),(x+16,92),(x+11,52),(x+4+R.randrange(-5,6),6+R.randrange(0,34)),(x-9,50)) for x in range(16,210,18)]); o.update(flat(grow(f,2),'#0d2a6a')); o.update(flat(f,'#2f7be8')); o.update(flat({(x,y) for x,y in f if (x,y-16) in f and (x-4,y) in f and (x+4,y) in f},'#8fd0ff'))
        put(lay(word('Rockwell-Bold',44,'Hank Hill'),W,H,8),['#ffffff','#fff2b0','#ffd23c','#e09a14'],sh=(2,3))
    elif n=='FSMartinGenius':            # split by a video glitch
        m=lay(word('Silom',38,'FS MARTIN'),W,H,-20)|lay(word('Silom',46,'GENIUS'),W,H,22); cut={y:(-7 if y in(7,) else 8 if y in(13,) else -4 if y==16 else 0) for y in range(-2,30)}; g=lambda d:{(x+cut[y//5]+d,y) for x,y in m}
        o.update(flat(grow(g(0),2)|grow(g(-4),1)|grow(g(4),1),'#000000')); o.update(flat(g(-4),'#ff2fc8')); o.update(flat(g(4),'#2ff0ff')); o.update(flat(g(0),'#ffffff'))
    elif n=='Claude':                    # riveted steel, hot from inside
        m=lay(word('HelveticaNeue-CondensedBlack',72,'CLAUDE'),W,H); put(m,['#f2f5fa','#c9d0da','#8d95a3','#5c6370'],sh=(3,4)); 
        for i in range(5):
            x,y=30+i*40+R.randrange(-8,8),24; 
            for k in range(10): nx,ny=x+R.randrange(-7,8),y+7; o.update({q:c('#ff7a1e' if k%3 else '#ffd08a') for q in Pen(Cv(1,1)).cap((x,y),(nx,ny),1.2) if q in m}); x,y=nx,ny
        for i in range(4): p=poly_((20+i*56,20),(32+i*56,20),(26+i*56,3)); o.update(flat(grow(p,1),'#000000')); o.update(flat(p,'#d8c08a'))
    elif n=='Flowery':
        for x,y,s in ((24,30,13),(196,64,15),(178,18,9),(42,80,9)):
            for i in range(6): a=i*math.pi/3; p=Pen(Cv(1,1)).ell(x+math.cos(a)*s*.8,y+math.sin(a)*s*.8,s*.5); o.update(flat(grow(p,1),'#000000')); 
            for i in range(6): a=i*math.pi/3; o.update(flat(Pen(Cv(1,1)).ell(x+math.cos(a)*s*.8,y+math.sin(a)*s*.8,s*.5),'#ffe81a'))
            o.update(flat(Pen(Cv(1,1)).ell(x,y,s*.45),'#ffffff'))
        put(lay(warp(word('SignPainter-HouseScript',82,'Flowery'),lambda x,y,w,h:(x,y-x*.06)),W,H),['#ffffff','#fff9b0','#ffe81a','#f2b21a'],sh=(3,3))
    elif n=='Plankton':
        put(lay(warp(word('ChalkboardSE-Bold',54,'PLANKTON'),lambda x,y,w,h:(x*.86,y+math.sin(x/16)*4)),W,H,4),['#c8fff0','#7fd8c4','#4aa894','#2a6a5c'],ol='#0d2a26',sh=(3,3)); e=Pen(Cv(1,1)).ell(110,14,13,12); o.update(flat(grow(e,2),'#000000')); o.update(flat(e,'#f6ec8a')); o.update(flat(Pen(Cv(1,1)).ell(112,15,5.4,6),'#d8362a')); o.update(flat(Pen(Cv(1,1)).ell(112,15,2.4,3),'#000000')); o.update(flat(poly_((94,2),(126,8),(126,12),(94,7)),'#000000'))
    elif n=='BoeJiden':                  # campaign sign that did not get proofread
        for i in range(7): o.update({(x,y):c('#d8303a' if i%2==0 else '#ffffff') for x in range(6,214) for y in range(int(22+i*9+math.sin(x/22)*5),int(31+i*9+math.sin(x/22)*5))})
        put(lay(warp(word('Copperplate-Bold',48,'BOE'),lambda x,y,w,h:(x,y+math.sin(x/22)*5)),W,H,-20),['#6a8ae0','#2f4cb0','#1c2f7a'],ol='#ffffff',sh=None); put(lay(warp(word('Copperplate-Bold',52,'JIDEN'),lambda x,y,w,h:(x,y-math.sin(x/22)*5)),W,H,22),['#6a8ae0','#2f4cb0','#1c2f7a'],ol='#ffffff')
    elif n=='Spamton':
        s=[(110+math.cos(i*math.pi/14)*(108 if i%2==0 else 84),50+math.sin(i*math.pi/14)*(49 if i%2==0 else 35)) for i in range(28)]; p=poly_(*s); o.update(flat(grow(p,2),'#000000')); o.update(flat(p,'#ffe81a')); o.update(flat(poly_(*[(110+(x-110)*.86,50+(y-50)*.82) for x,y in s]),'#ff6ac8')); put(lay(warp(word('Impact',50,'SPAMTON'),lambda x,y,w,h:(x,y+(R.random()*0)+[0,3,-2,2,-3,1,-1][min(6,int(x/w*7))])),W,H),['#ffffff','#ffffff','#bff4ff','#5ad0ff'],sh=(3,3))
    elif n=='TungTungTungSahur':
        l=poly_((6,14),(200,10),(214,30),(214,70),(200,90),(6,86)); o.update(flat(grow(l,2),'#000000')); o.update({(x,y):c('#c9782e' if (y+int(math.sin(x/19)*3))%9 else '#8a4a16') for x,y in l}); e=Pen(Cv(1,1)).ell(203,50,11,38); o.update(flat(grow(e,1),'#000000')); o.update({q:c('#f0c080' if int(math.hypot((q[0]-203)/11,(q[1]-50)/38)*5)%2 else '#c98a48') for q in e})
        put(shift(word('AmericanTypewriter-CondensedBold',33,'TUNG TUNG'),16,18),['#ffffff','#ffe8c0','#ffd08a']); put(shift(word('AmericanTypewriter-CondensedBold',33,'TUNG SAHUR'),16,52),['#ffffff','#ffe8c0','#ffd08a'])
    elif n=='LilJokez':
        put(lay(warp(word('PartyLetPlain',56,'Lil'),lambda x,y,w,h:(x,y+x*.12)),W,H,-24),['#f0d0ff','#c08ae0','#8a4ab0'],sh=(2,3)); m=lay(warp(word('PartyLetPlain',84,'JOKEZ'),lambda x,y,w,h:(x,y-math.sin(x/w*math.pi)*-8)),W,H,14); put(m,['#e4ff9a','#9ae04a','#3f9c38','#1f6b3a'],sh=(3,3))
        for x,y,q in ((14,30,'#d02238'),(200,28,'#f3f1ea')): d=poly_((x,y-13),(x+9,y),(x,y+13),(x-9,y)); o.update(flat(grow(d,2),'#000000')); o.update(flat(d,q))
    else:
        w=Pen(Cv(1,1)); b=set()
        for d in (-1,1): b|=w.poly((110,34),(110+d*40,8),(110+d*106,26),(110+d*96,44),(110+d*76,40),(110+d*66,58),(110+d*46,48),(110+d*30,62),(110+d*14,52),(110,60))
        o.update(flat(grow(b,2),'#000000')); o.update(flat(b,'#4a0c18')); m=lay(word('Luminari-Regular',42,'DRACULA'),W,H,-14)|lay(word('Luminari-Regular',46,'FLOW'),W,H,26); drip=set()
        for i in range(12): x,y=R.choice(sorted(m)); y=max(b_ for a_,b_ in m if a_==x); L=R.randrange(5,15); drip|=w.cap((x,y-2),(x,y+L),1.1,1.9)
        put(m|drip,['#ff6a72','#e01c34','#a80c22','#7a0818'],sh=(2,2))
    x0=min(x for x,_ in o); x1=max(x for x,_ in o); y0=min(y for _,y in o); y1=max(y for _,y in o); return {(x-x0,y-y0):p for (x,y),p in o.items()},x1-x0+1,y1-y0+1
# ---- portraits: crop to a bust and scale to the size of the game's photos (about 450x560)
CROP={'HankHill':(0,.40),'TungTungTungSahur':(0,.62),'Chris':(0,.74),'Claude':(0,.66),'Plankton':(0,1),'LilJokez':(0,.86),'Spamton':(0,1)}; MAXW,MAXH=500,560
def portrait(n):
    w,h,b=pngio.read(f'portraits/{n}.png'); a,z=CROP.get(n,(0,1)); y0,y1=int(h*a),int(h*z); xs=[x for y in range(y0,y1) for x in range(w) if b[(y*w+x)*4+3]>40]; ys=[y for y in range(y0,y1) if any(b[(y*w+x)*4+3]>40 for x in range(0,w,2))]; x0,x1,y0,y1=min(xs),max(xs)+1,min(ys),max(ys)+1; cw,ch=x1-x0,y1-y0; k=min(MAXW/cw,MAXH/ch); pix=n in('Flowery','Spamton'); 
    W_,H_=int(cw*k),int(ch*k); out=bytearray(W_*H_*4); fl=n in ('DraculaFlow','LilJokez','Plankton')   # pictures must look left: the game mirrors them for player 1
    for Y in range(H_):
        sy=(Y+.5)/k-.5
        for X in range(W_):
            sx=((W_-1-X) if fl else X); sx=(sx+.5)/k-.5
            if pix: q=((y0+min(ch-1,max(0,round(sy))))*w+x0+min(cw-1,max(0,round(sx))))*4; out[(Y*W_+X)*4:(Y*W_+X)*4+4]=b[q:q+4]; continue
            ix,iy=math.floor(sx),math.floor(sy); fx,fy=sx-ix,sy-iy; s=[0,0,0,0]
            for dx,dy,g in ((0,0,(1-fx)*(1-fy)),(1,0,fx*(1-fy)),(0,1,(1-fx)*fy),(1,1,fx*fy)):
                q=((y0+min(ch-1,max(0,iy+dy)))*w+x0+min(cw-1,max(0,ix+dx)))*4; al=b[q+3]*g; s[3]+=al
                for i in range(3): s[i]+=b[q+i]*al
            if s[3]>0: out[(Y*W_+X)*4:(Y*W_+X)*4+4]=bytes((int(s[0]/s[3]),int(s[1]/s[3]),int(s[2]/s[3]),int(s[3]+.5)))
    return W_,H_,out
def job(a):
    kind,n=a; d=f'out/{n}'; os.makedirs(d,exist_ok=True)
    if kind=='tile': save(d+'/menu_tile.png',tile(n),34,102); return kind,n,(34,102)
    if kind=='tag': px,w,h=tag(n); save(d+'/menu_name.png',px,w,h); return kind,n,(w,h)
    w,h,b=portrait(n); pngio.write(d+'/menu_portrait.png',w,h,b); return kind,n,(w,h)
if __name__=='__main__':
    from multiprocessing import Pool; os.chdir(HERE); kinds=sys.argv[2].split(',') if len(sys.argv)>2 else ['tile','tag','portrait']
    with Pool(4) as P: r=P.map(job,[(k,n) for k in kinds for n in NAMES],1)
    print(' '.join(f'{n}:{k}{s}' for k,n,s in r)); S=sys.argv[1]
    big=lambda w,h,b,z:(w*z,h*z,bytearray(b''.join(b''.join(bytes(b[(y*w+x)*4:(y*w+x)*4+4])*z for x in range(w)) for y in range(h) for _ in range(z))))
    if 'tile' in kinds: pngio.montage(S+'/tile14.png',[big(*pngio.read(f'out/{n}/menu_tile.png'),3) for n in NAMES],7,170,320,(60,64,80))
    if 'tag' in kinds: pngio.montage(S+'/tag14.png',[big(*pngio.read(f'out/{n}/menu_name.png'),1) for n in NAMES],5,260,130,(60,64,80))
    if 'portrait' in kinds: pngio.montage(S+'/por14.png',[pngio.read(f'out/{n}/menu_portrait.png') for n in NAMES],7,220,250,(60,64,80))
