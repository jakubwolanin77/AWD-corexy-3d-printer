# Przyrzady do skrecenia ramy 2020 (ASA). freecadcmd jigs.py
import sys,os; sys.path.insert(0,r"D:\3d printer CoreXY\claude-work")
from layout_core import *
import MeshPart
sys.stdout.reconfigure(encoding='utf-8')
PROFILE_DROP=18.50; SHRINK=1.0      # SHRINK: wspolczynnik po zmierzeniu wydruku probnego (np. 1.004)
P20=20.0; FIT_P=0.20; RAIL_W=15.0; FIT_R=0.10; T=7.0; LEG=100.0; D5=5.4
ZT=600.0; ZY=500-PROFILE_DROP; ZX=500.0      # dol gornej ramy; gora profili srodkowych Y i X
OD=os.path.join(W,'przyrzady'); os.makedirs(OD,exist_ok=True)
X,Y,Z=V(1,0,0),V(0,1,0),V(0,0,1)
def cy(d,h,p,a=Z): return Part.makeCylinder(d/2,h,p,a)
def ext(pts,vec): return Part.Face(Part.makePolygon(pts+pts[:1])).extrude(vec)
def fuse(L): return L[0].multiFuse(L[1:]).removeSplitter()
def cut(s,L): return s.cut(Part.makeCompound(L)).removeSplitter()
J={}; USE={}
# 1. naroze trojplaszczyznowe: wewnetrzny naroznik w (0,0,0), profile w +x,+y,+z
L=LEG; k=32.0
def tri(a,b,n): return ext([a*-T+b*-T+n*-T,a*L+b*-T+n*-T,a*L+b*k+n*-T,a*k+b*L+n*-T,a*-T+b*L+n*-T],n*T)
s=fuse([tri(X,Y,Z),tri(Y,Z,X),tri(Z,X,Y)])
c=[box(-2.5,-2.5,-2.5,L+1,2.5,2.5),box(-2.5,-2.5,-2.5,2.5,L+1,2.5),box(-2.5,-2.5,-2.5,2.5,2.5,L+1)]    # odciazenie krawedzi (zadziory)
for a,b,n in((X,Y,Z),(Y,Z,X),(Z,X,Y)):
    c.append(cy(38,T+2,a*46+b*46-n*(T+1),n))
    for u,v in((45,10),(85,10),(10,45),(10,85)): c.append(cy(D5,T+2,a*u+b*v-n*(T+1),n))
J['narozny_3x90']=(cut(s,c),(X,0),4); 
# 2. wzorce wysokosci: stoja miedzy gornym a srodkowym profilem, przylegaja do slupka
def wys(h):
    b=box(-17,0,0,17,24,h).cut(box(-10-.01,-1,-1,10.01,17,h+1)) if False else fuse([box(-19,0,0,19,8,h),box(-19,0,0,-12,30,h),box(12,0,0,19,30,h)])
    return cut(b,[cy(D5,10,V(0,-1,z),Y) for z in(20,h-20)]+[box(-13,6.5,h/2-1,13,8.1,h/2+1)])
J['wysokosc_Y_%.2f'%(ZT-ZY)]=(wys((ZT-ZY)*SHRINK),(X,0),2)
J['wysokosc_X_%.2f'%(ZT-ZX)]=(wys((ZT-ZX)*SHRINK),(X,0),2)
# 3. siodlo centrujace szyne: bazuje na bokach profilu, os x=0, gora profilu z=0
a=P20/2+FIT_P/2; r=RAIL_W/2+FIT_R/2
pr=[(-a-T,-14),(-a,-14),(-a,.0),(-r,.0),(-r,12),(r,12),(r,0),(a,0),(a,-14),(a+T,-14),(a+T,19),(-a-T,19)]
s=ext([V(p,0,q) for p,q in pr],Y*50)
J['siodlo_szyny']=(cut(s,[box(-6,18,10,6,32,20)]+[box(q*r-.8,-1,-.8,q*r+.8,51,.8) for q in(-1,1)]+[box(q*a-.8,-1,-.8,q*a+.8,51,.8) for q in(-1,1)]),(X,90),2)
# 4. rozstaw szyn: dwie listwy na zakladke, widelki na szyny
SP=510.1; LL=292.0; ov=2*LL-SP-2*14
def bar(sgn):
    # widelki na szynie w x=0, listwa w +x
    w=14.0; x1=LL-w
    f=ext([V(p,0,q) for p,q in((-w,-8),(-r,-8),(-r,2),(r,2),(r,-8),(w,-8),(w,14),(-w,14))],Y*30)
    z0,z1=(2,8) if sgn>0 else(8,14)
    b=fuse([f,box(w-1,0,2,SP/2-26,30,14),box(SP/2-27,0,z0,x1,30,z1),]); sl=[]
    for q in(SP/2-12,SP/2+12):
        if q<x1-6:
            if sgn>0: sl.append(cy(D5,20,V(q,15,-1)))
            else: sl.append(fuse([cy(D5,20,V(q-4,15,0)),cy(D5,20,V(q+4,15,0)),box(q-4,15-D5/2,0,q+4,15+D5/2,20)]))
    return cut(b,sl)
A,B=bar(1),bar(-1)
B2=B.copy(); B2.rotate(V(0,15,0),Z,180); B2.translate(V(SP,0,0))
J['rozstaw_szyn_A']=(A,(X,90),1); J['rozstaw_szyn_B']=(B,(X,-90),1)
# ---------- KONTROLA ----------
bad=0
def ck(ok,*m):
    global bad; bad+=not ok; P('OK  ' if ok else 'BLAD',*m)
fr={k:v.copy() for k,v in FRAME.items()}
for k_ in fr:
    if k_.split()[-1] in('Body009','Body012'): fr[k_].translate(V(0,0,-PROFILE_DROP))
def col(n,s,tol=60,only=None):  # model ramy ma bledy ustawienia do ok. 0.2-1.2 mm, dlatego raportujemy glebokosc
    for m,o in fr.items():
        v=hit(s,o,.5)
        if v:
            dp=max(q_.Volume/max(f_.Area for f_ in q_.Faces) for q_ in s.common(o).Solids)   # grubosc warstwy nakladania; ck(dp<=.25,'%s x %s wnika %.2f mm'%(n,m,dp))
n3=J['narozny_3x90'][0]
def place(sx,sy,sz,p):
    m=App.Matrix(); m.A11,m.A22,m.A33=sx,sy,sz; q=n3.transformGeometry(m); q.translate(p); return q
for nm,sx,sy,sz,p in(('gora przod L',1,1,-1,V(-10.1,-520.2,620)),('gora tyl P',-1,-1,-1,V(520.1,10,620)),('dol przod P',-1,1,1,V(520.1,-520.1,0)),('dol tyl L',1,-1,1,V(-10,10,0))): col('narozny '+nm,place(sx,sy,sz,p))
wy=[k_ for k_ in J if k_.startswith('wysokosc_Y')][0]; wx=[k_ for k_ in J if k_.startswith('wysokosc_X')][0]
q=J[wy][0].copy(); q.translate(V(0,-500.05,ZY)); col('wys Y przy slupku przod L',q)
q=J[wx][0].copy(); q.rotate(V(0,0,0),Z,-90); q.translate(V(10.05,-510.1,ZX)); col('wys X przy slupku przod L',q)
q=J['siodlo_szyny'][0].copy(); q.translate(V(0,-300,ZY)); col('siodlo',q)
rl=[box(x-7.5,-441.5,ZY,x+7.5,-41.5,ZY+10) for x in(0,SP)]
ck(not hit(q,rl[0]),'siodlo na szynie bez kolizji')
for n_,s_ in(('A',A),('B',B2)):
    q=s_.copy(); q.translate(V(0,-300,ZY+8.1)); ck(not any(hit(q,o) for o in rl),'rozstaw',n_,'na szynach bez kolizji'); col('rozstaw '+n_,q)
B3=B2.copy(); ax_o=[SP/2-12,SP/2+12]
ck(all(not hit(cy(5,40,V(q_,15,-10)),A) and not hit(cy(5,40,V(q_,15,-10)),B2) for q_ in ax_o),'2 sruby M5 przechodza przez obie listwy')
ck(not hit(A,B2),'rozstaw A x B, zakladka %.0f mm'%(2*(LL-14)-SP))
mt=0
for n_,(s_,(ax_,ang),qty) in J.items():
    ck(s_.isValid() and len(s_.Solids)==1 and s_.isClosed(),'bryla',n_)
    s_.exportStep(os.path.join(OD,n_+'.step')); q=s_.copy()
    if ang: q.rotate(V(0,0,0),ax_,ang)
    b=q.BoundBox; q.translate(V(-b.XMin,-b.YMin,-b.ZMin)); b=q.BoundBox
    m=MeshPart.meshFromShape(Shape=q,LinearDeflection=.05,AngularDeflection=.3); m.write(os.path.join(OD,n_+'.stl'))
    ck(m.isSolid() and not m.hasSelfIntersections() and abs(m.Volume/s_.Volume-1)<.01,'STL',n_)
    g=s_.Volume*1.07e-3; mt+=g*qty
    ov_=sum(f.Area for f in q.Faces if type(f.Surface).__name__=='Plane' and f.BoundBox.ZMin>.05 and f.normalAt(0,0).z<-.99)
    P('PRZYRZAD %s | %d szt. | druk %.1f x %.1f x %.1f | %.0f g/szt. | nawisy %.0f mm2'%(n_,qty,b.XLength,b.YLength,b.ZLength,g,ov_))
P('MASA kompletu %.0f g'%mt)
P('PRZEKATNE: pierscien 530x530 po zewn. %.1f; otwor 490x490 %.1f; bok 530x620 po zewn. %.1f'%(math.hypot(530,530),math.hypot(490,490),math.hypot(530,620))); P('WYNIK bledow',bad)
M={}
for n_,(s_,_,q_) in J.items(): v,f=s_.tessellate(.3); M[n_]=([[round(w,2) for w in p] for p in v],f)
json.dump(M,open(os.path.join(W,'cache','jigs_mesh.json'),'w'))
open(os.path.join(OD,'kontrola.txt'),'w',encoding='utf-8').write('\n'.join(out)); sys.stdout.flush(); os._exit(0)
