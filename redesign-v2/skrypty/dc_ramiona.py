# Etap 6 A: ramiona Z z ASA, bryla + CalculiX; wozek prowadzi X/Y, nakretka niesie Z. .venv-cad/Scripts/python.exe dc_ramiona.py nazwa
import numpy as np,subprocess,sys,os,cadquery as cq,json
from dc_fem import mesh,solve,spread,rigid
g=9.81
CFG={'Z_ramie_lewe':((114.2,-426.5),(74.1,-436.9),'x',26.2,(14.7,14.7)),'Z_ramie_tyl':((254.15,-146.5),(260.2,-113.0),'y',-46.2,(29.0,29.0))}
k=sys.argv[1]; b,nut,ax,f0,_=CFG[k.replace('_400','')]; wz=float(sys.argv[2]) if len(sys.argv)>2 else 40.
s=cq.importers.importStep(f'os_Z{"_400" if k.endswith("_400") else ""}/{k}.step').val(); bb=s.BoundingBox(); print(k,'gabaryt',[round(v,1) for v in(bb.xmin,bb.ymin,bb.zmin,bb.xmax,bb.ymax,bb.zmax)])
used,P,EL=mesh(s,k,4.5)
i=0 if ax=='x' else 1; car=(np.abs(P[:,i]-f0)<.3)&((P[:,1]<-493) if ax=='x' else (P[:,0]<243))
sgn=1 if ax=='x' else 1
nb=(np.abs(P[:,2]-(P[:,2].min()+10))<6)&(np.abs(P[:,0]-nut[0])<17)&((np.abs(P[:,1]-(nut[1]+(-16 if ax=='x' else 16)))<.4)|(np.abs(P[:,1]-(nut[1]+(-6 if ax=='x' else 6)))<.4))
seat=(np.hypot(P[:,0]-b[0],P[:,1]-b[1])<11)&(P[:,2]>P[:,2].max()-60)
top=P[(np.hypot(P[:,0]-b[0],P[:,1]-b[1])<11)][:,2].max(); seat=(np.hypot(P[:,0]-b[0],P[:,1]-b[1])<11)&(P[:,2]>top-9)&(P[:,2]<top-1)
c=(b[0],b[1],top); f=spread(P[seat],c,(0,0,-wz)); print('  wezly: wozek %d nakretka %d gniazdo %d, sila %.0f N'%(car.sum(),nb.sum(),seat.sum(),wz))
for nm,bc in(('nakretka niesie Z, wozek prowadzi',[(car,(1,2)),(nb,(3,))]),):
    u,S,vm,pos=solve(k,used,P,EL,bc,[(seat,f)]); d,rot=rigid(P[seat],u[seat],c); m=np.argmax(vm); o=np.argsort(vm)
    print('  %s, E 2000: kula ux %+.4f uy %+.4f uz %+.4f mm, przechyl %.3f st | von Mises p99.9 %.2f, max %.2f MPa przy (%.0f,%.0f,%.0f)'%(nm,*d,np.degrees(np.hypot(rot[0],rot[1])),np.percentile(vm,99.9),vm[m],*pos[m]))
    for T,E in((23,2000),(60,1500),(80,1000),(90,600)): print('     %d C, E %d MPa: uz %+.4f mm, bok %.4f mm; po pelzaniu (E/3) uz %+.3f mm'%(T,E,d[2]*2000/E,np.hypot(d[0],d[1])*2000/E,d[2]*6000/E))
sb=S[:,2]; m=np.argmax(sb); print('  w poprzek warstw (os druku Z): rozciaganie max %.2f MPa przy (%.0f,%.0f,%.0f), p99.9 %.2f'%(sb[m],*pos[m],np.percentile(sb,99.9)))
