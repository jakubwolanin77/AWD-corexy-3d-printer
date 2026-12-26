# Etap 6 C: dlugosc sruby wzgledem grubosci materialu i dostep klucza, liczone z siatek zlozenia (bez skryptow projektowych). .venv-cad/Scripts/python.exe dc_montaz.py
import json,numpy as np,re
M=json.load(open('cache/zlozenie_mesh.json')); T={k:(np.array(v[0])[np.array(v[1])]) for k,v in M.items() if not k.startswith('Ruch XY')}
B={k:(t.reshape(-1,3).min(0),t.reshape(-1,3).max(0)) for k,t in T.items()}
def hits(o,d,t):       # Moller-Trumbore, wszystkie przeciecia
    e1=t[:,1]-t[:,0]; e2=t[:,2]-t[:,0]; h=np.cross(d,e2); a=(e1*h).sum(1); ok=np.abs(a)>1e-9; f=np.where(ok,1/np.where(ok,a,1),0); s=o-t[:,0]; u=f*(s*h).sum(1); q=np.cross(s,e1); v=f*(q@d); w=f*(e2*q).sum(1); return np.sort(w[ok&(u>-1e-7)&(v>-1e-7)&(u+v<1+1e-7)])
def near(c,d,L,r,skip=()):
    p=np.array([c,np.array(c)+np.array(d)*L]); lo,hi=p.min(0)-r,p.max(0)+r; return [k for k in T if k not in skip and (B[k][0]<hi).all() and (B[k][1]>lo).all()]
def ray(c,d,L,r,own):  # najblizsza przeszkoda walca o promieniu r
    d=np.array(d,float); a=np.eye(3)[np.argmin(np.abs(d))]; e1=np.cross(d,a); e2=np.cross(d,e1); best=(L,'-')
    for k in near(c,d,L,r+.5):
        for i in range(12):
            o=np.array(c)+r*(np.cos(i*np.pi/6)*e1+np.sin(i*np.pi/6)*e2)+d*.05; h=hits(o,d,T[k]); h=h[h>0]
            if len(h) and h[0]<best[0]: best=(h[0],k.split('|')[1])
    return best
# otwory: (czesc, punkt na osi, kierunek od lba na zewnatrz, promien, plaszczyzna oparcia w metalu, opis, sruba)
def grip(part,c,d,rr=3.6,face=None):    # od powierzchni oporu do gniazda lba, mediana 12 promieni pod podkladka
    d=np.array(d,float); a=np.eye(3)[np.argmin(np.abs(d))]; e1=np.cross(d,a); e2=np.cross(d,e1); g=[]
    for i in range(12):
        o=np.array(c)+rr*(np.cos(i*np.pi/6+.2)*e1+np.sin(i*np.pi/6+.2)*e2); h=hits(o,d,T[part]); h=h[h>-0.05]
        if len(h)>1: g.append((h[0],h[1]))
    return np.median(np.array(g),0) if g else None
key={k.split('|')[1].replace('NEW ',''):k for k in T}
S=[]
def add(p,c,d,n=''): S.append((p,np.array(c,float),d,n))
Zp=481.5
for t,x0,sg,zz in(('RL',0,1,(506.7,550.9)),('RR',510.1,-1,(523.4,567.6))):
    for nm,q in(('wewn',sg),('zewn',-sg)):
        f=x0+q*10
        for y in(-53.5,-24): add(f'{t}_wspornik_{nm}',(f,y,471.5),(q,0,0),'profil Y')
        for z in zz: add(f'{t}_wspornik_{nm}',(f,0,z),(q,0,0),'slupek')
for y in(-490,-476.5): add('FL_mocowanie',(-10,y,471.5),(-1,0,0),'profil Y')
for z in(491.5,523.5): add('FL_mocowanie',(-10,-510.1,z),(-1,0,0),'slupek')
add('FL_mocowanie',(10,-451.6,471.5),(1,0,0),'profil Y od srodka')
for x in(17.5,31): add('FL_mocowanie',(x,-510.2,500),(0,0,1),'profil przedni')
for y in(-472,-440): add('FR_mocowanie',(520.1,y,471.5),(1,0,0),'profil Y')
add('FR_mocowanie',(520.1,-509.6,437),(1,0,0),'slupek')
for y in(-438,-474): add('FR_mocowanie',(500.1,y,471.5),(-1,0,0),'profil Y od srodka')
add('t022_blok',(0,-500.1,516.5),(0,1,0),'slupek'); add('t022_blok',(-10,-455.5,471.5),(-1,0,0),'profil Y')
for y in(-484.2,-471.5): add('t022_blok',(0,y,481.5),(0,0,1),'profil Y od gory')
add('t023_blok',(510.1,-500.1,497.5),(0,1,0),'slupek'); add('t023_blok',(510.1,-500.1,559.2),(0,1,0),'slupek'); add('t023_blok',(500.1,-491,471.5),(-1,0,0),'profil Y od srodka')
for m,sg,x0 in(('Z_silnik_lewy',1,0),('Z_silnik_prawy',-1,510.1)):
    for y in(-485,-420): add(m,(x0,y,20),(0,0,1),'profil dolny Y')
    for x in(38,88): add(m,(x0+sg*x,-510.1,20),(0,0,1),'profil dolny X')
    for y in(-468,-416): add(m,(x0+sg*10,y,10),(sg,0,0),'profil dolny Y z boku')
for x in(246,276): add('Z_silnik_tyl',(x,0,20),(0,0,1),'profil dolny'); add('Z_silnik_tyl',(x,-10,10),(0,-1,0),'profil dolny z boku')
for m,x in(('Z_lozysko_lewe',0),('Z_lozysko_prawe',510.1)):
    for z in(358,381): add(m,(x,-500.1,z),(0,1,0),'slupek')
for z in(358,381): add('Z_lozysko_tyl',(235.2,-19.6,z),(1,0,0),'slupek tylny')
for y in(-136.5,-75.5): add('uchwyt_krancowek_XY',(10,-133.5+3 if y<-100 else -69.5,471.5),(1,0,0),'profil Y')
for x in(243.5,266.5): add('prowadnica_wiazki_PTFE',(x,-10,610),(0,-1,0),'profil gorny')
SLOT=6.55; print('%-24s %-22s %7s | %-34s | dostep: leb fi9, klucz fi5'%('czesc','gdzie','material','wystaje w rowek: M5x12 x14 x16 (x18)'))
for p,c,d,n in S:
    k=key[p]; g=grip(k,c,d)
    if g is None: print(p,n,'brak materialu'); continue
    G=g[1]; w=[L-1-G for L in(12,14,16,18,20)]; ok=[L for L,v in zip((12,14,16,18,20),w) if 4.4<=v<=6.3]
    seat=c+np.array(d)*(G+.1); h=ray(seat,d,40,4.6,k); q=ray(seat+np.array(d)*5,d,60,2.4,k)
    print('%-24s %-22s %5.2f+%.2f | %s | pasuje %s | leb: %.0f mm (%s); klucz %.0f mm (%s)'%(p,n,G-g[0],g[0],' '.join('%5.2f'%v for v in w[:4]),['M5x%d'%L for L in ok],h[0],h[1],q[0],q[1]))
