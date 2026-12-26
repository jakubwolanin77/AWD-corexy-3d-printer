# Etap 6 D: limity przyspieszen dla input shapera. Wzory ksztaltek z Klippera (shaper_defs.py), wygladzanie jak w shaper_calibrate.py (cel 0,12 mm). python dc_shaper.py <folder z shaper_defs.py>
import sys,math; sys.path[:0]=[sys.argv[1],sys.argv[1]+"/stub"]; import shaper_defs as D
def smooth(sh,a,scv):
    A,T=sh; i=1/sum(A); ts=sum(x*y for x,y in zip(A,T))*i; h=a/2; p=q=0
    for x,t in zip(A,T):
        if t>=ts: p+=x*(scv+h*(t-ts))*(t-ts)
        q+=x*h*(t-ts)**2
    return max(p*i*math.sqrt(2),q*i)
def amax(sh,scv,lim):
    lo,hi=0,2e5
    if smooth(sh,0,scv)>lim: return 0
    for _ in range(60):
        m=(lo+hi)/2; lo,hi=(m,hi) if smooth(sh,m,scv)<=lim else (lo,m)
    return lo
def resid(sh,f,z=.1):      # pozostale drganie przy czestotliwosci f
    A,T=sh; w=2*math.pi*f; wd=w*math.sqrt(1-z*z); s=sum(a*math.exp(-z*w*(T[-1]-t))*math.sin(wd*t) for a,t in zip(A,T)); c=sum(a*math.exp(-z*w*(T[-1]-t))*math.cos(wd*t) for a,t in zip(A,T)); return math.hypot(s,c)/sum(A)
S={s.name:s for s in D.INPUT_SHAPERS}
print('ksztaltka przy f: najwieksze przyspieszenie [mm/s2] przy wygladzaniu 0,12 mm; w nawiasie scv 8; dalej pozostale drganie, gdy rezonans uciekl o +-10 %')
for ax,fs in(('Y rama bez usztywnien',(20.,24.)),('Y po usztywnieniu (przewidywane)',(45.,50.,55.)),('X i pomiar z cfg',(67.4,74.4,79.2))):
    for f in fs:
        print(ax,f,'Hz')
        for n in('zv','mzv','ei','2hump_ei','3hump_ei'):
            sh=S[n].init_func(f,.1); print('   %-8s %6.0f (%6.0f) | wygladzanie przy 5000: %.3f, 10000: %.3f mm | drganie %3.0f%% / %3.0f%%'%(n,amax(sh,5,.12),amax(sh,8,.12),smooth(sh,5000,5),smooth(sh,10000,5),100*resid(sh,f*.9),100*resid(sh,f*1.1)))
print('bez shapera: amplituda drgania ok. a/(2 pi f)^2 [mm]')
for f in(20,24,50,74.4): print('  %.1f Hz: '%f+', '.join('%d: %.3f'%(a,a/(2*math.pi*f)**2) for a in(500,1000,3000,5000,10000)),'| a dla 0,05 mm: %.0f'%(.05*(2*math.pi*f)**2))
print('narozniki: czas dojscia 0->v i droga'); 
for v,a in((300,5000),(500,5000),(500,10000)): print('  %d mm/s przy %d: droga %.0f mm rozpedzania'%(v,a,v*v/2/a))
print('przeplyw = szer x warstwa x predkosc:'); 
for q in(20,24,30): print('  %d mm3/s, sciezka 0,45x0,2: %.0f mm/s; 0,6x0,3: %.0f mm/s'%(q,q/.09,q/.18))
print('kontrola z wykresami z pracy (rys. 97 i 98, s. 111-112): limit z pracy / moj rachunek dla scv 5 i 8')
for n,f,a in(('zv',75.4,22200),('mzv',74.4,16300),('ei',96.6,17000),('2hump_ei',117.8,14700),('mzv',47.6,6700),('ei',61.8,7000),('2hump_ei',79.4,6700),('3hump_ei',94.4,6000)): sh=S[n].init_func(f,.1); print('   %-8s %5.1f Hz: %5d / %5.0f / %5.0f'%(n,f,a,amax(sh,5,.12),amax(sh,8,.12)))
