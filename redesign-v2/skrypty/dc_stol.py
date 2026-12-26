# Etap 6 A: kontrola stolu i osi Z, niezaleznie od etapu 5. .venv-cad/Scripts/python.exe dc_stol.py
import numpy as np,math,subprocess,os,re,json
g=9.81; Z='cache/dc'; CCX=r'D:\freecad\bin\ccx.exe'
R={r['name']:r for r in json.load(open('inventory_all.json',encoding='utf-8'))}; vol=lambda n:R[n]['volume']/1000
print('== 1. MASA'); M=[]
def m(n,v,src): M.append((n,v,src)); print('  %-46s %.3f kg  %s'%(n,v,src))
m('plyta alu 310x310x3',vol('Body104')*2.70e-3,'model, 2,70 g/cm3')
m('rama 2020 (300+300+260+260 mm)',sum(vol(n) for n in('Body038','Body039','Body041','Body042'))*2.70e-3,'model')
m('mata grzewcza silikonowa 300x300x1,5',.30*.30*1.5*1.3,'szacunek'); m('mata magnetyczna 310x310x1,0',.31*.31*1.0*3.7,'szacunek'); m('plyta stalowa PEI 310x310x0,5',.31*.31*.5*7.85,'szacunek')
m('narozniki, kule, magnesy, sruby, sprezyny',4*.014+3*.010+.012+.10,'model + szacunek')
bed=sum(x[1] for x in M); m('ramiona ASA, pelne',.149*2+.175,'STEP, 1,07 g/cm3'); m('3 wozki MGN15H',3*.092,'katalog'); m('3 klocki nakretek, sruby',3*.03,'szacunek'); tot=sum(x[1] for x in M)
print('  na kulach %.2f kg, na srubach Tr8 %.2f kg'%(bed,tot))
P=np.array([(114.2,-426.5),(395.9,-426.5),(254.15,-146.5)]); C=np.array((254.9,-286.5))
def share(W,p): return np.linalg.solve(np.vstack([np.ones(3),P.T]),np.array([W,W*p[0],W*p[1]]))
print('== 2. REAKCJE NA KULACH [N] LP, PP, tyl')
for w in(0,2,5): print('  wydruk %d kg na srodku: '%w,np.round(share(bed*g,C)+share(w*g,C),1))
for nm,p in(('tylny rog stolu (40 mm od krawedzi)',(140,-172)),('przedni rog',(140,-400))):
    a=share(bed*g,C); b=share(1.,p); mn=min((-a[i]/b[i] for i in range(3) if b[i]<0),default=9e9); print('  wydruk 2 kg w: %s: '%nm,np.round(a+2*g*b,1),'| przechylenie stolu dopiero przy %.1f kg'%(mn/g))
print('== 3. MAGNES fi10x5 -> kula fi10 (szczelina 1,5 mm), szacunek dipolowy')
B=lambda z,Br=1.2,L=5,Rm=5:Br/2*((z+L)/math.hypot(z+L,Rm)-z/math.hypot(z,Rm)); zc=6.5
Fm=(5e-3)**3/1e-7*B(zc)*(B(zc-.5)-B(zc+.5))/1e-3; print('  ok. %.1f N na kule'%Fm)
# polozenie na kulach: 6 stykow bez tarcia, rownowaga 6x6
def seat(W,h,a,ang):
    cen=P.mean(0); A=[];cols=[]
    for p in P:
        d=(cen-p)/np.linalg.norm(cen-p); n=np.array([-d[1],d[0]])
        for s in(-1,1): f=np.array([-s*n[0],-s*n[1],1.])/math.sqrt(2); r=np.array([p[0],p[1],0.]); cols.append(np.r_[f,np.cross(r,f)])
    A=np.array(cols).T; b=np.zeros(6)
    for w,hh in zip(W,h):
        F=np.array([w*a*math.cos(ang),w*a*math.sin(ang),-w*g]); r=np.array([C[0],C[1],hh]); b-=np.r_[F,np.cross(r,F)]
    for p in P: F=np.array([0,0,-Fm]); b-=np.r_[F,np.cross(np.array([p[0],p[1],0]),F)]
    return np.linalg.solve(A,b)
for nm,W,h in(('pusty stol',(bed,),(35.,)),('+2 kg, wys. 200 mm',(bed,2.),(35.,150.)),('+5 kg, wys. 250 mm',(bed,5.),(35.,175.))):
    lim=min(next((a for a in np.arange(.1,30,.1) if seat(W,h,a,t).min()<0),30) for t in np.linspace(0,2*math.pi,24,endpoint=False)); print('  %-22s przyspieszenie boczne ramy, przy ktorym kula odrywa sie od kolka (bez tarcia): %.1f m/s2'%(nm,lim))
print('== 4. RAMA STOLU, reczny rachunek (E 69 GPa, I 6531 mm4)')
EI=69000*6531; q=.49*g/1000
for w in(0,2,5):
    Fc=(bed-1.0+w)*g/4; print('  wydruk %d kg: tylny naroznik (wspornik 140 mm) %.4f mm; bok 280 mm pod ciezarem wlasnym %.4f mm'%(w,Fc*140**3/3/EI/1.0,5*q*280**4/384/EI))
b=(12*6531)**.25
def beams(w):      # CalculiX: rama belkowa, kule jako podpory
    X=[];key={}
    def n(p):
        k=tuple(np.round(p,2)); 
        if k not in key: X.append(k); key[k]=len(X)
        return key[k]
    x0,x1,y0,y1=114.2,394.2,-426.5,-146.5; el=[]
    for a,c in(((x0,y0),(x1,y0)),((x0,y1),(x1,y1)),((x0,y0),(x0,y1)),((x1,y0),(x1,y1))):
        t=np.linspace(0,1,29); el+=[[n(np.array(a)+(np.array(c)-np.array(a))*s) for s in t[i:i+3]] for i in range(0,28,2)]
    Fc=(bed-1.0+w)*g/4; cor=[n(p) for p in((x0,y0),(x1,y0),(x0,y1),(x1,y1))]; mid=n(((x0+x1)/2,y1))
    s='*NODE,NSET=N\n'+''.join('%d,%f,%f,0\n'%(i+1,*p) for i,p in enumerate(X))+'*ELEMENT,TYPE=B32,ELSET=E\n'+''.join('%d,%d,%d,%d\n'%(i+1,*e) for i,e in enumerate(el))
    s+='*MATERIAL,NAME=A\n*ELASTIC\n69000,.33\n*DENSITY\n%e\n*BEAM SECTION,ELSET=E,MATERIAL=A,SECTION=RECT\n%f,%f\n0,0,1\n*BOUNDARY\n%d,1,3\n%d,2,3\n%d,3,3\n%d,1,1\n*STEP\n*STATIC\n*DLOAD\nE,GRAV,9810.,0,0,-1\n*CLOAD\n'%(.49e-6/b/b,b,b,cor[0],cor[1],mid,mid)+''.join('%d,3,%f\n'%(c,-Fc) for c in cor)+'*NODE PRINT,NSET=N\nU\n*END STEP\n'
    open(Z+'/stol.inp','w').write(s); subprocess.run([CCX,'-i','stol'],cwd=Z,capture_output=True); u=[l.split() for l in open(Z+'/stol.dat') if len(l.split())==4]; U={int(a[0]):float(a[3]) for a in u}; return U[cor[2]],U[cor[3]],min(U.values())
for w in(0,2,5): print('  CalculiX B32, wydruk %d kg: tylne narozniki %.4f / %.4f mm, najwiecej %.4f mm'%(w,*beams(w)))
print('== 5. PLYTA 310x310x3 na 4 srubach (rozstaw 240)')
def plate(t,qv,sup,area=None):   # S8R; qv [N/mm2] na calej plycie, area=(bok,q)
    n=31; h=310/n; idx={}; X=[]
    def nd(i,j):
        if (i,j) not in idx: X.append((i*h/2,j*h/2)); idx[(i,j)]=len(X)
        return idx[(i,j)]
    el=[[nd(2*i,2*j),nd(2*i+2,2*j),nd(2*i+2,2*j+2),nd(2*i,2*j+2),nd(2*i+1,2*j),nd(2*i+2,2*j+1),nd(2*i+1,2*j+2),nd(2*i,2*j+1)] for i in range(n) for j in range(n)]
    near=lambda p:int(np.argmin([(x-p[0])**2+(y-p[1])**2 for x,y in X]))+1; S=[near(p) for p in sup]
    s='*NODE,NSET=N\n'+''.join('%d,%f,%f,0\n'%(i+1,*p) for i,p in enumerate(X))+'*ELEMENT,TYPE=S8R,ELSET=E\n'+''.join(','.join(map(str,[i+1]+e))+'\n' for i,e in enumerate(el))
    s+='*MATERIAL,NAME=A\n*ELASTIC\n69000,.33\n*SHELL SECTION,ELSET=E,MATERIAL=A\n%f\n*BOUNDARY\n'%t+'%d,1,3\n%d,2,3\n'%(S[0],S[1])+''.join('%d,3,3\n'%k for k in S[2:])+'%d,6,6\n'%S[0]+'*STEP\n*STATIC\n*DLOAD\n'
    for k,e in enumerate(el):
        cx,cy=(np.mean([X[i-1] for i in e],0)); p=qv+(area[1] if area and abs(cx-155)<area[0]/2 and abs(cy-155)<area[0]/2 else 0); s+='%d,P,%e\n'%(k+1,-p)
    s+='*NODE PRINT,NSET=N\nU\n*END STEP\n'; open(Z+'/plyta.inp','w').write(s); subprocess.run([CCX,'-i','plyta'],cwd=Z,capture_output=True)
    U={int(a[0]):float(a[3]) for a in(l.split() for l in open(Z+'/plyta.dat')) if len(a)==4}; v=[U[i+1] for i in range(len(X))]; return max(v)-min(v),U[near((155,155))]
c4=[(35,35),(275,35),(35,275),(275,275)]; mp=M[0][1]+M[2][1]+M[3][1]+M[4][1]
for t in(3,5,8):
    dm=mp+(t-3)*.31*.31*2.7; q0=dm*g/310**2; D=69000*t**3/12/(1-.33**2)
    for nm,S in(('4 punkty',c4),('4 + srodek',c4+[(155,155)])):
        o=[plate(t,q0,S)]+[plate(t,q0,S,(200,w*g/200**2)) for w in(2,5)]; print('  t=%d mm, %-11s ciezar wlasny: rozrzut %.3f mm; z wydrukiem 2 kg %.3f, 5 kg %.3f (dolozone przez 5 kg %.3f)'%(t,nm,o[0][0],o[1][0],o[2][0],abs(o[2][1]-o[0][1]) if nm=='4 punkty' else o[2][0]-o[0][0]))
    print('     wzor na plyte podparta w rogach 240x240: %.3f mm (tylko ciezar wlasny, bez wystajacych brzegow)'%(.0256*q0*240**4/D))
print('== 6. SRUBY Tr8x8 i silniki Z')
for w in(0,2,5):
    F=share(bed*g,C)+share(w*g,C)+np.array([.149,.149,.175])*g+(.092+.03)*g; r=3.5e-3; lam=math.atan(8/(math.pi*7)); 
    up=lambda mu:F.max()*r*math.tan(lam+math.atan(mu/math.cos(math.radians(15)))); dn=lambda mu:F.max()*r*math.tan(lam-math.atan(mu/math.cos(math.radians(15))))
    print('  wydruk %d kg: sily na sruby %s N; moment podnoszenia %.3f..%.3f Nm; moment, ktorym stol obraca silnik bez pradu %.3f..%.3f Nm'%(w,np.round(F,1),up(.1),up(.2),dn(.2),dn(.1)))
I=math.pi*5.5**4/64; print('  wyboczenie (rdzen 5,5, dlugosc 285, przeguby): %.0f N; ugiecie sruby od 5 N w bok w srodku %.3f mm'%(math.pi**2*2.05e5*I/285**2,5*285**3/48/2.05e5/I))
print('  sztywnosc osiowa sruby 300 mm: %.0f N/mm'%(2.05e5*math.pi*5.5**2/4/300))
print('== 7. WOZKI Z: moment'); 
for nm,F,ex,ey in(('przod',share((bed+5)*g,C)[0],114.2-26.2,abs(-426.5+510)),('tyl',share((bed+5)*g,C)[2],254.15-225.2,146.5-46)):
    # sruba przejmuje pion; moment = sila x odleglosc kula-nakretka
    d=(math.hypot(114.2-74.1,10.4) if nm=='przod' else math.hypot(6,33.5)); print('  %s: sila %.1f N, ramie kula-nakretka %.1f mm, moment na wozku %.2f Nm (gdyby nakretka nie niosla: %.2f Nm)'%(nm,F,d,F*d/1000,F*math.hypot(ex,ey)/1000))
