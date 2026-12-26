"""write one ultimate as <id>/super/scene.txt + pictures. One line per drawing: ticks;step;step...
   i:picture  f:x,y,k,angle,pose,frame,rim,solid,mix,amount,dissolve  m:light,dark,threshold  j:x0,y0,x1,y1,amount,block,seed,noise  t:picture,distance,line colour,cuts"""
import os,shutil,pngio
HERE=os.path.dirname(os.path.abspath(__file__))
def save(i,W,H,R,T,sound=None):
    d=f'{HERE}/out/{i}/super'; shutil.rmtree(d,ignore_errors=True); os.makedirs(d); seen={}; L=[]; g=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.'); h=lambda c_:(c_ or '-').lstrip('#')
    def pic(b):
        if b not in seen: seen[b]=f's{len(seen):03}.png'; pngio.write(f'{d}/{seen[b]}',W,H,b)
        return seen[b]
    for lay,t in zip(R,T):
        q=[str(t)]
        for o in lay:
            if o[0]=='img': q.append('i:'+pic(o[1]))
            elif o[0]=='foe': f=o[1]; q.append('f:'+','.join([g(f['x']),g(f['y']),g(f['k']),g(f['ang']),f['pose'],'-1' if f['fr'] is None else str(f['fr']),h(f['rim']),h(f['solid']),h(f['mix'] and f['mix'][0]),g(f['mix'][1] if f['mix'] else 0),str(int(f['dis']))]))
            elif o[0]=='mono': q.append(f"m:{h(o[1])},{h(o[2])},{o[3]}")
            elif o[0]=='jpeg': q.append('j:'+','.join(g(float(z)) for z in o[1:]))
            elif o[0]=='tear': q.append('t:'+','.join([pic(o[1]),g(o[2]),h(o[4])]+[str(z) for a,b in o[3] for z in (*a,*b)]))
        L.append(';'.join(q))
    if sound: open(d+'/scene.wav','wb').write(sound); L.insert(0,'sound=scene.wav')
    open(d+'/scene.txt','w').write('\n'.join(L)+'\n'); return len(seen),sum(T)
