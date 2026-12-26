# Etap 4: osiagi napedu. .venv-cad/Scripts/python.exe osiagi.py
import numpy as np,math,json,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
r=40/(2*math.pi)/1000; Th,Ir,L,Rw=0.59,2.0,3e-3,1.6; Kt=Th/(math.sqrt(2)*Ir); Nr=50      # silnik: praca inz.; 2 A przyjete jako wartosc skuteczna
def T(v,Irms,U):     # najwiekszy moment przy predkosci paska v [m/s]: ograniczenie pradu i napiecia, kat obciazenia dowolny
    w=v/r; we=Nr*w; I=Irms*math.sqrt(2); a=np.linspace(0,math.pi/2,400); best=0
    for k in np.linspace(.02,1,120):
        iq=I*k*np.cos(a); id_=-I*k*np.sin(a); vd=Rw*id_-we*L*iq; vq=Rw*iq+we*L*id_+Kt*w; ok=vd**2+vq**2<=U*U
        if ok.any(): best=max(best,Kt*iq[ok].max())
    return best
MX=.45; MYs=(1.2,2.0,2.5)
print('Kt %.3f Nm/A, moment przy 1.1 A %.3f Nm'%(Kt,Kt*1.1*math.sqrt(2)))
print('v[mm/s]  T48@0.8 T48@1.1 T24@1.1 | sila 4 silniki 1.1A [N] | a_max X/Y teoret. i z zapasem 50%, masa 1.2 / 2.0 / 2.5 kg')
for v in(100,200,300,500,700,1000,1500):
    t8,t1,t24=T(v/1e3,.8,46),T(v/1e3,1.1,46),T(v/1e3,1.1,23); F=4*t1/r; print('%5d   %.3f  %.3f  %.3f | %5.0f | '%(v,t8,t1,t24,F)+' / '.join('%.0f'%(F*.5/m) for m in MYs)+' m/s2; przekatna(2 siln.) 2.5 kg %.0f'%(2*math.sqrt(2)*T(v*math.sqrt(2)/1e3,1.1,46)/r*.5/2.5))
fig,x=plt.subplots(1,2,figsize=(14,5.2),dpi=110); vs=np.linspace(20,2500,80)
for I,U,c,l in((1.1,46,'#2166ac','48 V, 1,1 A'),(.8,46,'#67a9cf','48 V, 0,8 A'),(1.1,23,'#d95f02','24 V, 1,1 A')): x[0].plot(vs,[T(v/1e3,I,U) for v in vs],c=c,lw=2,label=l)
x[0].axvspan(0,500,color='#dfe8df'); x[0].text(250,.015,'max_velocity 500',ha='center'); x[0].set_xlabel('prędkość paska [mm/s]'); x[0].set_ylabel('moment silnika [Nm], górna granica'); x[0].set_ylim(0); x[0].legend(); x[0].set_title('Moment silnika a prędkość (obliczone)')
# paski: kalibracja na pomiarach z pracy
km=(Kt*1.1*math.sqrt(2)*Nr)/r**2          # sztywnosc magnetyczna silnika [N/m]
XF={'A':((-5.9,-41.1),(498.9,-455.9)),'B':((512.0,-41.1),(7.5,-477.0))}; yg=-255
def kbelt(EA,x,dy):     # sztywnosc w kierunku ruchu, oba paski; x,dy polozenie glowicy
    k=0
    for (a,b) in XF.values():
        for m in(a,b): l=(abs(m[1]-(yg+dy))+abs(x-m[0]))/1000; k+=1/(l/EA+1/km)
    return k
kx=MX*(2*math.pi*74.4)**2; EA=np.array([e for e in np.linspace(3e3,1e5,4000)]); e0=EA[np.argmin([abs(kbelt(e,250,-20)-kx) for e in EA])]
print('sztywnosc silnika %.0f N/mm; X: k=%.0f N/mm z 74.4 Hz i 0.45 kg -> EA paska %.1f kN'%(km/1e3,kx/1e3,e0/1e3))
print('masa Y wynikajaca z 50..55 Hz przy tym samym pasku: %.2f..%.2f kg'%(kbelt(e0,250,-20)/(2*math.pi*55)**2,kbelt(e0,250,-20)/(2*math.pi*50)**2))
for nm,x_,dy in(('srodek',255,-20),('lewy przod',100,-158),('prawy przod',410,-158),('lewy tyl',100,137),('prawy tyl',410,137)):
    k=kbelt(e0,x_,dy); print('%-12s k %.0f N/mm fX %.0f Hz fY %.0f / %.0f / %.0f Hz (1.0/1.2/1.5 kg)'%(nm,k/1e3,math.sqrt(k/MX)/2/math.pi,*(math.sqrt(k/m)/2/math.pi for m in(1.0,1.2,1.5))))
print('przyspieszenie z Klippera ~ f^2: MZV wspolczynnik %.2f; Y 50 Hz MZV %.0f, 55 Hz %.0f; 2HUMP z pracy 6700 przy 79.4'%(16300/74.4**2,16300*(50/74.4)**2,16300*(55/74.4)**2))
# napiecie paska
mu=.015
for f in(45,50,55): print('praca: %d Hz przy 0.46 m -> %.1f N'%(f,mu*(2*.46*f)**2))
for nm,l in(('przod dolny (FR-t022)',507.4),('przod gorny (FL-t023)',511.5),('tyl lewy RL-gantry, gantry z przodu',250-41.1+158.4),('tyl prawy RR-gantry, gantry z przodu',250-41.1+158.4)): print('%-38s L=%.0f mm: '%(nm,l)+', '.join('%.0f Hz=%.0f N'%(math.sqrt(t/mu)/(2*l/1e3),t) for t in(25.7,31.7,38.4)))
# przeplyw
print('przeplyw: predkosc = Q/(szer*warstwa)')
for w,h in((.42,.2),(.45,.2),(.45,.25),(.5,.3)): print('%.2fx%.2f: '%(w,h)+', '.join('%d mm3/s -> %.0f mm/s'%(q,q/w/h) for q in(20,25,30,35)))
q=np.linspace(10,35,50)
for w,h,c in((.42,.2,'#2166ac'),(.45,.25,'#1b7837'),(.5,.3,'#d95f02')): x[1].plot(q,q/w/h,c=c,lw=2,label=f'ścieżka {w}×{h} mm'.replace('.',','))
x[1].axvspan(30,35,color='#f3e3d3'); x[1].axhline(500,c='#888',ls='--'); x[1].text(10.5,508,'max_velocity 500'); x[1].set_xlabel('przepływ [mm³/s]; pole: deklarowane 30–35'); x[1].set_ylabel('prędkość druku [mm/s]'); x[1].legend(); x[1].set_title('Prędkość ograniczona przepływem')
for a in x: a.grid(alpha=.3)
fig.tight_layout(); fig.savefig('raport/osiagi.png')
for a in(3000,5000,7000): print('a=%d: droga rozpedzania do 300: %.1f mm, do 500: %.1f mm; sila na 2.5 kg %.1f N'%(a,300**2/2/a,500**2/2/a,a/1e3*2.5))
