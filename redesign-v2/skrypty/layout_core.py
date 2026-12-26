# Studium rozmieszczenia napedow XY. Uruchom: freecadcmd layout.py   (jednostki: mm, uklad zlozenia)
import sys,os; sys.path.insert(0,r"D:\3d printer CoreXY\claude-work")
import FreeCAD as App, Part, json, math, traceback
from FreeCAD import Vector as V
from lib import R, shp, W
# ---------- PARAMETRY (ZALOZENIA) ----------
R_PITCH = 40/(2*math.pi)      # 20T GT2
PLD, TOOTH, BELT_T, BELT_W = 0.254, 0.75, 1.38, 9.0
MOT, MOT_CH = 42.3, 4.0       # NEMA17: bok, faza naroza
LENS = (40.0, 48.0)
PLATE = 5.0                   # plyta mocowania miedzy kolem a silnikiem
GAP_P = 0.8                   # luz kolo-plyta
PUL_HALF, PUL_HUB = 6.5, 7.0  # pol wysokosci czesci z kolnierzami, piasta (po stronie wolnego konca walu)
SHAFT = 24.0
CLR = 1.0                     # min. luz
TENSION = 8.0                 # przesuw napinania
# ---------- ODCZYT Z MODELU ----------
N={r['name']:r for r in R}
S={}
def sh(n):
    if n not in S: S[n]=shp(N[n])
    return S[n]
def axis(n):      # os i srodek rowka: najszerszy walec rowka
    c={}
    for f in sh(n).Faces:
        if type(f.Surface).__name__=='Cylinder' and abs(f.Surface.Axis.z)>.999:
            p=f.Surface.Center; b=f.BoundBox; c.setdefault(round(2*f.Surface.Radius,1),[]).append((p.x,p.y,b.ZMin,b.ZMax))
    return c
def ax(n,d):
    q=axis(n)[d]; return q[0][0],q[0][1],(min(a[2] for a in q)+max(a[3] for a in q))/2
GLB,GLT=ax('Body186',13.0),ax('Body189',14.0)   # gantry lewy: lozyska (dol), T20 (gora)
GRB,GRT=ax('Body183',13.0),ax('Body188',14.0)   # gantry prawy: lozyska (gora), T20 (dol)
ZL,ZU=(GLB[2]+GRT[2])/2,(GRB[2]+GLT[2])/2
R_B=6.5+BELT_T-TOOTH-PLD                         # promien podzialowy na gladkim lozysku (grzbiet paska)
CUR={'RL':ax('Body190',14.0),'FR':ax('Body194',14.0),'t022':ax('Body191',14.0),'RR':ax('Body127',14.0),'FL':ax('Body193',14.0),'t023':ax('Body192',14.0)}
# osie X idealne: odcinki kolo-gantry rownolegle do Y
XI={'RL':GLB[0]-R_B-R_PITCH,'FR':GRT[0],'RR':GRB[0]+R_B+R_PITCH,'FL':GLT[0]}
post_f=N['Body004']['bbox'][4]; post_r=N['Body']['bbox'][1]
Y_REAR_MAX=post_r-CLR-MOT/2; Y_REAR=Y_REAR_MAX-TENSION
Y_FL=post_f+CLR+MOT/2
Y_T23=post_f+CLR+9.0                 # t023 tuz za slupkiem (kolnierz fi18)
Y_FR=Y_T23+9.0+CLR+MOT/2             # silnik FR za rolka t023
X_T23=XI['FR']+MOT/2+CLR+PLD+TOOTH-R_PITCH+0.45   # omija silnik FR
POS={'RL':(XI['RL'],Y_REAR),'FR':(XI['FR'],Y_FR),'RR':(XI['RR'],Y_REAR),'FL':(XI['FL'],Y_FL),'t022':(XI['RL'],Y_FR),'t023':(X_T23,Y_T23)}
ZC={'RL':ZL,'FR':ZL,'t022':ZL,'RR':ZU,'FL':ZU,'t023':ZU}
# ---------- BRYLY ----------
def box(x0,y0,z0,x1,y1,z1): return Part.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
def sq(x,y,z0,z1):
    h=MOT/2; c=MOT_CH; p=[(-h+c,-h),(h-c,-h),(h,-h+c),(h,h-c),(h-c,h),(-h+c,h),(-h,h-c),(-h,-h+c)]
    w=Part.makePolygon([V(x+a,y+b,z0) for a,b in p+p[:1]]); return Part.Face(w).extrude(V(0,0,z1-z0))
def motor(k,ori,L,pos,plate=PLATE):
    x,y=pos[k]; z=ZC[k]; s=1 if ori=='nad' else -1
    pf=z+s*(PUL_HALF+GAP_P); mf=pf+s*plate; e=mf+s*L; t=mf-s*SHAFT
    srt=lambda a,b:(min(a,b),max(a,b))
    return {'silnik':sq(x,y,*srt(mf,e)),'plyta':sq(x,y,*srt(pf,mf)),'wal':Part.makeCylinder(2.5,SHAFT,V(x,y,min(mf,t))),
      'kolo':Part.makeCylinder(8,2*PUL_HALF,V(x,y,z-PUL_HALF)).fuse(Part.makeCylinder(8,PUL_HUB,V(x,y,z-PUL_HALF-PUL_HUB if s>0 else z+PUL_HALF)))},(mf,e)
def run(p,q,side,z):   # odcinek paska: side = strona zebow (+1 lewa wzgledem p->q)
    a,b=V(p[0],p[1],0),V(q[0],q[1],0); u=(b-a).normalize(); n=V(-u.y,u.x,0)*side
    i=PLD+TOOTH; o=BELT_T-i; pts=[a+n*i,b+n*i,b-n*o,a-n*o]; pts=[V(t.x,t.y,z-BELT_W/2) for t in pts]
    return Part.Face(Part.makePolygon(pts+pts[:1])).extrude(V(0,0,BELT_W))
def belts(P):
    r=R_PITCH; yg=GLB[1]
    return {'dol: zewn. lewy':run((P['RL'][0]-r,P['RL'][1]),(P['t022'][0]-r,P['t022'][1]),1,ZL),
     'dol: przod X':run((P['t022'][0],P['t022'][1]-r),(P['FR'][0],P['FR'][1]-r),1,ZL),
     'dol: FR-gantry':run((P['FR'][0]+r,P['FR'][1]),(GRT[0]+r,GRT[1]),1,ZL),
     'dol: RL-gantry':run((P['RL'][0]+r,P['RL'][1]),(GLB[0]-R_B,GLB[1]),-1,ZL),
     'gora: zewn. prawy':run((P['RR'][0]+r,P['RR'][1]),(P['t023'][0]+r,P['t023'][1]),-1,ZU),
     'gora: przod X':run((P['FL'][0],P['FL'][1]-r),(P['t023'][0],P['t023'][1]-r),1,ZU),
     'gora: FL-gantry':run((P['FL'][0]-r,P['FL'][1]),(GLT[0]-r,GLT[1]),-1,ZU),
     'gora: RR-gantry':run((P['RR'][0]-r,P['RR'][1]),(GRB[0]+R_B,GRB[1]),1,ZU)}
LOOP={'RL':'dol','FR':'dol','RR':'gora','FL':'gora'}
FRAME={r['label']+' '+r['name']:sh(r['name']) for r in R if 'Profiles500' in r['parents']}
RAIL={'szyna L':sh('Part__Feature787'),'szyna P':sh('Part__Feature822')}
CAR=[r for r in R if r['parents'][-1:] in(['MGN01_2'],['MGN01_003']) and r['size'][1]<100]
HAND={'uchwyt L':sh('Body180'),'uchwyt P':sh('Body181')}
GROL={N[n]['label']+' gantry':sh(n) for n in('Body183','Body186','Body188','Body189')}
HEAD={r['label'][:22]+' '+r['name']:box(*r['bbox']) for r in R if 'Toolhead' in r['parents']}; HEAD['uchwyt glowicy']=sh('Body182')
def hit(a,b,tol=0.5):
    p,q=a.BoundBox,b.BoundBox
    if not p.intersect(q): return 0
    v=a.common(b).Volume; return v if v>tol else 0
def mv(s,dx=0,dy=0): t=s.copy(); t.translate(V(dx,dy,0)); return t
def first(movers,obs,ax_,sgn,limit):   # droga do pierwszego styku; pudelka, potem bryly co 0.5 mm
    best=(limit,'koniec szyny / zakres')
    for mn,m in movers.items():
        a=m.BoundBox; A=[a.XMin,a.YMin,a.ZMin,a.XMax,a.YMax,a.ZMax]
        for on,o in obs.items():
            b=o.BoundBox; B=[b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax]
            if any(A[i]>=B[i+3]-1e-3 or B[i]>=A[i+3]-1e-3 for i in range(3) if i!=ax_): continue
            d=B[ax_]-A[ax_+3] if sgn>0 else A[ax_]-B[ax_+3]
            if d<-1: d=0 if hit(m,o) else 0
            far=(B[ax_+3]-A[ax_]) if sgn>0 else (A[ax_+3]-B[ax_])
            if far<=0: continue
            d=max(d,0)
            while d<min(best[0],far):
                t=mv(m,*( (sgn*(d+.25),0) if ax_==0 else (0,sgn*(d+.25)) ))
                if hit(t,o,0.05): break
                d+=.5
            else: continue
            if d<best[0]: best=(d,mn+' x '+on)
    return best
out=[]
def P(*a):
    s=' '.join(str(x) for x in a); out.append(s); print('>>',s)
f1=lambda t:'(%.2f, %.2f)'%(t[0],t[1])
