from zastrzaly import *
import zastrzaly as Z
def go(rogi=(),A=0,c=141.,kc=5000,kb=(700,700,20000),el=True):
    Z.EXTRA=EXTRA if el else []
    SY=Z.SY;SX=Z.SX;EZ=Z.EZ
    old=Z.lat
    fl=[p for x in(0.,510.1) for p in(((x,0.,10.),(x,-510.1,zY),A),((x,-510.1,10.),(x,0.,zY),A))] if A else []
    Z.lat=lambda **k: old(**{**k,'brace':k['brace']+fl})
    r=Z.wariant(list(rogi),c,kc,base='x',kb=kb); Z.lat=old; return 'X %.1f Y %.1f'%r
R=['TG','TD']; print('wszystko na nozkach guma 3 mm; nawias: bez masy elektroniki')
for n,a in(('bez',{}),('4 zastrzaly L200',dict(rogi=R)),('4 zastrzaly L150',dict(rogi=R,c=106.)),('6 zastrz L200',dict(rogi=R+['PD'])),('6 zastrz L280',dict(rogi=R+['PD'],c=200.)),('plask',dict(A=60)),('M8 krzyz',dict(A=36.6)),('plask+4',dict(rogi=R,A=60))):
    print('%-18s'%n,go(**a),'(',go(el=False,**a),') | TPU 40%:',go(kb=(250,250,1000),**a),'| odbojnik:',go(kb=(60,60,250),**a))
for k in(300,700,1600,5000): print('kx',k,go(kb=(k,k,20000)),go(rogi=R,kb=(k,k,20000)))
ms=mass(zY,1.05)+EXTRA+[((0,0,235),1.3)]; m=sum(q for _,q in ms); h=sum(p[2]*q for p,q in ms)/m; print('srodek ciezkosci elementow skupionych z=%.0f'%h, 'y=%.0f'%(sum(p[1]*q for p,q in ms)/m))
