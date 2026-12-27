# Male przyrzady do pomiaru stanu obecnego (Etap 14). .venv-cad/Scripts/python.exe pomiar14.py
import warnings; warnings.filterwarnings("ignore")
import cadquery as cq,sys,json,math
sys.stdout.reconfigure(encoding='utf-8'); bad=0; MS={}
def bx(x0,y0,z0,x1,y1,z1): return cq.Workplane('XY').box(x1-x0,y1-y0,z1-z0,centered=False).translate((x0,y0,z0))
def txt(s,t,size,o,xd,n,d=.6): return s.cut(cq.Workplane(cq.Plane(origin=o,xDir=xd,normal=n)).text(t,size,-d,combine=False,kind='bold'))
def out(n,s):
    global bad
    b=s.val().BoundingBox(); ok=s.val().isValid() and len(s.solids().vals())==1 and abs(b.zmin)<1e-6; bad+=not ok
    cq.exporters.export(s,f'przyrzady/{n}.step'); cq.exporters.export(s,f'przyrzady/{n}.stl',tolerance=.02,angularTolerance=.15)
    v,f=s.val().tessellate(.05,.2); MS[n]=([q.toTuple() for q in v],f); print('OK  ' if ok else 'BLAD',n,'%.1f x %.1f x %.1f mm, %.1f g'%(b.xlen,b.ylen,b.zlen,s.val().Volume()*1.24e-3))
# 1. linijka od zera. Uklad druku: x = wysokosc (zero = spod polki = gora profilu), y = grubosc, z = szerokosc. Podzialka na scianie y=0
# scianka z podzialka stoi 20,0 mm od boku profilu: omija szyne i wozek (16 mm). Zabek 1,5 mm opiera sie o bok profilu
W=24.; s=bx(-60,0,0,70,3,W).union(bx(0,3,0,5,38,W)).union(bx(-1.5,17.8,0,0,20,W)).union(bx(5,3,0,13,11,W).cut(cq.Workplane('XY').center(13,11).circle(8).extrude(W)))
s=s.cut(bx(-.6,20,-1,.6,20.6,W+1))      # odciazenie krawedzi profilu
for m in range(-59,70):
    if m==0: continue
    l=11 if m%10==0 else 8 if m%5==0 else 5; s=s.cut(bx(m-.25,-1,-1,m+.25,.6,l))
s=s.cut(bx(-.3,-1,-1,.3,.8,W+1))
for m in range(-50,70,10): s=txt(s,('+%d'%m if m>0 else str(m)).replace('-','−'),5.2,(m,0,17.3),(0,0,-1),(0,-1,0))     # cyfry czytelne, gdy linijka stoi
out('linijka_od_zera',s.val() and s)
# 2. sprawdzian rolek: szczeliny o srednicy, plytka 3 mm wchodzi miedzy kolnierze
D=[(12.4,'12'),(13.2,'13'),(14.2,'14'),(15.2,'15'),(16.2,'16'),(18.2,'18')]; x=5.; L=sum(d for d,_ in D)+5*(len(D)+1); s=bx(0,0,0,L,34,3)
for d,t in D: c=x+d/2; s=s.cut(bx(x,20,-1,x+d,40,4)).cut(cq.Workplane('XY',origin=(c,20,-1)).circle(d/2).extrude(6)); s=txt(s,t,6.5,(c,7,3),(1,0,0),(0,0,1)); x+=d+5
out('sprawdzian_rolek',s)
# 3. sprawdzian rowka profilu: jezyki 5,0 / 5,5 / 6,0 / 6,5 mm dlugie, 5,4 szerokie, 1,6 grube wzdluz ... wchodza w szczeline 6 mm
s=bx(0,0,0,30,30,3)
for i,(l,t) in enumerate(((5.,'5,0'),(5.5,'5,5'),(6.,'6,0'),(6.5,'6,5'))):
    a=90*i; j=bx(12.3,30,0,17.7,30+l,3).rotate((15,15,0),(15,15,1),a); s=s.union(j)
for i,t in enumerate(('5,0','5,5','6,0','6,5')):
    a=math.radians(90*i); dx,dy=-math.sin(a),math.cos(a); s=txt(s,t,5.,(15+dx*10.5,15+dy*10.5,3),(math.cos(a),math.sin(a),0),(0,0,1))
out('sprawdzian_rowka',s)
# 4. szablony rozstawu srub wozkow (otwory 6,2 na leb M3)
for n,a,b,t in(('MGN15H_25x25',25,25,'25x25'),('MGN15C_25x20',25,20,'25x20'),('MGN12H_20x20',20,20,'20x20'),('MGN9H_15x16',15,16,'15x16')):
    A,B=a+13,b+13; s=bx(0,0,0,A,B+9,2.4)
    for p in(-1,1):
        for q in(-1,1): s=s.cut(cq.Workplane('XY',origin=(A/2+p*a/2,B/2+q*b/2,-1)).circle(3.1).extrude(5))
    if a>15: s=s.cut(cq.Workplane('XY',origin=(A/2,B/2,-1)).circle(4).extrude(5))
    s=txt(txt(s,n.split('_')[0],4.6,(A/2,B+4.5,2.4),(1,0,0),(0,0,1)),t,4.,(A/2,B/2+b/2 if a>15 else B/2,2.4),(1,0,0),(0,0,1)); out('wozek_'+n,s)
json.dump(MS,open('cache/pomiar14_mesh.json','w')); print('BLEDOW',bad)
