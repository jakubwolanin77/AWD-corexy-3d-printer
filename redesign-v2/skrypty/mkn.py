# Nozki antywibracyjne i zlacza zastrzalow ze scinkow 2020: python mkn.py [dlugosc_scinka]
from mkk import box,cyl,save,cq,np,V,W
import os,sys
L=float(sys.argv[1]) if len(sys.argv)>1 else 200.
H_BOSS=22.; PAD_D,PAD_H=40.,5.          # regulacja 0-15 mm; wkladka TPU 100 % albo guma 3-5 mm
def hexa(af,h,z): return W('XY',origin=(0,0,z)).polygon(6,af/np.cos(np.pi/6)).extrude(h)
PL=9.                                   # plyta: M5x16 + 2 podkladki
def gorna():    # z=0 to spod ramy, naroznik w (0,0), belki w strone +x i -y; nakretka M5 wciskana od spodu
    s=W('XY').polyline([(-10,10),(62,10),(62,-10),(10,-10),(10,-62),(-10,-62)]).close().extrude(-PL).edges('|Z').fillet(3)
    s=s.union(W('XY').polyline([(8,10),(8,-8),(-10,-8),(-10,-40),(10,-10),(40,10)]).close().extrude(-PL)).union(cyl(24,H_BOSS,(0,0,-H_BOSS)).intersect(box(-10,-99,-99,99,10,0)))
    s=s.union(box(-10,-10,-H_BOSS,10,10,0)).cut(cyl(5.5,99,(0,0,-60))).cut(hexa(8.2,4.5,-H_BOSS))
    for x,y in((30,0),(51,0),(0,-30),(0,-51)): s=s.cut(cyl(5.4,20,(x,y,-15)))
    return s
def dolna():    # stopa: leb M5x45 DIN 912 od spodu, nakretka na wierzchu
    s=W('XY',origin=(0,0,5)).circle(23).workplane(offset=11).circle(12).loft().union(cyl(46,5,(0,0,0)))
    return s.cut(cyl(PAD_D+.6,2,(0,0,-.001))).cut(cyl(9.2,4.5,(0,0,1.5))).cut(cyl(5.4,99,(0,0,-1)))
def wkladka(): return cyl(PAD_D,PAD_H,(0,0,0)).cut(cyl(10,1.5,(0,0,PAD_H-1.5)))
# zlacze zastrzalu: u wzdluz profilu ramy, v od profilu do srodka pola, w w poprzek (0..20), blacha na w=20..25 od srodka drukarki
S0=16.; q=2**-.5
def zlacze(lustro=False):
    d=np.array([q,q]); n=np.array([q,-q]); A=S0*d+10*n; B=S0*d-10*n; E1=(S0+48)*d+10*n; E2=(S0+48)*d-10*n
    k=W('XY').polyline([(-30,0),(24,0),tuple(A),tuple(B),(-6,6),(-30,6)]).close().extrude(20)
    p=W('XY',origin=(0,0,20)).polyline([(-30,-19),(26,-19),(26,0),tuple(E1),tuple(E2),(-30,6)]).close().extrude(5).edges('|Z').edges('<X or >X or >Y').fillet(2)
    s=k.union(p)
    s=s.cut(cyl(5.4,20,(-19,-2,10),(0,1,0)))
    for u in(-20,14): s=s.cut(cyl(5.4,20,(u,-10,15)))
    for t in(12,36): c=(S0+t)*d; s=s.cut(cyl(5.4,20,(c[0],c[1],15)))
    return s.mirror('YZ') if lustro else s
P={'nozka_gorna':(gorna(),('X',180)),'nozka_dolna':(dolna(),('X',180)),'nozka_wkladka_TPU':(wkladka(),None)}
Q={'zastrzal_zlacze_A':(zlacze(),('X',180)),'zastrzal_zlacze_B':(zlacze(True),('X',180))}
def naswiat(s,o,u,v,w):    # (u,v,w) -> swiat; det +1
    m=cq.Matrix([[u[i],v[i],w[i],o[i]] for i in range(3)]); return cq.Workplane(s.val().transformGeometry(m))
if __name__=='__main__':
    os.makedirs('nozki',exist_ok=True); os.makedirs('zastrzaly',exist_ok=True); save(P,'nozki'); save(Q,'zastrzaly')
    for n in list(P)+list(Q): os.remove(f'cache/swiat/{n}.step')
    E=cq.exporters.export; N={}
    g=gorna(); f=dolna().union(wkladka().translate((0,0,-3))).union(cyl(5,45,(0,0,6))).union(cyl(8.5,5,(0,0,1))).translate((0,0,-H_BOSS-14-16))
    for k,(x,y,a) in dict(RL=(0,0,0),RR=(510.1,0,-90),FR=(510.1,-510.1,180),FL=(0,-510.1,90)).items():
        N['nozka_'+k]=g.rotate((0,0,0),(0,0,1),a).translate((x,y,0)); N['stopa_'+k]=f.translate((x,y,0))
    T=(L+2*S0)*q
    for nm,zb,sg in(('gora',461.5,1),('dol',20.,-1)):
        for bok in(0,1):
            z1=zb-sg*T; y1=-10-T; x0=-10 if bok==0 else 520.0; wx=1 if bok==0 else -1
            for wh,o,u,v in(('slup',(x0,-10,z1),(0,0,sg),(0,-1,0)),('belka',(x0,y1,zb),(0,1,0),(0,0,-sg))):
                w=np.cross(u,v); A=Q['zastrzal_zlacze_A'][0] if w[0]*wx>0 else Q['zastrzal_zlacze_B'][0]
                if w[0]*wx>0: s=naswiat(A,o,u,v,(wx,0,0))
                else: s=naswiat(zlacze(),o,u,v,(wx,0,0))       # B = lustro A
                N[f'zlacze_{nm}_{bok}_{wh}']=s
            a=np.array([-10,z1])+S0*q*np.array([-1,sg]); d=np.array([-q,sg*q]); b=a+L*d; n=np.array([sg*q,q])*10
            pts=[tuple(a+n),tuple(b+n),tuple(b-n),tuple(a-n)]; X=(-10,20) if bok==0 else (500.05,20)
            N[f'scinek_{nm}_{bok}']=W('YZ',origin=(X[0],0,0)).polyline(pts).close().extrude(20)
    for n,s in N.items(): E(s,f'cache/swiat/{n}.step')
    print('scinek',L,'odleglosc od naroza po profilu',round(T+10,1))
