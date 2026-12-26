# Etap 6 B: mocowania XY, druga metoda: trzymane TYLKO pod podkladkami srub (granica gorna ugiecia), gestsza siatka. .venv-cad/Scripts/python.exe dc_uchwyty.py nazwa
import sys,numpy as np,cadquery as cq
from dc_fem import *
T=40.; Zp=481.5
def ring(P,c,ax,r0=2.5,r1=5.2):      # wezly pod podkladka i na sciance otworu przy podkladce
    c=np.array(c,float); d=P-c; h=d[:,ax]; o=[i for i in range(3) if i!=ax]; q=np.hypot(d[:,o[0]],d[:,o[1]]); return (np.abs(h)<.35)&(q<r1)
C={'RL':(['RL_sanie','RL_wspornik_wewn','RL_wspornik_zewn'],(-5.7,-41.1,515.9),(0,-2*T,0),[((q*17.15,y,471.5),0) for q in(-1,1) for y in(-53.5,-24)]+[((q*17.15,0,z),0) for q in(-1,1) for z in(506.7,550.9)]),
 'FL':(['FL_mocowanie'],(7.5,-477.,532.6),(T,T,0),[((-19,y,471.5),0) for y in(-490,-476.5)]+[((-19,-510.1,z),0) for z in(491.5,523.5)]+[((x,-510.2,508.1),2) for x in(17.5,31)]),
 'FR':(['FR_mocowanie'],(498.9,-455.9,515.9),(-T,T,0),[((527.25,y,471.5),0) for y in(-472,-440)]+[((527.25,-509.6,437),0)]+[((488.95,y,471.5),0) for y in(-438,-474)]),
 't022':(['t022_blok'],(-8.5,-455.9,515.9),(T,T,0),[((0,-489.7,516.5),1),((0,-484.2,489.5),2),((0,-471.5,489.5),2)]),
 't023':(['t023_blok'],(518.9,-489.1,532.6),(-T,T,0),[((510.1,-493.6,497.5),1),((510.1,-494.3,559.2),1),((492.9,-491,471.5),0)])}
k=sys.argv[1]; F0=sys.argv[2] if len(sys.argv)>2 else 'parts_v2'; files,c,F,B=C[k]; s=None
for f in files: q=cq.importers.importStep(f'{F0}/{f}.step').val(); s=q if s is None else s.fuse(q,tol=.02)
used,P,EL=mesh(s,'u_'+k+F0[:2],3.5,1.0); fix=np.zeros(len(P),bool); n=[]
for p,ax in B: m=ring(P,p,ax); n.append(int(m.sum())); fix|=m
d=np.hypot(P[:,0]-c[0],P[:,1]-c[1])
L=((d<27)&(d>14)&(np.abs(P[:,2]-(c[2]+16))<.4)) if k in('RL','FL','FR') else ((d<5.5)&(np.abs(P[:,2]-c[2])>6)&(np.abs(P[:,2]-c[2])<20))
L&=~fix; f=spread(P[L],c,F); u,S,vm,pos=solve('u_'+k+F0[:2],used,P,EL,[(fix,(1,2,3))],[(L,f)]); up,rot=rigid(P[L],u[L],c); far=np.ones(len(vm),bool)
for p,_ in B: far&=np.linalg.norm(pos-np.array(p),axis=1)>8
D=np.hypot(up[0],up[1]); Fm=np.hypot(F[0],F[1]); m=np.argmax(np.where(far,vm,0))
print('%-5s %s podkladki %s | E 2000: kolo ux %+.3f uy %+.3f razem %.3f mm, przechyl %.2f st, %.0f N/mm | 60 C (E 1500) %.3f mm | naprezenie poza srubami max %.1f MPa przy (%.0f,%.0f,%.0f), p99.9 %.1f'%(k,F0,n,up[0],up[1],D,np.degrees(np.hypot(rot[0],rot[1])),Fm/D,D/.75,vm[m],*pos[m],np.percentile(vm[far],99.9)))
b={'RL':2,'FL':2,'FR':2,'t022':0,'t023':0}[k]; sb=np.where(far,S[:,b],-9); m=np.argmax(sb); print('   w poprzek warstw (os druku %s, wsporniki RL: patrz raport): rozciaganie max %.1f MPa przy (%.0f,%.0f,%.0f), p99.9 %.1f'%('XYZ'[b],sb[m],*pos[m],np.percentile(sb[far],99.9)))
