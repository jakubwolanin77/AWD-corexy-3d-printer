# Etap 8: czy stol zostaje na kulach. Ruch bramy -> kolysanie ramy -> sily na 6 stykach kula-kolek. .venv-cad/Scripts/python.exe dc_docisk.py
import numpy as np,math
g=9.81; bed=2.43; P=np.array([(114.2,-426.5),(395.9,-426.5),(254.15,-146.5)]); C=np.array((254.9,-286.5)); SP=np.array([(114.2,-408.5),(395.9,-408.5),(272.15,-146.5)])
CEN=P.mean(0)
def seat(W,h,a,ang,N,Fm=1.8,mu=0):
    cols=[]
    for p in P:
        d=(CEN-p)/np.linalg.norm(CEN-p); n=np.array([-d[1],d[0]])
        for s in(-1,1): f=np.array([-s*n[0],-s*n[1],1.])/math.sqrt(2); cols.append(np.r_[f,np.cross(np.r_[p,0.],f)])
    b=np.zeros(6)
    for w,hh in zip(W,h): F=np.array([w*a*math.cos(ang),w*a*math.sin(ang),-w*g]); b-=np.r_[F,np.cross(np.r_[C,hh],F)]
    for p,q in zip(P,SP): 
        for pt,f in((p,Fm),(q,N)): F=np.array([0,0,-f]); b-=np.r_[F,np.cross(np.r_[pt,0.],F)]
    return np.linalg.solve(np.array(cols).T,b)
TH=np.linspace(0,2*math.pi,36,endpoint=False)
def alim(W,h,N):
    lo,hi=0,200.
    for _ in range(40): m=(lo+hi)/2; lo,hi=(m,hi) if min(seat(W,h,m,t,N).min() for t in TH)>=0 else (lo,m)
    return lo
LO=(('pusty',(bed,),(35.,)),('+0,5 kg, srodek 60 mm nad stolem',(bed,.5),(35.,95.)),('+1 kg, 100 mm',(bed,1.),(35.,135.)),('+2 kg, 150 mm',(bed,2.),(35.,185.)),('+5 kg, 175 mm',(bed,5.),(35.,210.)))
print('== 1. przyspieszenie stolu [m/s2], przy ktorym znika pierwszy styk; docisk sprezyny na punkt 0/20/40/60 N')
for nm,W,h in LO: print('  %-34s'%nm,' / '.join('%.1f'%alim(W,h,N) for N in(0,20,40,60)))
print('== 2. przyspieszenie ramy na wysokosci stolu; F=m a bramy, rama = 1 stopien swobody')
def sway(F,f,z,M,ta,tl,n,phi=.8):   # n przejazdow: rozpedzanie ta, jazda tl, hamowanie ta
    dt=1e-4; T=n*(2*ta+tl)+.15; w=2*math.pi*f; x=v=0; pk=0; per=2*ta+tl
    for i in range(int(T/dt)):
        t=i*dt; k=int(t/per); u=t-k*per; s=(1 if k%2==0 else -1) if k<n else 0
        q=F*s*(1 if u<ta else -1 if u>ta+tl else 0); acc=-q/M-2*z*w*v-w*w*x; v+=acc*dt; x+=v*dt; pk=max(pk,abs(acc))
    return pk*phi
print('  masa sprowadzona do gory ramy 5,5 kg (szacunek: 4 silniki z mocowaniami 1,5; gorne profile 1,7; slupki 1/3; stol z osia Z 3,3 x 0,8^2), tlumienie 4 %')
def worst(F,a,f):      # najgorsze krotkie zygzaki: predkosc 60-300 mm/s, dowolna dlugosc
    b=0
    for v in(60,100,150,200,300):
        ta=v/a
        for per in(1/(2*f),1/(2*f)*.95,1/(2*f)*1.05,3/(2*f)):
            if per>=2*ta: b=max(b,sway(F,f,.04,5.5,ta,per-2*ta,25))
    return b
for mg in(1.05,2.5):
    for a in(8000,15000,24000):
        F=mg*a/1000; print('  brama %.2f kg, %5d: F %.0f N | '%(mg,a,F)+' | '.join('%d Hz: pojedynczy ruch %.1f, najgorsze zygzaki %.1f'%(f,max(sway(F,f,.04,5.5,v/a,.1,1) for v in(100,200,300)),worst(F,a,f)) for f in(20,50)))
print('== 3. sprezyna 1,2 x fi10 x 25, 6 zwojow czynnych'); G=79300.; d,D,n,L0=1.2,8.8,6,25.; k=G*d**4/(8*D**3*n)
for L in(18,17,15,13): F=k*(L0-L); print('  dlugosc %.0f mm: %.0f N, naprezenie %.0f MPa'%(L,F,8*F*D/math.pi/d**3*1.2))
print('  k %.2f N/mm, zblokowana %.1f mm; Z-tilt +-3 mm na 280 mm: zmiana dlugosci %.2f mm = %.1f N, wychylenie szpilki na 40 mm %.2f mm'%(k,(n+2)*d,18*3/280,k*18*3/280,40*3/280))
print('  ugiecie profilu od docisku 40 N na ramieniu 18 mm: %.4f mm; rozszerzalnosc 170 mm x 80 K: %.2f mm'%(40*18*280**2/(9*math.sqrt(3)*69000*6531),23e-6*80*170))
