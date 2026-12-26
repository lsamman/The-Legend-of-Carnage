"""read an 8-bit RGB/RGBA/grey/palette PNG -> (w,h,bytearray RGBA); montage helper"""
import struct, zlib
def read(path):
    d=open(path,'rb').read(); i=8; z=b''; pal=b''; tr=b''
    while i<len(d):
        n=struct.unpack('>I',d[i:i+4])[0]; t=d[i+4:i+8]; b=d[i+8:i+8+n]; i+=12+n
        if t==b'IHDR': w,h,bd,ct,_,_,il=struct.unpack('>IIBBBBB',b); assert bd==8 and not il,(bd,il)
        elif t==b'IDAT': z+=b
        elif t==b'PLTE': pal=b
        elif t==b'tRNS': tr=b
    n={0:1,2:3,3:1,4:2,6:4}[ct]; raw=zlib.decompress(z); st=w*n; prev=bytearray(st); out=bytearray(w*h*4)
    for y in range(h):
        f=raw[y*(st+1)]; r=bytearray(raw[y*(st+1)+1:(y+1)*(st+1)])
        if f==1:
            for x in range(n,st): r[x]=(r[x]+r[x-n])&255
        elif f==2: r=bytearray((a+b)&255 for a,b in zip(r,prev))
        elif f==3:
            for x in range(st): r[x]=(r[x]+((r[x-n] if x>=n else 0)+prev[x])//2)&255
        elif f==4:
            for x in range(st):
                a=r[x-n] if x>=n else 0; b=prev[x]; c=prev[x-n] if x>=n else 0; p=a+b-c; pa,pb,pc=abs(p-a),abs(p-b),abs(p-c); r[x]=(r[x]+(a if pa<=pb and pa<=pc else b if pb<=pc else c))&255
        o=y*w*4
        if ct==6: out[o:o+w*4]=r
        else:
            for c in range(3): out[o+c:o+w*4:4]=(r[c::3] if ct==2 else r[0::n]) if ct!=3 else bytes(pal[v*3+c] for v in r)
            out[o+3:o+w*4:4]=r[1::2] if ct==4 else bytes(tr[v] if v<len(tr) else 255 for v in r) if ct==3 else b'\xff'*w
        prev=r
    return w,h,out
def write(path,w,h,buf):
    raw=b''.join(b'\0'+bytes(buf[y*w*4:(y+1)*w*4]) for y in range(h)); ch=lambda t,d: struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
    open(path,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,h,8,6,0,0,0))+ch(b'IDAT',zlib.compress(raw,6))+ch(b'IEND',b''))
def montage(path,imgs,per,cw,ch,bg=(70,74,88)):
    rows=(len(imgs)+per-1)//per; W,H=per*cw,rows*ch; o=bytearray(bytes((*bg,255))*(W*H))
    for i,(w,h,b) in enumerate(imgs):
        k=min(cw/w,ch/h); k=int(k) if k>=1 else k; dw,dh=int(w*k),int(h*k); X=i%per*cw+(cw-dw)//2; Y=i//per*ch+(ch-dh)
        for y in range(dh):
            sy=int(y/k)*w
            for x in range(dw):
                q=(sy+int(x/k))*4; a=b[q+3]
                if a: p=((Y+y)*W+X+x)*4; o[p:p+3]=bytes((b[q+c]*a+o[p+c]*(255-a))//255 for c in range(3))
    write(path,W,H,o)
