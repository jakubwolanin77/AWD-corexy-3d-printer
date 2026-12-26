# Etap 12: jednolity wyglad: fazy 1 mm, kody czesci, wersja, strzalka przodu, podzialka naciagu. Czyta bryly z cache/baza/<folder>, zapisuje do folderu. python styl12.py
import cadquery as cq,glob,os,shutil,sys,math
from cadquery import Vector as V
sys.stdout.reconfigure(encoding='utf-8'); E=cq.exporters.export; VER='V3'
# czesc: (folder, kod, kat obrotu do druku (os,kat), sztuk)
P={'parts_v2':dict(RL_sanie=('RL','X',0),RR_sanie=('RR','X',0),RL_wspornik_wewn=('RL W','Y',None),RL_wspornik_zewn=('RL Z','Y',None),RR_wspornik_wewn=('RR W','Y',None),RR_wspornik_zewn=('RR Z','Y',None),FL_mocowanie=('FL','X',180),FR_mocowanie=('FR','X',180),t022_blok=('T22','Y',-90),t023_blok=('T23','Y',-90)),
 'os_Z':dict(Z_silnik_lewy=('Z1','X',180),Z_silnik_tyl=('Z2','X',180),Z_silnik_prawy=('Z3','X',180),Z_lozysko_lewe=('Z1','X',180),Z_lozysko_tyl=('Z2','X',180),Z_lozysko_prawe=('Z3','X',180)),
 'os_Z_400':dict(Z_ramie_lewe_400=('Z1','Z',0),Z_ramie_tyl_400=('Z2','Z',0),Z_ramie_prawe_400=('Z3','Z',0)),
 'elektronika':dict(taca_Octopus_Max_EZ=('OCTOPUS','X',0),wentylatory_4x4010=('FAN','X',0),plytka_Raspberry_Pi4=('PI','X',0),zasilacz_wspornik_P=('PSU P','X',0),zasilacz_wspornik_L=('PSU L','X',0),zasilacz_5V_polka=('5V','X',0)),
 'nozki':dict(nozka_gorna=('N','X',0)),'krancowki':dict(uchwyt_krancowek_XY=('XY','Y',-90))}
def rot(w,ax,a): return w.rotate((0,0,0),{'X':(1,0,0),'Y':(0,1,0),'Z':(0,0,1)}[ax],a) if a else w
def faces(s):
    r=[]
    for f in s.Faces():
        if f.geomType()=='PLANE': r.append(f)
    return r
def dobra(s,v0): return s.isValid() and len(s.Solids())==1 and 0<=v0-s.Volume()<max(400,.05*v0)
def fazy(s,os_,c=1.0):     # proste krawedzie wzdluz osi druku, na obrysie, dlugie, z dala od otworow
    b=s.BoundingBox(); n=0; k={'X':0,'Y':1,'Z':2}[os_]; o=[i for i in range(3) if i!=k]
    mids=[]
    for e in s.Edges():
        if e.geomType()!='LINE' or e.Length()<8: continue
        t=e.tangentAt(0).toTuple()
        if abs(t[k])<.999: continue
        m=e.positionAt(.5).toTuple(); mids.append((m,e.Length()))
    for m,L in mids:
        es=[e for e in s.Edges() if e.geomType()=='LINE' and abs(e.Length()-L)<.01 and (e.positionAt(.5)-V(*m)).Length<.01]
        if not es: continue
        # wypukla? probka materialu dookola
        ins=0
        for i in range(8):
            q=list(m); a=math.pi/8+i*math.pi/4; q[o[0]]+=.6*math.cos(a); q[o[1]]+=.6*math.sin(a); ins+=s.isInside(V(*q),1e-4)
        if ins!=2: continue
        # blisko okraglych scian (otwory, gniazda) nie fazuj
        near=False
        for f in s.Faces():
            if f.geomType()=='CYLINDER' and f.distance(es[0])<2.0: near=True; break
        if near: continue
        try: t=s.chamfer(c,None,es)
        except Exception: continue
        t=t if isinstance(t,cq.Solid) else (t.Solids()[0] if len(t.Solids())==1 else None)
        if t is not None and dobra(t,s.Volume()): s=t; n+=1
    return s,n
ZAKAZ={'Z_ramie_lewe_400':(-1,0,0),'Z_ramie_prawe_400':(1,0,0)}      # sciany stykajace sie z wozkiem
def napis(s,txt,druk,h=6.,g=.5,strona=None,czesc=''):    # najwieksza wolna, plaska sciana; tekst wglebiony
    best=[]
    for f in faces(s):
        n=f.normalAt().toTuple()
        if max(abs(q) for q in n)<.999: continue
        if druk is not None and sum(a*b for a,b in zip(n,druk))<-.9: continue    # nie na spodzie wydruku
        if czesc in ZAKAZ and sum(a*b for a,b in zip(n,ZAKAZ[czesc]))>.9: continue
        if 'sanie' in czesc and abs(n[2])>.9 and f.Center().z<s.BoundingBox().zmax-1: continue      # nie pod silnikiem
        best.append((f.Area(),f,n))
    best.sort(key=lambda t:(-(t[0]+(3000 if strona and sum(a*b for a,b in zip(t[2],strona))>.9 else 0))))
    for A,f,n in best[:14]:
        for hh in(h,5.,4.):
            if A<hh*hh*len(txt)*.7: continue
            k=max(range(3),key=lambda i:abs(n[i])); sg=1 if n[k]>0 else -1
            for xd in((V(0,sg,0),V(0,0,1),V(0,0,-1)) if k==0 else (V(-sg,0,0),V(0,0,1),V(0,0,-1)) if k==1 else (V(1,0,0),V(0,1,0),V(0,-1,0))):
                yd=V(*n).cross(xd); b=f.BoundingBox(); c0=f.Center(); W=hh*.82*len(txt)+1.5
                lo=(b.xmin,b.ymin,b.zmin); hi=(b.xmax,b.ymax,b.zmax)
                for q1 in(.5,.3,.7,.15,.85):
                    for q2 in(.5,.3,.7,.15,.85):
                        p=[lo[i]+(hi[i]-lo[i])*(q1 if i==min(j for j in range(3) if j!=k) else q2) for i in range(3)]; p[k]=c0.toTuple()[k]; p=V(*p)
                        ok=True      # cale pole tekstu + 1 mm: material pod spodem (1,6 mm), powietrze nad
                        for i in range(-6,7):
                            for j in range(-2,3):
                                u=p+xd*(i/6*W/2)+yd*(j/2*(hh/2+.8)); nn=V(*n)
                                if not s.isInside(u-nn*.2,1e-4) or not s.isInside(u-nn*2.2,1e-4) or s.isInside(u+nn*.3,1e-4): ok=False; break
                            if not ok: break
                        if not ok: continue
                        try:
                            w=cq.Workplane(cq.Plane(origin=p.toTuple(),xDir=xd.toTuple(),normal=n)).text(txt,hh,-g,combine=False,kind='bold',font='Arial'); t=s.cut(*w.vals())
                            t=t.Solids()[0] if len(t.Solids())==1 else None
                            if t is not None and dobra(t,s.Volume()): return t,'%s na scianie %s, %.0f mm'%(txt,['X','Y','Z'][k]+('+' if sg>0 else '-'),hh)
                        except Exception: pass
    return s,None
def rowek(s,p0,p1):
    b=cq.Workplane('XY').box(*[abs(a-c) for a,c in zip(p0,p1)]).translate([(a+c)/2 for a,c in zip(p0,p1)]).val(); t=s.cut(b); return t.Solids()[0] if len(t.Solids())==1 else s
def strzalka(s,c,z,L=9.,g=.5):     # w plaszczyznie XY, wskazuje przod drukarki (-Y), wglebiona od gory
    x,y=c; w=cq.Workplane('XY',origin=(0,0,z-g)).polyline([(x-1,y+L/2),(x+1,y+L/2),(x+1,y-1),(x+3.2,y-1),(x,y-L/2),(x-3.2,y-1),(x-1,y-1)]).close().extrude(g+1).val(); t=s.cut(w); return t.Solids()[0]
bad=0
TYLKO=[q for q in sys.argv[1:] if not q.startswith('-')]
for d,D in P.items():
    if TYLKO and d not in TYLKO: continue
    B=f'cache/baza/{d}'
    if '--baza' in sys.argv or not os.path.isdir(B):
        os.makedirs(B,exist_ok=True)
        for n in D: shutil.copy(f'{d}/{n}.step',B)
    for n,(kod,ax,a) in D.items():
        s=cq.importers.importStep(f'{B}/{n}.step').val(); s=s if isinstance(s,cq.Solid) else s.Solids()[0]; v0=s.Volume()
        if a is None: q=1 if n.endswith('wewn')==n.startswith('RL') else -1; a=-90 if q>0 else 90; druk=(q,0,0)
        else: druk={('X',0):(0,0,1),('Z',0):(0,0,1),('X',180):(0,0,-1),('Y',-90):(1,0,0)}[(ax,a)]
        osd='XYZ'[max(range(3),key=lambda i:abs(druk[i]))]
        if d!='elektronika': s,nf=fazy(s,osd)
        else: nf='(juz zaokraglone)'
        if 'wspornik' in n and d=='parts_v2':      # podzialka 1 mm na zewnetrznej scianie szyny, parzyste u gory, nieparzyste nizej
            x=druk[0]*(s.BoundingBox().xmax if druk[0]>0 else -s.BoundingBox().xmin); pb=523.92 if n[:2]=='RL' else 540.6; y0=-41.15+6
            for i in range(9): z2=pb-.6-3.2*(i%2); h=2.6; s=rowek(s,(x-.5*druk[0],y0+i-.3,z2-h),(x+druk[0],y0+i+.3,z2))      # dwa rzedy, scianka miedzy kreskami 1,4 mm: da sie wydrukowac dysza 0,4
        if 'sanie' in n:                            # znacznik na obu bokach san
            b=s.BoundingBox()
            for x,q in((b.xmax,1),(b.xmin,-1)): s=rowek(s,(x-.6*q,-41.15+6-.3,b.zmin-.1),(x+q,-41.15+6+.3,b.zmin+6))
        s,o1=napis(s,kod,druk,czesc=n); s,o2=napis(s,VER,druk,4.,czesc=n)
        if 'sanie' in n:      # strzalka: przod drukarki
            b=s.BoundingBox(); zz=b.zmax; done=False
            for yy in range(-58,-23,2):
                for xx in [b.xmin+5+i for i in range(0,14)]+[b.xmax-5-i for i in range(0,14)]:
                    if all(s.isInside(V(xx+i,yy+j,zz-1.5),1e-4) and s.isInside(V(xx+i,yy+j,zz-.1),1e-4) for i in(-4,0,4) for j in(-5.5,-2,2,5.5)): s=strzalka(s,(xx,yy),zz); done=True; break
                if done: break
            print('strzalka',n,done)
        ok=dobra(s,v0); bad+=not ok or o1 is None
        w=cq.Workplane(s); E(w,f'{d}/{n}.step'); w=rot(w,ax,a); b=w.val().BoundingBox(); w=w.translate((-b.xmin,-b.ymin,-b.zmin)); E(w,f'{d}/{n}.stl',tolerance=.05,angularTolerance=.2)
        print(('OK  ' if ok and o1 else 'BLAD'),n,'faz',nf,'|',o1,'|',o2,'| material -%.0f mm3 (%.1f%%)'%(v0-s.Volume(),100*(v0-s.Volume())/v0),flush=True)
print('BLEDOW',bad)
