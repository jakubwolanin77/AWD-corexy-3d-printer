# Plaskowniki 20x3 na krzyz, lewy i prawy bok (tylko do zlozenia): python mku.py
from mkk import box,cyl,cq,np,W
E=cq.exporters.export; Y=(-510.1,0.)
ZG={'L':(448.,448.),'P':(405.,448.)}; ZD=30.           # wysokosc srub: (przod, tyl) u gory, na dole
def plask(x,sg,p,q,off):
    p,q=np.array(p),np.array(q); L=np.linalg.norm(q-p); a=np.degrees(np.arctan2(q[1]-p[1],q[0]-p[0])); x0=x+sg*off
    s=W('YZ',origin=(x0,(p[0]+q[0])/2,(p[1]+q[1])/2)).transformed(rotate=(0,0,a)).rect(L+20,20).extrude(3*sg)
    for r in(p,q):
        s=s.cut(cyl(5.5,30,(x-15,r[0],r[1]),(1,0,0)))
    return s,L
N={}
for b,x,sg in(('L',-10.,-1),('P',520.1,1)):
    f,r=ZG[b]
    for n,(p,q,o) in dict(A=((Y[0],ZD),(Y[1],r),.06),B=((Y[0],f),(Y[1],ZD),3.08)).items():
        s,L=plask(x,sg,p,q,o); N[f'plaskownik_{b}_{n}']=s; print(b,n,'rozstaw otworow %.0f, dlugosc %.0f mm'%(L,L+20))
        for k,v in(('d',p),('g',q)): N[f'leb_{b}_{n}_{k}']=cyl(8.5,5,(x+sg*(o+3.01+1),v[0],v[1]),(sg,0,0))
        if o>1:
            for k,v in(('d',p),('g',q)): N[f'dyst_{b}_{k}']=cyl(10,o-.06,(x+sg*.06,v[0],v[1]),(sg,0,0)).cut(cyl(5.4,o,(x,v[0],v[1]),(sg,0,0)))
# tyl: jeden plaskownik od lewego slupka (dol) do prawego (gora), miedzy rama a uchwytami 48 V i 5 V
p,q=np.array([0.,ZD]),np.array([510.1,448.]); L=np.linalg.norm(q-p); s=W('XZ',origin=((p[0]+q[0])/2,10.06,(p[1]+q[1])/2)).transformed(rotate=(0,0,np.degrees(np.arctan2(q[1]-p[1],q[0]-p[0])))).rect(L+20,20).extrude(-2.9)
for r in(p,q): s=s.cut(cyl(5.5,30,(r[0],0,r[1]),(0,1,0))); N['leb_T_%d'%r[0]]=cyl(8.5,5,(r[0],14.,r[1]),(0,1,0))
s=s.intersect(box(-9.9,0,0,519.9,30,460)); N['plaskownik_T']=s;      # rogi scisz do obrysu slupka, inaczej zahacza o plaskowniki boczne
print('T rozstaw otworow %.0f, dlugosc %.0f mm'%(L,L+20))
for n,s in N.items(): E(s,f'cache/swiat/{n}.step')
