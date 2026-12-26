"""Writes the game-ready frames: one PNG per drawing, pivot = bottom centre, 10 px per unit."""
import json, os, struct, zlib, fighters as f, supers
from px import png
HERE=os.path.dirname(os.path.abspath(__file__)); AX=37; BOT=f.G+2
def save(v,path,half,top=-6):
    png(path,half*2,BOT-top,lambda x,y:((*q,255) if (q:=v.p.get((x+AX-half,y+top))) else (0,0,0,0)))
def lzw(ix):
    out=bytearray(); acc=n=0
    def put(code,sz):
        nonlocal acc,n
        acc|=code<<n; n+=sz
        while n>=8: out.append(acc&255); acc>>=8; n-=8
    T={(i,):i for i in range(256)}; nx=258; sz=9; put(256,9); w=()
    for i in ix:
        z=w+(i,)
        if z in T: w=z; continue
        put(T[w],sz)
        if nx<4096:
            T[z]=nx; nx+=1
            if nx>(1<<sz) and sz<12: sz+=1
        else: put(256,sz); T={(j,):j for j in range(256)}; nx=258; sz=9
        w=(i,)
    put(T[w],sz); put(257,sz)
    if n: out.append(acc&255)
    return bytes(out)
def gif(path,w,h,frames):
    """frames: list of (rows of rgb tuples flat list, ticks at 60/s)"""
    cols=[]; ix={}
    for px,_ in frames:
        for p in set(px):
            if p not in ix: ix[p]=len(cols); cols.append(p)
    assert len(cols)<=256,len(cols); pal=b''.join(bytes(p) for p in cols).ljust(768,b'\0')
    o=b'GIF89a'+struct.pack('<HHBBB',w,h,0xF7,0,0)+pal+b'!\xff\x0bNETSCAPE2.0\x03\x01\0\0\0'; err=0
    for px,t in frames:
        cs=t*100/60+err; d=max(2,round(cs)); err=cs-d; b=lzw([ix[p] for p in px])
        o+=b'!\xf9\x04\0'+struct.pack('<H',d)+b'\0\0,'+struct.pack('<HHHHB',0,0,w,h,0)+b'\x08'+b''.join(bytes([len(b[i:i+255])])+b[i:i+255] for i in range(0,len(b),255))+b'\0'
    open(path,'wb').write(o+b';')
BG=(70,74,88); LINE=(90,96,112)
def view(cells,k,cw,ch,per,top):
    rows=(len(cells)+per-1)//per; W,H=cw*per*k,ch*rows*k; out=[]
    for Y in range(ch*rows):
        r=[]
        for X in range(cw*per):
            i=Y//ch*per+X//cw; y=Y%ch+top; q=cells[i].p.get((X%cw+AX-min(cw//2,48),y)) if i<len(cells) else None
            r+=[q or (LINE if y==f.G+3 else BG)]*k
        out+=r*k
    return W,H,out
if __name__=='__main__':
    from multiprocessing import Pool
    man={}; jobs=[]
    for n in f.F:
        d=os.path.join(HERE,'out',n.replace(' ','')); os.makedirs(d,exist_ok=True); man[n]={}
        for pose,T in (('idle',f.IDLE_T),('punch',f.PUNCH_T)):
            man[n][pose]=[]
            for i,t in enumerate(T): fn=f'{pose}_{i}.png'; jobs.append((f.draw(n,pose,i),os.path.join(d,fn),48)); man[n][pose].append([fn,t])
    ib=supers.ibeam(); d=os.path.join(HERE,'out','SteveJobs'); man['Steve Jobs']['ibeam']=[]
    for i,(v,t) in enumerate(ib): fn=f'ibeam_{i:02}.png'; jobs.append((v,os.path.join(d,fn),300,-24)); man['Steve Jobs']['ibeam'].append([fn,t])
    json.dump(man,open(os.path.join(HERE,'out','frames.json'),'w'),indent=1)
    seq=[(p,i,t) for p,T in (('idle',f.IDLE_T),('punch',f.PUNCH_T)) for i,t in enumerate(T)]
    out=lambda n:os.path.join(HERE,'out',n)
    with Pool(4) as P:      # each picture is independent
        saved=P.starmap_async(save,jobs,4)
        six=P.starmap_async(view,[([f.draw(n,p,i) for n in f.F],4,96,80,3,-3) for p,i,_ in seq]); beam=P.starmap_async(view,[([v],3,300,98,1,-22) for v,_ in ib]); st=P.starmap_async(view,[([ib[i][0] for i in (1,3,5,6,10,13,15,16,17,18,22,28)],2,300,98,3,-22),([f.draw(n) for n in f.F],6,84,80,3,-3)])
        s=six.get(); b=beam.get(); (W,H,px),(W2,H2,px2)=st.get(); saved.get()
    idle=[(s[i][2],seq[i][2]) for i in range(5)]; punch=[(s[i][2],seq[i][2]) for i in range(5,10)]
    gif(out('six_fighters.gif'),s[0][0],s[0][1],idle*2+punch); gif(out('ibeam.gif'),b[0][0],b[0][1],[(q[2],t) for q,(_,t) in zip(b,ib)])
    png(out('ibeam_sheet.png'),W,H,lambda x,y:(*px[y*W+x],255)); png(out('six_fighters.png'),W2,H2,lambda x,y:(*px2[y*W2+x],255))
    print(len(ib),'ibeam frames',sum(t for _,t in ib),'ticks')
