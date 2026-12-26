import numpy as np,subprocess,os
Z='cache/dc'; os.makedirs(Z,exist_ok=True)
def mesh(shape,k,cl=4.,mn=1.2):
    import cadquery as cq; cq.exporters.export(cq.Workplane(shape),f'{Z}/{k}.step')
    subprocess.run([r'D:\freecad\bin\gmsh.exe',f'{k}.step','-3','-order','2','-clmax',str(cl),'-clmin',str(mn),'-format','inp','-o',f'{k}_m.inp'],cwd=Z,capture_output=True,timeout=400)
    N={};EL=[];mode=None;buf=[]
    for l in open(f'{Z}/{k}_m.inp'):
        if l.startswith('*'): mode='N' if l.upper().startswith('*NODE') else('E' if 'C3D10' in l.upper() else None); continue
        v=[x for x in l.strip().split(',') if x.strip()]
        if mode=='N': N[int(v[0])]=[float(x) for x in v[1:4]]
        elif mode=='E':
            buf+=[int(x) for x in v]
            if len(buf)==11: EL.append(buf); buf=[]
    for e in EL:
        for m_,(a,b) in zip(e[5:],((1,2),(2,3),(3,1),(1,4),(2,4),(3,4))): N[m_]=[(p+q)/2 for p,q in zip(N[e[a]],N[e[b]])]
    used=sorted({q for e in EL for q in e[1:]}); return used,np.array([N[i] for i in used]),EL
def spread(Q,c,F):      # sila F w punkcie c rozlozona na wezly Q (razem z momentem)
    ctr=Q.mean(0); r=Q-ctr; n=len(Q); f=np.tile(np.array(F,float)/n,(n,1)); Mo=np.cross(np.array(c)-ctr,np.array(F,float)); I=sum(np.dot(x,x)*np.eye(3)-np.outer(x,x) for x in r); return f+np.cross(np.linalg.solve(I,Mo),r)
def solve(k,used,P,EL,bc,loads,E=2000.,grav=None):    # bc: [(maska,(1,2,3))], loads: [(maska,f)]
    s='*NODE,NSET=NA\n'+''.join('%d,%.5f,%.5f,%.5f\n'%(i,*p) for i,p in zip(used,P))+'*ELEMENT,TYPE=C3D10,ELSET=EA\n'+''.join(','.join(map(str,e))+'\n' for e in EL)+'*MATERIAL,NAME=A\n*ELASTIC\n%g,.37\n*SOLID SECTION,ELSET=EA,MATERIAL=A\n*BOUNDARY\n'%E
    for ma,d in bc: s+=''.join('%d,%d,%d\n'%(used[i],j,j) for i in np.where(ma)[0] for j in d)
    s+='*STEP\n*STATIC\n*CLOAD\n'
    for ma,f in loads: s+=''.join('%d,%d,%.6f\n'%(used[i],j+1,f[a,j]) for a,i in enumerate(np.where(ma)[0]) for j in range(3))
    s+='*NODE PRINT,NSET=NA\nU\n*EL PRINT,ELSET=EA\nS\n*END STEP\n'; open(f'{Z}/{k}.inp','w').write(s)
    subprocess.run([r'D:\freecad\bin\ccx.exe','-i',k],cwd=Z,capture_output=True,timeout=900,env={**os.environ,'OMP_NUM_THREADS':'2'})
    U={};S=[];m=0
    for l in open(f'{Z}/{k}.dat'):
        if 'displacements' in l: m=1; continue
        if 'stresses' in l: m=2; continue
        v=l.split()
        if m==1 and len(v)==4: U[int(v[0])]=[float(x) for x in v[1:]]
        elif m==2 and len(v)==8: S.append([float(x) for x in v[2:]]+[int(v[0])])
    u=np.array([U[i] for i in used]); S=np.array(S); vm=np.sqrt(.5*((S[:,0]-S[:,1])**2+(S[:,1]-S[:,2])**2+(S[:,2]-S[:,0])**2)+3*(S[:,3]**2+S[:,4]**2+S[:,5]**2))
    em={e[0]:e[1:5] for e in EL}; ix={q:i for i,q in enumerate(used)}; pos=np.array([P[[ix[q] for q in em[int(e)]]].mean(0) for e in S[:,6]]); return u,S,vm,pos
def rigid(Q,u,c):
    ctr=Q.mean(0); A=[];b=[]
    for x,uu in zip(Q-ctr,u): A+=[[1,0,0,0,x[2],-x[1]],[0,1,0,-x[2],0,x[0]],[0,0,1,x[1],-x[0],0]]; b+=list(uu)
    q=np.linalg.lstsq(np.array(A),np.array(b),rcond=None)[0]; return q[:3]+np.cross(q[3:],np.array(c)-ctr),q[3:]
