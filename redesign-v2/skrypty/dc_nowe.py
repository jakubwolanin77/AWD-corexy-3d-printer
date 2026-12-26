# Etap 6, aktualizacja: limity shapera 55000 (X) / 24000 (Y) podane przez Jakuba. python dc_nowe.py
import math
R=40/2/math.pi/1000; J=8.2e-6+1e-6; T0=.325       # wirnik 82 g cm2 (karta 17HS19-2004S1) + kolo ok. 10 g cm2 (szacunek); moment przy 1,1 A
ref={'zv':(75.4,22200),'mzv':(74.4,16300),'ei':(96.6,17000),'2hump_ei':(79.4,6700)}
print('== czestotliwosc filtra i sztywnosc; k=m(2 pi f)^2')
for ax,A,ms in(('X',55000,(.45,)),('Y',24000,(1.,1.5,2.5))):
    for n,(f0,a0) in ref.items():
        f=f0*math.sqrt(A/a0); print('  %s %-8s %.0f Hz'%(ax,n,f),' '.join('m=%.2f: %.0f N/mm;'%(m,m*(2*math.pi*f)**2/1000) for m in ms),'(powyzej 150 Hz Klipper nie proponuje)' if f>150 else '')
print('  masa Y z ilorazu (ten sam filtr, ta sama sztywnosc): %.2f kg; ze starych 74,4/47,6 Hz: %.2f kg'%(.45*55/24,.45*(74.4/47.6)**2))
for EA in(12.1,25.4): k=98*EA/12.1; f=math.sqrt(k*1000/.45)/2/math.pi; print('  pasek EA %.1f kN: k %.0f N/mm, X %.0f Hz, MZV %.0f, ZV %.0f mm/s2'%(EA,k,f,16300*(f/74.4)**2,22200*(f/75.4)**2))
print('== obciazenia w Y; T0 32 N')
for m in(1.,2.5):
    for a in(10,15,20,24):
        F=m*a; dT=F/4; Mb=F/4*R; Mr=J*a/R; Md=(.45+m)*a/4/math.sqrt(2)*R+J*a*math.sqrt(2)/R; M=max(Mb+Mr,Md)
        print('  m %.1f a %2d000: F %4.1f N | dT %.1f (nierowny podzial %.1f), luzny odcinek %.0f (%.0f) N | moment %.3f Nm = %.0f%% | wal tyl %.0f N, przod %.0f N | t022 %.3f mm %.1f MPa, FR %.3f mm %.1f MPa | sanie %.0f N, wsp. %.1f / %.1f | opoznienie %.2f mm (98) %.2f (250 N/mm)'%(m,a,F,dT,2*dT,32-dT,32-2*dT,M,M/T0*100,2*(32+dT),1.414*(32+dT),.130*(32+dT)/40,5.4*(32+dT)/40,.110*(32+dT)/40,3.8*(32+dT)/40,2*(32+dT),400/2/(32+dT),120/2/(32+dT),F/98,F/250))
print('== naciag z czestotliwosci, odcinek 507 mm')
for f in(45,50,55,60):
    for mu in(.015,.0102):
        T=4*mu*.507**2*f*f; o=[]
        for n,c in(('tyl',2),('przod',1.414)):
            F=c*T; o.append('%s %.0f N, %.0f MPa, L10 %.0f h'%(n,F,F*16/(math.pi*125/32),(1100/(F*51/35))**3*1e6/45000))
        print('  %d Hz, %.4f kg/m: %.0f N | '%(f,mu,T)+' | '.join(o)+' | t022 %.2f mm %.1f MPa, FR %.2f mm %.1f MPa'%(.130*T/40,5.4*T/40,.110*T/40,3.8*T/40))
print('== uderzenie w zderzak (k 200 N/mm przyjete), m + wirniki 0,8 kg')
for v in(.05,.3,.5): print('  %.0f mm/s:'%(v*1000),' '.join('m %.1f: %.0f N, %.2f J;'%(m,v*math.sqrt((m+.8)*2e5),.5*(m+.8)*v*v) for m in(1.,2.5)))
print('  silniki dociskajace gantry do zderzaka: %.0f N'%(4*T0/R))
print('== zysk czasu: odcinek 40 mm przy 267 mm/s'); print('  ',', '.join('%d: %.3f s'%(a,40/267+267/a) for a in(5000,8000,10000,15000,24000)))
