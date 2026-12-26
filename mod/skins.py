"""Writes skins.txt: each skin recolours a few parts of a fighter, keeping every part's light and shadow."""
import os,colorsys
H=os.path.dirname(os.path.abspath(__file__))
rgb=lambda s:tuple(int(s[i:i+2],16) for i in (0,2,4)); lum=lambda c:c[0]*.3+c[1]*.59+c[2]*.11
def ramp(part,to):
    """part: 'main other other' (main becomes exactly `to`)"""
    q=part.split(); m=max(lum(rgb(q[0])),1); t=rgb(to); o={}
    for c in q:
        f=lum(rgb(c))/m; o[c]='%02x%02x%02x'%tuple(int(min(255,v*max(f,.12) if f<=1 else v+(255-v)*min(.75,(f-1)*.45))) for v in t)
    return o
P={'Kanye':dict(jacket='232733 59637c 3d4458 10121a 0a0b10',shirt='b9bdc2 d4d7da 8d939b 7f858d',shoes='efe6cf c9b48c 8d7a56'),
 'SteveJobs':dict(top='232329 3d3d47 111114 0a0a0c 17171c',jeans='4c74b0 6a90c8 2c4878'),
 'Chris':dict(fur='b9803d d6a260 8a5a28',sweater='a4a8a9 c6cacb 73787b 45484a',pants='86cdb9 b9ebdc 54988a'),
 'RFK':dict(suit='1f2c52 41568f 3a4d85 33457a 26346c 151d42 111a35 0a1020',saber='17c44a 0b7a2c 0b5a22 8affa8',glow='d9ffe0 e8ffee'),
 'HankHill':dict(shirt='f2f2ee b4b6bd 6c6d71 e8e8ec',jeans='5673ab 7490c4 374c78'),
 'FSMartinGenius':dict(clothes='1d1b22 3d3d48 34313d 2b2b33 26262b 17171c 0d0c10 0c0c10 1a1a20 121215 44444c 3a3a42 3a3050'),
 'Claude':dict(armour='b4b8c2 e6e9f0 6a6e7a 4a4d58 23252c 404249 7d818c',core='ff7a1e fff0b0 ffe0a0 ff9a2e e2541c a04010 c04a10'),
 'Plankton':dict(body='5fae9f 93d8c8 357568 20463e'),
 'BoeJiden':dict(suit='8b8f98 aeb2ba 7d818a 5d616b 555963 383a40 c0c3cf',tie='39cf2c 8dff7e 1f8a18'),
 'TungTungTungSahur':dict(wood='c9782e eda85a d88a40 a85a20 8a4a16 6a3410 532c0d c98a48 a86a2c 5a2a10'),
 'LilJokez':dict(suit='a07ab0 c8a4d6 9c78b0 7b5790 6a4a80 4d3360 402c4d 4a3060',hair='1f6b3a 3f9c58 0f3d20 145a2a 2c8a4a'),
 'DraculaFlow':dict(lining='7a1626 a8283c 8e1a2c 4c0c18 5a0e1a',cape='17141c 5a5560 48404e 4a4552 453c46 403a48 33303c 2c2632 26222c 1d1a22 1b171c 100e14 08070a'),
 # the game's fighters: the marker colours its own pictures use for each part (see study/strips)
 'Obama':dict(gi='ffefd2 bbae98',belt='002fff'),'Biden':dict(gi='ff0000 7d0000',belt='00ff89'),'Teddy':dict(gloves='c90000 800000 ff6767',trunks='103e01 092400'),
 'Lincoln':dict(hat='96f8ff',coat='7a00ff',lapel='f600ff',pants='fb96ff'),'Jackson':dict(coat='0e0d4f 090831'),'JFK':dict(suit='153c6c 041428'),'Taft':dict(suit='553f2b 211810',vest='460d0d')}
S={'Kanye':[('Graduation','jacket 6a3a9a shirt f0c8e4'),('Yeezus','jacket 8e1a20 shirt 3a3a40 shoes d84a3a'),('Dropout','jacket 7a4a24 shirt e6d2a8')],
 'SteveJobs':[('Bondi Blue','top 1f8ea6 jeans d0d6dc'),('Red Edition','top a81824 jeans 2c2c34'),('Space Gray','top 7c8088 jeans 34343c')],
 'Chris':[('Home Jersey','sweater e8792b pants 34343c'),('Arctic','fur dfe4ea sweater 3a5fa8 pants c4ccd6'),('Midnight','fur 5a4a70 sweater 34343f pants 8a4ac0')],
 'RFK':[('Sith','suit 24242a saber e02a2a glow ffe0dc'),('Old Jedi','suit 6a5034 saber 2a86f0 glow dcf0ff'),('Senator Violet','suit 3a2c5c saber a848f0 glow f4e0ff')],
 'HankHill':[('Strickland Red','shirt d8403a jeans 34343c'),('Football Night','shirt 3a6ad0 jeans d8dade'),('Propane Yellow','shirt f0cc3a jeans 2c4a34')],
 'FSMartinGenius':[('Blood Red','clothes 6a1420'),('Synthwave','clothes 4a2470'),('Whiteout','clothes a8aab4')],
 'Claude':[('Blue Core','core 2aa0ff'),('Gold Plate','armour e0b048 core f0f0ff'),('Obsidian','armour 3c3a4a core b454ff')],
 'Plankton':[('Chum','body b85a70'),('Gold Leaf','body d8a838'),('Deep Sea','body 4a68d0')],
 'BoeJiden':[('Navy','suit 34508c tie e03a3a'),('Tan Suit','suit c8a878 tie 2a6fd0'),('Dark Boe','suit 30303a tie ff3030')],
 'TungTungTungSahur':[('Birch','wood e0d2b4'),('Mahogany','wood 8e3420'),('Mossy','wood 6e8e3c')],
 'LilJokez':[('Black Tie','suit 4a4a56'),('Red Deck','suit b42a38 hair d8a82a'),('Ice','suit 5a8ad0 hair a8d4ec')],
 'DraculaFlow':[('Violet Lining','lining 6a2aa0'),('Emerald Lining','lining 14783c'),('Gold Lining','lining c0922a')],
 'Obama':[('Midnight Gi','gi 3a4a86 belt ffd23a')],'Biden':[('Ice Cream Gi','gi f0dcc0 belt 6a3a24')],'Teddy':[('Gold Gloves','gloves e8b030 trunks 34245a')],'Lincoln':[('Emerald Suit','hat 1a5a34 coat 1a5a34 lapel 0f3a20 pants 2c2c30')],
 'Jackson':[('Crimson Coat','coat 7a1826')],'JFK':[('Ivory Suit','suit d8d2c4')],'Taft':[('Royal Navy','suit 34467c vest c09a3a')]}
def rows():
    for f,l in S.items():
        for n,t in l:
            t=t.split(); m={}
            for k,c in zip(t[::2],t[1::2]): m.update(ramp(P[f][k],c))
            yield f,n,m
if __name__=='__main__':
    with open(H+'/skins.txt','w') as o:
        o.write('// Extra colours. One line per skin:  fighter | name | #from>#to, #from>#to ...\n// Pick them on the select screen like the normal colours (left and right while choosing the ultimate).\n// For the game\'s own fighters "from" is the marker colour in the original pictures. Only used offline. Run install.py after a change.\n')
        for f,n,m in rows(): o.write(f'{f} | {n} | '+', '.join(f'#{a}>#{b}' for a,b in m.items())+'\n')
    print(sum(1 for _ in rows()),'skins')
