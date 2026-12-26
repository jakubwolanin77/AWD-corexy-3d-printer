# Tuleje dystansowe rolek, szablon do docinania, przymiary etapu 13 i kontrola kolizji. .venv-cad/Scripts/python.exe tuleje.py
import warnings; warnings.filterwarnings("ignore")
import cadquery as cq,json,math,os,sys,trimesh,numpy as np
sys.stdout.reconfigure(encoding='utf-8'); bad=0
def P(*a): print(*a,flush=True)
def ck(ok,*a):
    global bad; bad+=not ok; P('OK  ' if ok else 'BLAD',*a)
def cy(d,h,x=0,y=0,z=0,di=0):
    w=cq.Workplane('XY',origin=(x,y,z)).circle(d/2); return (w.circle(di/2) if di else w).extrude(h)
def bx(x0,y0,z0,x1,y1,z1): return cq.Workplane('XY').box(x1-x0,y1-y0,z1-z0,centered=False).translate((x0,y0,z0))
def out(folder,n,s,rot=None):       # STEP w ukladzie czesci, STL ustawiony do druku
    os.makedirs(folder,exist_ok=True); s=s.val() if isinstance(s,cq.Workplane) else s; w=cq.Workplane(obj=s); ck(s.isValid() and len(w.solids().vals())==1,'bryla',n)
    cq.exporters.export(w,f'{folder}/{n}.step'); q=w.rotate((0,0,0),*rot) if rot else w; b=q.val().BoundingBox(); q=q.translate((-b.xmin,-b.ymin,-b.zmin)); cq.exporters.export(q,f'{folder}/{n}.stl',tolerance=.02,angularTolerance=.15)
    b=q.val().BoundingBox(); P(f'  {n}: {b.xlen:.1f} x {b.ylen:.1f} x {b.zlen:.1f} mm, {s.Volume()*1.07e-3:.1f} g')
def txt(s,t,size,face_o,xd,n,d=.6):  # napis wglebiony
    pl=cq.Plane(origin=face_o,xDir=xd,normal=n); return s.cut(cq.Workplane(pl).text(t,size,-d,combine=False,kind='bold'))
X,Y,Z=(1,0,0),(0,1,0),(0,0,1); nY=(0,-1,0)
# ---------- 1. tuleje ----------
DL=[1.6,3.6,17.3,19.4]; TOD,TID=7.0,5.2
for L in DL:
    for v,t in((0,''),(.2,'_plus'),(-.2,'_minus')): out('tuleje',f'tuleja_{L:.1f}{t}'.replace('.','_'),cy(TOD,L+v,di=TID))
# miejsca: (nazwa, x, y, dol widelek, gora widelek, [elementy od dolu])
R=12.0; ST={
 'T22':(-8.5,-455.95,507.27,524.58,['p1','t1.6','r12','t1.6','p1']),
 'T23':(518.9,-489.15,523.95,541.25,['p1','t1.6','r12','t1.6','p1']),
 'G1':(7.5,-247.25,508.30,543.25,['p1','r13.5','t19.4','p1']),
 'G2':(7.5,-260.70,508.30,543.25,['p1','t17.3','r12','t3.6','p1']),
 'G3':(498.8,-247.20,505.25,540.15,['p1','t19.4','r13.5','p1']),
 'G4':(498.85,-260.65,505.25,540.15,['p1','t3.6','r12','t17.3','p1'])}
CZ={'T22':515.92,'T23':532.60,'G1':515.95,'G2':532.60,'G3':532.60,'G4':515.90}   # srodek rolki w modelu
T=json.load(open('cache/final_mesh.json')); G={}
for n,(x,y,a,b,E) in ST.items():
    z=a; W=None; h=0
    for i,e in enumerate(E):
        k,L=e[0],float(e[1:])
        if k=='r': c=z+L/2
        else:
            s=cy(10 if k=='p' else TOD,L,x,y,z,di=5.3 if k=='p' else TID); G[f'{"podkladka" if k=="p" else "tuleja"} {n} {i}']=s
        z+=L; h+=L
    ck(-.02<=b-a-h<=.15,f'{n}: widelki {b-a:.2f}, stos {h:.2f}, luz {b-a-h:.2f}, srodek rolki {c:.2f} wobec {CZ[n]:.2f} ({c-CZ[n]:+.2f})'); ck(abs(c-CZ[n])<=.3,n,'wysokosc paska')
# kolizje z finalnym modelem: probki powierzchni walcow wobec bryl (trimesh bez silnika logicznego)
M={k:trimesh.Trimesh(v,f) for k,(v,f) in T.items() if f and 'Tuleje' not in k}
def inside(m,p):     # parzystosc przeciec promienia +z
    t=m.triangles; A,B,C=t[:,0],t[:,1],t[:,2]; r=np.zeros(len(p),bool)
    for i,q in enumerate(p):
        x,y=q[0]+.00131,q[1]+.00077; s=(t[:,:,0].min(1)<=x)&(t[:,:,0].max(1)>=x)&(t[:,:,1].min(1)<=y)&(t[:,:,1].max(1)>=y); a,b,c=A[s],B[s],C[s]
        d=(b[:,1]-c[:,1])*(a[:,0]-c[:,0])+(c[:,0]-b[:,0])*(a[:,1]-c[:,1]); u=((b[:,1]-c[:,1])*(x-c[:,0])+(c[:,0]-b[:,0])*(y-c[:,1]))/d; v=((c[:,1]-a[:,1])*(x-c[:,0])+(a[:,0]-c[:,0])*(y-c[:,1]))/d
        z=u*a[:,2]+v*b[:,2]+(1-u-v)*c[:,2]; r[i]=((u>=0)&(v>=0)&(u+v<=1)&(z>q[2])).sum()%2
    return r
sam=[(r_*math.cos(t),r_*math.sin(t)) for r_ in(.98,.8) for t in np.linspace(0,2*math.pi,48,endpoint=False)]
for k,s in G.items():
    b=s.val().BoundingBox(); c=((b.xmin+b.xmax)/2,(b.ymin+b.ymax)/2); r_=b.xlen/2; hits=set(); near=[]
    p=np.array([(c[0]+u*r_,c[1]+v*r_,z) for u,v in sam for z in np.linspace(b.zmin+.12,b.zmax-.12,5)])
    for n,m in M.items():
        lo,hi=m.bounds
        if (lo[0]-2>b.xmax)|(hi[0]+2<b.xmin)|(lo[1]-2>b.ymax)|(hi[1]+2<b.ymin)|(lo[2]>b.zmax)|(hi[2]<b.zmin) or n.split('|')[1] in(k.split()[1].lower(),) or 'rolka gantry' in n and np.hypot(*((lo+hi)/2-[*c,0])[:2])<1: continue
        if inside(m,p).any(): hits.add(n)
        if 'pasek' in n: 
            v=m.sample(4000); v=v[(v[:,2]>b.zmin)&(v[:,2]<b.zmax)]; near+= [float((np.hypot(v[:,0]-c[0],v[:,1]-c[1])-r_).min())] if len(v) else []
    ck(not hits and min(near,default=9)>.8,f'kolizje {k}:',hits or 'brak',f'pasek {min(near):.1f} mm' if near else '')
q=cq.Workplane(obj=cq.Compound.makeCompound([s.val() for s in G.values()])); cq.exporters.export(q,'cache/tuleje_zestaw.step'); json.dump({k:[[ [round(c,3) for c in v.toTuple()] for v in t[0]],t[1]] for k,s in G.items() for t in[s.val().tessellate(.05,.2)]},open('cache/tuleje_mesh.json','w'))
# ---------- 2. szablon do docinania i segregowania ----------
W0,B0=16.0,3.0; s=None; n=[1.6,3.6,17.3,19.4]; lab={1.6:'T22 T23',3.6:'G2 G4',17.3:'G2 G4',19.4:'G1 G3'}
for i,L in enumerate(n):
    b=bx(i*W0,0,0,(i+1)*W0,30,B0+L); s=b if s is None else s.union(b)
for i,L in enumerate(n):
    s=s.cut(cy(7.25,L+1,(i+.5)*W0,22,B0)).cut(cy(5.6,9,(i+.5)*W0,22,-1)); s=txt(s,f'{L:.1f}'.replace('.',','),4.6,((i+.5)*W0,12.5,B0+L),X,Z); s=txt(s,lab[L].split()[0],3.6,((i+.5)*W0,7.6,B0+L),X,Z); s=txt(s,lab[L].split()[1],3.6,((i+.5)*W0,3.2,B0+L),X,Z)
out('tuleje','szablon_tulei',s)
# ---------- 3. przymiary ----------
O='przyrzady'
# slupek srodkowy: miedzy scianka lewego tylnego slupka (x=10) i slupka srodkowego (215,16); slupki stoja na roznych Y, wiec listwa jest szeroka
def nastaw(L,w,h):    # listwa z regulowana koncowka: leb M5x16 (5 mm) wystaje, nakretka wcisnieta od gory, druga nakretka kontruje
    e=L-5-4.0; s=bx(0,0,0,e,w,h); s=s.cut(cq.Workplane('YZ',origin=(e-22,w/2,h/2)).circle(2.7).extrude(30)); s=s.cut(bx(e-12.2,w/2-4.1,h/2-4.7,e-7.8,w/2+4.1,h+1)); return s,e
s,e=nastaw(205.2,40,12); s=txt(s,'205,2  SŁUPEK Z2',9,(92,20,12),X,Z); out(O,'wzorzec_slupka_205.2',s)
s=bx(0,0,0,31.5,15,12); s=txt(s,'31,5',8,(15.75,7.5,12),X,Z); out(O,'wzorzec_konca_szyny_Y_31.5',s)
# polozenie tylnej kuli: hak zaczepia o bok ramy stolu, listwa lezy pod tylnym profilem, koniec dotyka Z_kula_tyl
s=bx(0,0,0,123,20,8).union(bx(-6,0,0,0,20,24)); s=txt(s,'123,0  Z KULA TYL',7,(62,0,4) if 0 else (62,10,0),X,(0,0,-1)); out(O,'wzorzec_kuli_123.0',s,(Y,-90) if 0 else (X,90))
# kolo na wale: stopa na czole silnika, spod wargi 22,5 mm, szczelina na wal
s=bx(11.7,-7,0,20,7,28.5).union(bx(-7,-7,22.5,12,7,28.5)).cut(bx(-8,-3,20,3,3,30)); s=txt(s,'22,5',5.2,(20,0,14),Y,X); out(O,'przymiar_kola_22.5',s,(X,90))
# kontrola przymiarow w modelu
def pts(s,nn=900): v=trimesh.load(s,force='mesh') if isinstance(s,str) else s; return v.sample(nn)
def tm(f,tr=(0,0,0)): a,b=cq.importers.importStep(f).val().tessellate(.05,.2); return trimesh.Trimesh([[p.x+tr[0],p.y+tr[1],p.z+tr[2]] for p in a],b)
def poz(t,m,skip=()):
    lo,hi=m.bounds; p,fi=trimesh.sample.sample_surface(m,1500,seed=1); p=p-m.face_normals[fi]*.3; h=set()
    for k,q in M.items():
        l2,h2=q.bounds
        if (l2>hi).any() or (h2<lo).any() or any(z in k for z in skip): continue
        w=inside(q,p)
        if w.any(): h.add(k); P('   punkty',k,int(w.sum()),p[w].min(0).round(2),p[w].max(0).round(2))
    ck(not h,'przymiar',t,'kolizje:',h or 'brak')
poz('slupek',tm('przyrzady/wzorzec_slupka_205.2.step',(10,-30,150)),('Plask','Elektr','Kable','Mocow'))
poz('szyna Y',tm('przyrzady/wzorzec_konca_szyny_Y_31.5.step').apply_transform([[0,-1,0,7.5],[1,0,0,-41.5],[0,0,1,481.55],[0,0,0,1]]),('Mocow','Silniki','Dodatki','Paski','Rolki','kolo','Krancow'))
poz('kula tyl',tm('przyrzady/wzorzec_kuli_123.0.step',(104.14,-156.55,283.55)),('kula T','ramie','docisk','kolki'))
for k,z0 in(('RL',515.92-16.0),): P('czolo silnika RL',M['Silniki|silnik RL'].bounds[1][2],'kolo',M['Silniki|kolo RL'].bounds[:,2])
sd=tm('przyrzady/siodlo_szyny.step')
def ob(m,A): m=m.copy(); m.apply_transform(A); return m
poz('siodlo na szynie Z1',ob(sd,[[0,0,1,9.95],[1,0,0,-510.35],[0,1,0,200],[0,0,0,1]]),('Mocow','Ruch Z')); poz('siodlo na szynie Z2',ob(sd,[[1,0,0,225.16],[0,0,-1,-30.04],[0,1,0,200],[0,0,0,1]]),('Mocow','Plask','Ruch Z'))
P('BLEDOW',bad)
