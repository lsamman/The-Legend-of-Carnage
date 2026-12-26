import re,sys,glob,os
d=sys.argv[1]
for p in sorted(glob.glob(d+'/*.txt')):
    n=os.path.basename(p)[:-4]
    if n in('_shared','HarrisonBase'): continue
    L=open(p,encoding='utf8').read().split('\n'); print('\n##',n,'superCost',re.search(r'superCost=(\d+)',L[1]).group(1) if re.search(r'superCost=(\d+)',L[1]) else 0)
    ins=False; base=0; cur=None
    for i,l in enumerate(L):
        ind=len(l)-len(l.lstrip()); s=l.strip()
        m=re.match(r'\[(.*)\]#(\d+)',s)
        if m:
            if ind==2: ins=m.group(1).startswith('Super')
            if ins: cur=m.group(1)
        if not ins or not cur: continue
        if re.search(r'roll ?back|paused|AirIdle|Disconnect|cpu',cur,re.I): continue
        m=re.match(r'<(Options|JustAnimate|justAnimateUI)> loop=(\w*) next=(\S.*?)? actionable.*total=(\d+)t',s)
        if m:
            fr=[]; snd=[]; j=i+1
            while j<len(L) and re.match(r'\s*\d+t ',L[j]):
                fr.append(int(re.match(r'\s*(\d+)t',L[j]).group(1))); q=re.findall(r'SND:([^,+♪]+)',L[j]); snd+=q; j+=1
            if len(fr)<3 and sum(fr)<20: continue
            print(f"  {cur[:34]:34} {len(fr):3}f {m.group(4) if int(m.group(4))<5000 else 'hold':>5}t -> {(m.group(3) or '').replace('GO:','').split('#')[0][:26]:26} t={fr[:14]} snd={snd[:4]}")
        elif re.match(r'<HitBoxInterpreter>',s):
            k=dict(re.findall(r'(\w+)=(\[[^\]]*\]|"[^"]*"|\S+)',s)); print('      HIT',{a:k[a] for a in('strongHit','weakHit','stunFrames','knockbackFrames','knockbackAngle','hitSound','setTimeScaleOnHit') if a in k})
