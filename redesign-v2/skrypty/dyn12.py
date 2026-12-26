# Etap 12: dynamika finalnego modelu: elektronika, plaskowniki w rzeczywistych punktach, nozki M5 + guma. .venv-cad/Scripts/python.exe dyn12.py
from zastrzaly import *
import numpy as np,math
TYL=1; MG=1.05; ZL=30.; KM=12*2e5*(math.pi*4.13**4/64)/20**3     # wystajace 20 mm sruby M5 miedzy nozka gorna i dolna
ser=lambda a,b:1/(1/a+1/b); print('sruba M5 nozki, bocznie: %.0f N/mm; z guma 700: %.0f'%(KM,ser(KM,700)))
KB=(ser(KM,700),ser(KM,700),18000.)
def br(A): return [p for x,zp in((0.,448.),(510.1,405.)) for p in(((x,0.,ZL),(x,-510.1,zp),A),((x,-510.1,ZL),(x,0.,448.),A))]+TYL*[((0.,0.,ZL),(510.1,0.,448.),A)] if A else []
def stan(A,kb=KB,mg=MG,el=True,p=0.,kt=2e6):
    SY.clear();SX.clear();EZ.clear()
    if A: EZ.update({30.,405.,448.})
    ms=mass(zY,mg)+(EXTRA+[((367,0,300),.45),((110,0,340),.35)] if el else [])+([((x,-255.,zY),p/2) for x in(0.,510.1)] if 0 else [])+([((x,y,235.),p*q) for x,y,q in((0,-510.1,.33),(510.1,-510.1,.33))]+[((225.2,0,250.),p*.34)] if p else [])
    kw=dict(zY=zY,kt=kt,masses=ms,brace=br(A),base='x',kb=kb); f=lat(**kw)
    X_,K,M,fr,e=build(**kw); r=[]
    for d in(0,1):
        F=np.zeros(len(K)); Q=[int(np.argmin(np.linalg.norm(X_-np.array((x,-255.05,471.5)),axis=1))) for x in(0.,510.1)]
        for q in Q: F[6*q+d]+=.5
        u=np.zeros(len(K)); u[fr]=np.linalg.solve(K[np.ix_(fr,fr)],F[fr]); r.append(1/np.mean([u[6*q+d] for q in Q]))
    return f,r,ms
def druk(n,v): f,r,_=v; print('%-46s X %.1f Y %.1f Hz | sztywnosc na wys. gantry X %.0f Y %.0f N/mm | ugiecie od 1.05 kg przy 8000: X %.3f Y %.3f mm; 15000: X %.3f Y %.3f'%(n,*f,*r,*(MG*8/q for q in r),*(MG*15/q for q in r)))
if __name__=='__main__':
    druk('bez plaskownikow',stan(0)); TYL=0; druk('4 plaskowniki na bokach',stan(60)); TYL=1; druk('FINAL 4 boki + 1 tyl + guma',stan(60)); druk('FINAL z wydrukiem 2 kg',stan(60,p=2.)); druk('FINAL katowniki slabsze 0,5 kNm/rad',stan(60,kt=5e5)); druk('FINAL katowniki sztywniejsze 5 kNm/rad',stan(60,kt=5e6)); druk('FINAL TPU 5 mm pelne',stan(60,kb=(ser(KM,3000),)*2+(18000.,)))
    druk('FINAL guma miekka 300',stan(60,kb=(ser(KM,300),)*2+(18000.,)))
    for nm,xb in(('+ 1 plaskownik na tyle',[((0.,0.,10.),(510.1,0.,490.),60)]),('+ krzyz na tyle',[((0.,0.,10.),(510.1,0.,490.),60),((510.1,0.,10.),(0.,0.,490.),60)]),('+ pleksa 3 mm na tyle (jak plaskownik 100 mm2 stali, zgrubnie)',[((0.,0.,10.),(510.1,0.,490.),100),((510.1,0.,10.),(0.,0.,490.),100)]),('+ krzyz tyl i gora',[((0.,0.,10.),(510.1,0.,490.),60),((510.1,0.,10.),(0.,0.,490.),60),((0.,0.,610.),(510.1,-510.1,610.),60),((510.1,0.,610.),(0.,-510.1,610.),60)])):
        b0=br; globals()['br']=lambda A:b0(A)+xb; druk('FINAL '+nm,stan(60)); globals()['br']=b0
    # tyl na krzyz: przeszkadza elektronika; tylko do porownania
    f,r,ms=stan(60); m=sum(q for _,q in ms); prof=(4*620+12*490+500)*ML*1000; pl=(659*4+633)*60*7.85e-6; dod=1.9
    M=m+prof+pl+dod; zc=(sum(p[2]*q for p,q in ms)+prof*300+pl*235+dod*300)/M; print('masa: skupione %.1f + profile %.1f + plaskowniki %.1f + wydruki/kable %.1f [S] = %.1f kg; srodek ciezkosci %.0f mm nad rama'%(m,prof,pl,dod,M,zc))
    print('wywrot: %.1f m/s2; sila gantry 24000: %.1f N = %.1f m/s2; nacisk na nozke %.0f N'%(9.81*200/(zc+60),MG*24,MG*24/M,M*9.81/4))
    # odpowiedz ramy na pojedynczy ruch i serie (1 stopien swobody w Y i X)
    def sym(fh,k,a,serie=False,z=.04,L=.04,v=.3,MG=MG):
        w=2*math.pi*fh; me=k*1000/w**2; dt=1e-4; F=MG*a/1e3; T=v/(a/1e3); n=8 if serie else 1; pr=[]
        tj=max(L/v-T,0)
        for i in range(n): pr+=[F*(-1)**i]*int(T/dt)+[0]*int(tj/dt)+[-F*(-1)**i]*int(T/dt)
        pr+=[0]*int(.3/dt); x=vv=0; mx=0; amx=0
        for f_ in pr: ac=(-f_-k*1000*x-2*z*w*me*vv)/me; vv+=ac*dt; x+=vv*dt; mx=max(mx,abs(x)); amx=max(amx,abs(ac))
        return mx*1000,amx,me
    fr0=stan(0)
    for n,(q,s,_) in(('bez plask.',fr0),('FINAL',(f,r,ms))):
        for d,o,mm in((1,'Y',1.05),(0,'X',.45)):
            print(n,o,' | '.join('a=%d: ruch %.3f mm / %.1f m/s2, seria 40 mm %.3f mm / %.1f'%(a,*sym(q[d],s[d],a,MG=mm)[:2],*sym(q[d],s[d],a,True,MG=mm)[:2]) for a in(3000,5000,8000,15000,20000)),'masa zast. %.1f kg'%sym(q[d],s[d],3000)[2])
