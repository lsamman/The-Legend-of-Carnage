"""Collect the finished art, voice and settings into mod/fighters, the folder the mod reads."""
import os,shutil,json
H=os.path.dirname(os.path.abspath(__file__)); A=os.path.join(H,'..','art','out'); O=os.path.join(H,'fighters')
F=[('Kanye','Kanye West','Biden','Ultralight Beam',-1,0),('SteveJobs','Steve Jobs','Obama','Ibeam',-1,1),('Chris','Chris','Obama','Slam Dunk',-1,2),('RFK','RFK','Obama','A Disturbance in the Fabric',5,0),('HankHill','Hank Hill','Biden','P-P-ProPain!',5,1),('FSMartinGenius','FS Martin Genius','Obama','Two-Finger Teleport',5,2),
 ('Claude','Claude','Obama','The Great Data Center',0,1),('Flowery','Flowery','Obama','Last Jarona',0,2),('Plankton','Plankton','Obama','Average Sized Metal Chair',0,3),('BoeJiden','Boe Jiden','Biden','JIDEN JLAST!!!!',0,4),('Spamton','Spamton','Obama','BIG SHOT',4,1),('TungTungTungSahur','Tung Tung Tung Sahur','Biden','Starts Mogging',4,2),('LilJokez','Lil Jokez','Obama','2007 JPEG',4,3),('DraculaFlow','Dracula Flow','Obama',"Ain't Nothing To Me Man",4,4)]
if __name__=='__main__':
    tot=sup=0
    for i,n,b,s,c,r in F:
        d=os.path.join(O,i); os.makedirs(d,exist_ok=True); m=dict(l.split('|') for l in open(f'{A}/{i}/map.txt').read().splitlines())
        mv=json.load(open(f'{A}/{i}/moves.json')); m.setdefault('TestFlyBack',mv['reel'][0][0]); m.setdefault('Air Punch',','.join(f[0] for f in (mv.get('kick') or mv['punch'])[:5]))
        need={f for v in m.values() for f in v.split(',')}|{f'{k}_{j}.png' for k,q in (('punch',5),('air',4),('reel',1),('idle',1),('win',4),('squat',2)) for j in range(q)}|{'menu_tile.png','menu_name.png','menu_portrait.png','menu_hit.png'}
        for f in os.listdir(d):
            if f.endswith('.png') and f not in need: os.remove(os.path.join(d,f))
        for f in need: shutil.copyfile(f'{A}/{i}/{f}',f'{d}/{f}')
        open(d+'/map.txt','w').write(''.join(f'{k}|{v}\n' for k,v in m.items())); open(d+'/fighter.txt','w').write(f'name={n}\nbase={b}\nsuper={s}\ncolumn={c}\nrow={r}\n'); v=os.path.join(H,'..','audio',i)
        if os.path.isdir(v): shutil.copytree(v,d+'/voice',dirs_exist_ok=True)
        u=f'{A}/{i}/super'; shutil.rmtree(d+'/super',ignore_errors=True)
        if os.path.isdir(u): shutil.copytree(u,d+'/super'); sup+=1
        tot+=len(need)
    print(len(F),'fighters,',tot,'pictures,',sup,'ultimates')
