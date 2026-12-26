# Niezalezna kontrola eksportow (CadQuery + skill parametric-3d-printing). .venv-cad\Scripts\python kontrola_cq.py <folder>
import sys,os,glob,math,itertools
SK=os.path.expanduser(r'~\.claude\skills\parametric-3d-printing'); sys.path.insert(0,SK)
import numpy as np,cadquery as cq,trimesh
from mating import check_mating,overlap,MatingError
from stl_to_3mf import convert
sys.stdout.reconfigure(encoding='utf-8'); OD=sys.argv[1]; L=[]; bad=0
def P(*a): t=' '.join(map(str,a)); L.append(t); print(t,flush=True)
S={os.path.basename(f)[:-5]:cq.importers.importStep(f) for f in sorted(glob.glob(OD+'/*.step'))}
os.makedirs(OD+'/3mf',exist_ok=True)
def thick(m,n=1500):
    rng=np.random.default_rng(1); p,fi=trimesh.sample.sample_surface(m,n,seed=1); d=-m.face_normals[fi]; o=p+d*1e-3; T=m.triangles; a=T[:,0]; e1=T[:,1]-a; e2=T[:,2]-a; r=[]
    for O,D,F in zip(o,d,fi):
        h=np.cross(D,e2); q=(e1*h).sum(1); ok=np.abs(q)>1e-9; q=np.where(ok,q,1); s=O-a; u=(s*h).sum(1)/q; c=np.cross(s,e1); v=(c@D)/q; t=(e2*c).sum(1)/q
        g=ok&(u>=0)&(v>=0)&(u+v<=1)&(t>1e-2)&((m.face_normals@D)>.9); r.append(t[g].min() if g.any() else 99)
    return np.array(r)
for n,w in S.items():
    f=f'{OD}/{n}.stl'; m=trimesh.load(f,force='mesh'); v=w.val().Volume(); nz=m.face_normals[:,2]; zc=m.triangles[:,:,2].min(1); A=m.area_faces
    ov=A[(nz<-.7072)&(zc>.05)].sum(); bed=A[(nz<-.99)&(zc<.05)].sum(); t=thick(m)
    g=convert(f,f'{OD}/3mf/{n}.3mf'); k=trimesh.load(g,force='mesh'); ok=m.is_watertight and m.is_winding_consistent and abs(m.volume/v-1)<.01 and k.is_watertight and abs(k.volume/v-1)<.01 and w.val().isValid() and len(w.solids().vals())==1
    bad+=not ok; P(f'{"OK  " if ok else "BLAD"} {n}: STL szczelna {m.is_watertight}, 3MF szczelna {k.is_watertight}, objetosc STEP/STL/3MF {v:.0f}/{m.volume:.0f}/{k.volume:.0f}, nawis >45st {ov:.0f} mm2, podstawa {bed:.0f} mm2, grubosc min {np.min(t):.2f}, udzial scian <1.6 mm {100*np.mean(t<1.6):.1f}%')
nm=[k for k in S if 'gantry' not in k] if 'RL_sanie' in S else []
for a,b in itertools.combinations(nm,2):
    p,q=S[a].val().BoundingBox(),S[b].val().BoundingBox()
    if p.xmax<q.xmin or q.xmax<p.xmin or p.ymax<q.ymin or q.ymax<p.ymin or p.zmax<q.zmin or q.zmax<p.zmin: continue
    v=overlap(S[a],S[b]); bad+=v>.5; P(f'{"OK  " if v<=.5 else "BLAD"} nakladanie {a} / {b}: {v:.2f} mm3')
def cyl(d,x,y,z0,h): return cq.Workplane('XY',origin=(x,y,z0)).circle(d/2).extrude(h)
def mate(t,*a,**k):
    global bad
    try: check_mating(*a,**k); P('OK   pasowanie',t)
    except MatingError as e: bad+=1; P('BLAD pasowanie',t,'|',e)
if 'RL_sanie' in S:
    zl,zu=515.92,532.60; ys=-41.15
    for tag,x0,pb in(('RL',-5.74,zl+8),('RR',512.04,zu+8)):
        for q in(-1,1):
            x=x0+q*40.4; br=[k for k in S if k.startswith(tag+'_wsp') and S[k].val().BoundingBox().xmin<x<S[k].val().BoundingBox().xmax][0]
            for d in(0,8):
                bolt=cyl(5,x,ys-12+4,pb-12,34); mate(f'{tag} sruba blokady x={x:.1f} przesuw {d}: sanie',S[tag+'_sanie'].translate((0,d,0)),bolt,clearance=.25,axes=('x',))   # fasolka wzdluz Y celowo
                mate(f'{tag} sruba blokady x={x:.1f} przesuw {d}: {br}',S[br],bolt,clearance=.25,axes=('x',))
            if q: v=overlap(S[br].translate((0,0,-.02)),S[tag+'_sanie']); P(f'{"OK  " if v<.5 else "BLAD"} sanie leza na {br} (z)'); bad+=v>=.5
            v=overlap(S[br].translate((0,0,.3)),S[tag+'_sanie']); P(f'{"OK  " if v>5 else "BLAD"} {br} podpiera sanie, styk ok. {v/.3:.0f} mm2'); bad+=v<=5
    for n,x,y,z in(('t022_blok',-8.5,-455.9,zl),('t023_blok',518.9,-489.1,zu)):
        st=cyl(17.9,x,y,z-6,12).union(cyl(10,x,y,z-8.5,17)).union(cyl(5,x,y,z-14,30)); mate(f'{n}: rolka, podkladki i os M5',S[n],st,clearance=.4,axes=('y','z'))
        nut=cq.Workplane('XY',origin=(x,y,z-8.65-10+.3)).polygon(6,8/math.cos(math.pi/6)).extrude(4).rotate((x,y,0),(x,y,1),0)
        mate(f'{n}: nakretka M5 w kieszeni nie obraca sie/nie wypada w Y',S[n],nut,clearance=.35,axes=('y',))
if 'Z_ramie_tyl' in S:
    for n,x,y in(('lewy',74.1,-436.9),('prawy',436.0,-436.9),('tyl',260.2,-113.0)):
        lz={'lewy':'lewe','prawy':'prawe','tyl':'tyl'}[n]; mate('lozysko 608 w gniezdzie '+lz,S['Z_lozysko_'+lz],cyl(22,x,y,406.05,6.9),clearance=.35,axes=('x','y'))
        mate('silnik Z w kieszeni '+n,S['Z_silnik_'+n],cq.Workplane('XY',origin=(x,y,1)).rect(42.3,42.3).extrude(38.9),clearance=.35,axes=('x','y') if n=='tyl' else ('x',))   # przednie kieszenie sa celowo otwarte od frontu, w Y trzymaja sruby M3
if 'docisk_lewy' in S:
    for n,x0 in(('docisk_lewy',229.8),('docisk_prawy',268.3)):
        for z in(522.7,539.4): mate(f'{n}: pasek 9 mm w kanale z={z}',S[n],cq.Workplane('XY').box(14.8,.6,9,centered=False).translate((x0,-254.4,z-4.5)),clearance=.7,axes=('z',))
P('BLEDOW',bad); open(OD+'/kontrola_cadquery.txt','w',encoding='utf-8').write('\n'.join(L))
