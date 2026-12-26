# Etap 6 B: sily dynamiczne XY, rachunek reczny. .venv-cad/Scripts/python.exe dc_xy.py
import math
r=40/2/math.pi; EA=12.1e3; k_el=[(395,'przod'),(205,'tyl')]; kY=98.; T0=32.
print('== sily i pasek (k napedu 98 N/mm z 74,4 Hz)')
for m in(1.0,2.5):
    for a in(3000,6000,10000,20000):
        F=m*a/1000; dT=F/4; Mm=F/4*r/1000; print('  gantry %.1f kg, %5d mm/s2: sila %5.1f N, zmiana naciagu +-%.1f N (najluzniejszy odcinek %.0f N), opoznienie napedu %.3f mm, moment na silnik %.3f Nm = %.0f%% z 0,325'%(m,a,F,dT,T0-dT,F/kY,Mm,Mm/.325*100))
for a in(3000,6000,10000,20000): F=.45*a/1000; print('  glowica 0,45 kg w X, %5d: %.1f N, opoznienie %.3f mm'%(a,F,F/kY))
print('== lozyska i waly (naciag 32 N, z dynamika 38 N)')
for n,k in(('RL/RR: dwa odcinki w jedna strone',2.),('FL/FR, t022, t023: dwa odcinki pod katem 90',math.sqrt(2))):
    for T in(32,38): F=k*T; M=F*16; s=M/(math.pi*5**3/32); d=F*16**3/3/2.05e5/(math.pi*5**4/64); R=F*(35+16)/35; L10=(1100/R)**3*1e6/(500/40*3600); print('  %-44s T=%d N: sila %.0f N, wal fi5: %.0f MPa, ugiecie %.4f mm, lozysko %.0f N, trwalosc L10 przy 500 mm/s %.0f h'%(n,T,F,s,d,R,L10))
print('== sanie: tarcie kontra pasek'); Fp=2*(32+7)
for nm,N in(('swiezo dokrecone 500 N/srube',500),('po pelzaniu ASA 150 N/srube',150)): print('  %s: 4 x %d x 0,2 = %.0f N, wspolczynnik %.1f wobec %.0f N (sama sruba napinajaca M5 trzyma dodatkowo)'%(nm,N,4*N*.2,4*N*.2/Fp,Fp))
print('== wsporniki na nakretkach T: 8 srub x 500 N x 0,2 = 800 N wobec %.0f N; t023: 3 sruby = 300 N wobec %.0f N (wsp. %.1f); t022: 3 sruby, to samo'%(Fp,Fp/2*1.41,300/(Fp/2*1.41)))
I=(20**4-18**4)/12; print('== belka karbonowa 20x20x1 (z objetosci modelu), I=%.0f mm4'%I)
for E in(50e3,70e3,120e3):
    L=475.; qw=76*1.6e-6*9.81; print('  E %.0f GPa: ugiecie w pionie od glowicy 0,45 kg %.3f mm (konce podparte) / %.3f (utwierdzone); ciezar wlasny %.4f; w Y przy 6000 mm/s2 %.3f, przy 20000 %.3f mm; wlasna %.0f Hz (podparte)'%(E/1e3,4.41*L**3/48/E/I,4.41*L**3/192/E/I,5*qw*L**4/384/E/I,2.7*L**3/48/E/I,9*L**3/48/E/I,math.sqrt(48*E*I/L**3*1000/(.45+.49*.06))/2/math.pi))
print('  naprezenie od momentu przy 20000 mm/s2: %.1f MPa'%(9*475/4*10/I))
print('== wozki MGN15H osi Y: ciezar polowy gantry 12 N + moment od glowicy przy krawedzi, 0,45 kg*20 m/s2*40 mm = %.2f Nm; dopuszczalne statycznie ok. 58 Nm (katalog, z pamieci)'%(9*.04))
