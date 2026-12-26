# Etap 5b: ugiecia mocowan z ASA pod naciagiem paska, gmsh + CalculiX (C3D10). .venv-cad/Scripts/python.exe mes_uchwyty.py
import numpy as np,subprocess,os,json,sys,cadquery as cq
Z='cache/ccx'; os.makedirs(Z,exist_ok=True); T=40.; E=2000.     # N na odcinek paska; MPa
FR=[r['bbox'] for r in json.load(open('inventory_all.json',encoding='utf-8')) if 'Profiles500' in r['parents']]
fr=[]
for r in json.load(open('inventory_all.json',encoding='utf-8')):
    if 'Profiles500' in r['parents']:
        b=list(r['bbox']); 
        if r['name'] in('Body009','Body012'): b[2]-=18.5; b[5]-=18.5
        fr.append(b)
# nazwa: pliki, srodek kola/rolki (x,y,z), sila, promien otworu, typ
C={'RL':(['RL_sanie','RL_wspornik_wewn','RL_wspornik_zewn'],(-5.7,-41.1,515.9),(0,-2*T,0),'silnik'),
 'RR':(['RR_sanie','RR_wspornik_wewn','RR_wspornik_zewn'],(512.,-41.1,532.6),(0,-2*T,0),'silnik'),
 'FL':(['FL_mocowanie'],(7.5,-477.,532.6),(T,T,0),'silnik'),'FR':(['FR_mocowanie'],(498.9,-455.9,515.9),(-T,T,0),'silnik'),
 't022':(['t022_blok'],(-8.5,-455.9,515.9),(T,T,0),'rolka'),'t023':(['t023_blok'],(518.9,-489.1,532.6),(-T,T,0),'rolka')}
def run(k):
    files,c,F,typ=C[k]; s=None
    for f in files: q=cq.importers.importStep(f'parts_v2/{f}.step').val(); s=q if s is None else s.fuse(q,tol=.02)
    cq.exporters.export(cq.Workplane(s),f'{Z}/{k}.step')
    subprocess.run([r'D:\freecad\bin\gmsh.exe',f'{k}.step','-3','-order','2','-clmax','5','-clmin','1.2','-format','inp','-o',f'{k}_m.inp'],cwd=Z,capture_output=True,timeout=300)
    N={};EL=[];mode=None;buf=[]
    for l in open(f'{Z}/{k}_m.inp'):
        if l.startswith('*'): mode='N' if l.upper().startswith('*NODE') else ('E' if 'C3D10' in l.upper() else None); continue
        v=[x for x in l.strip().split(',') if x.strip()]
        if mode=='N': N[int(v[0])]=[float(x) for x in v[1:4]]
        elif mode=='E':
            buf+=[int(x) for x in v]
            if len(buf)==11: EL.append(buf); buf=[]
    for e in EL:      # proste krawedzie elementow (wezly srodkowe w polowie krawedzi)
        for m_,(a_,b_) in zip(e[5:],((1,2),(2,3),(3,1),(1,4),(2,4),(3,4))): N[m_]=[(p+q)/2 for p,q in zip(N[e[a_]],N[e[b_]])]
    used=sorted({q for e in EL for q in e[1:]}); P=np.array([N[i] for i in used]); 
    fix=np.zeros(len(P),bool)
    for b in fr: fix|=np.all((P>np.array(b[:3])-.4)&(P<np.array(b[3:])+.4),axis=1)
    if typ=='silnik': d=np.hypot(P[:,0]-c[0],P[:,1]-c[1]); L=(d<21)&(d>10.5)&(np.abs(P[:,2]-(c[2]+13.5))<9)       # plyta silnika: silnik wisi nad plyta, kolo ok. 7..16 mm pod nia
    else: d=np.hypot(P[:,0]-c[0],P[:,1]-c[1]); L=(d<5.5)&(np.abs(P[:,2]-c[2])>6)&(np.abs(P[:,2]-c[2])<20)
    L&=~fix; Q=P[L]; ctr=Q.mean(0); r=Q-ctr; n=len(Q); f=np.tile(np.array(F,float)/n,(n,1)); arm=np.array(c)-ctr; arm[:2]=0; Mo=np.cross(arm,np.array(F,float))
    # rozklad momentu: f = w x r, gdzie suma r x (w x r) = Mo
    I=sum(np.dot(x,x)*np.eye(3)-np.outer(x,x) for x in r); w=np.linalg.solve(I,Mo-np.cross(r,f).sum(0)); f+=np.cross(w,r)
    s='*NODE,NSET=NALL\n'+''.join('%d,%.5f,%.5f,%.5f\n'%(i,*N[i]) for i in used)+'*ELEMENT,TYPE=C3D10,ELSET=EA\n'+''.join(','.join(map(str,e))+'\n' for e in EL)
    s+='*MATERIAL,NAME=ASA\n*ELASTIC\n%g,0.35\n*SOLID SECTION,ELSET=EA,MATERIAL=ASA\n*BOUNDARY\n'%E+''.join('%d,1,3\n'%used[i] for i in np.where(fix)[0])
    s+='*STEP\n*STATIC\n*CLOAD\n'+''.join('%d,%d,%.6f\n'%(used[i],j+1,f[a,j]) for a,i in enumerate(np.where(L)[0]) for j in range(3))+'*NODE PRINT,NSET=NALL\nU\n*EL PRINT,ELSET=EA\nS\n*END STEP\n'
    open(f'{Z}/{k}.inp','w').write(s); subprocess.run([r'D:\freecad\bin\ccx.exe','-i',k],cwd=Z,capture_output=True,timeout=900,env={**os.environ,'OMP_NUM_THREADS':'2'})
    U={};S=[];m=0
    for l in open(f'{Z}/{k}.dat'):
        if 'displacements' in l: m=1; continue
        if 'stresses' in l: m=2; continue
        v=l.split()
        if m==1 and len(v)==4: U[int(v[0])]=[float(x) for x in v[1:]]
        elif m==2 and len(v)==8: S.append([float(x) for x in v[2:]]+[int(v[0])])
    u=np.array([U[i] for i in used]); a=np.c_[np.ones(n),np.zeros((n,0))]
    # ruch sztywny plyty -> przemieszczenie srodka kola
    B=[];bb=[]
    for x,uu in zip(r,u[L]): B+=[[1,0,0,0,x[2],-x[1]],[0,1,0,-x[2],0,x[0]],[0,0,1,x[1],-x[0],0]]; bb+=list(uu)
    q=np.linalg.lstsq(np.array(B),np.array(bb),rcond=None)[0]; up=q[:3]+np.cross(q[3:],np.array(c)-ctr); tilt=np.degrees(np.hypot(q[3],q[4]))
    S=np.array(S); vm=np.sqrt(.5*((S[:,0]-S[:,1])**2+(S[:,1]-S[:,2])**2+(S[:,2]-S[:,0])**2)+3*(S[:,3]**2+S[:,4]**2+S[:,5]**2)); 
    im=np.argsort(vm)[-1]; em={e[0]:e[1:5] for e in EL}[int(S[im,6])]; pm=np.mean([N[i] for i in em],0)
    d=np.hypot(up[0],up[1]); Fm=np.hypot(F[0],F[1])
    print('%-5s wezlow %6d zamoc. %5d obciaz. %4d | kolo: ux %+.4f uy %+.4f mm, razem %.4f; przechyl %.3f st | sztywnosc %.0f N/mm | E 1.5: %.4f, E 2.5: %.4f mm | von Mises p99.9 %.2f, max %.2f MPa przy (%.0f,%.0f,%.0f)'%(k,len(P),fix.sum(),n,up[0],up[1],d,tilt,Fm/d,d*2/1.5,d*2/2.5,np.percentile(vm,99.9),vm.max(),*pm)); sys.stdout.flush()
for k in sys.argv[1:] or C: 
    try: run(k)
    except Exception as e: print(k,'BLAD',repr(e))
