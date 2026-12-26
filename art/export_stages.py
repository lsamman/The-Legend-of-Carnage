"""python3 export_stages.py: paints every stage into mod/stages/<id>/ (layer pictures, moving bits, stage.txt)"""
import os,shutil; from multiprocessing import Pool
from stagelook import ALL; from scene import Layer
OUT='../mod/stages'
#  id -> name in the menu, game stage whose music it borrows, order in the menu
INFO={'projects':('The Projects','Wasteland',1),'casino':('The 6 7 Casino','UnitedBurger',2),'freddy':("Freddy Fazbear's",'Training',3),'cyber':('Cyber City','Panama City',4),'shadow':('The Shadow Realm','Wasteland',5),'senate':('Galactic Senate','Oval Office',6),'towers':('The Twelve Towers','Panama City',7),'court':('The Court','Rushmore',8)}
def one(n):
    d=f'{OUT}/{n}'; shutil.rmtree(d,ignore_errors=True); os.makedirs(d); L,fx=ALL[n](); Layer.backwards=True; M,_=ALL[n](); Layer.backwards=False; L=[(l.widen(m),z) for (l,z),(m,_) in zip(L,M)]; nm,mu,o=INFO[n]; t=[f'name={nm}',f'music={mu}',f'order={o}','# layer = picture | depth behind the fighters']
    for i,(l,z) in enumerate(L): l.save(f'{d}/layer{i}.png'); t.append(f'layer=layer{i}.png|{z}')
    t.append('# fx = pictures | how many | depth | x | y | pictures per second | drift | bob')
    for f,fr,z,x,y,fps,dx,bob in fx:
        for i,q in enumerate(fr): q.save(f'{d}/{f}_{i}.png')
        t.append(f'fx={f}|{len(fr)}|{z}|{x}|{y}|{fps}|{dx}|{bob}')
    open(f'{d}/stage.txt','w').write('\n'.join(t)+'\n'); return n,len(os.listdir(d))-1
if __name__=='__main__':
    with Pool(4) as p: print(p.map(one,INFO,1))
