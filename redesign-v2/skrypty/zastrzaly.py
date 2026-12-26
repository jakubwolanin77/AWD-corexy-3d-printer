# Zastrzaly ze scinkow i nozki: czestotliwosci kolysania ramy (model z rama_mes.py)
import numpy as np,re,itertools,math
src=open('rama_mes.py',encoding='utf-8').read().split("if __name__=='__main__':")[0]
src=src.replace("for x in xs: member((x,-510.1,z),(x,0.,z),split=())","for x in xs: member((x,-510.1,z),(x,0.,z),split=tuple(SY.get(z,())))").replace("split=((225.2/510.1,) if y==0 and z!=610 else ())","split=tuple(sorted(({225.2/510.1} if y==0 and z!=610 else set())|set(SX.get((y,z),()))))").replace("zs=sorted({0.,10.,235.,490.,zY,610.,620.})","zs=sorted({0.,10.,235.,490.,zY,610.,620.}|EZ)").replace("for i in range(3): K[6*q+i,6*q+i]+=kb","for i in range(3): K[6*q+i,6*q+i]+=(kb if np.isscalar(kb) else kb[i])").replace("if P[(x,y,0.)]","if P[(x,y,0.)]")
SY,SX,EZ={}, {}, set(); exec(src)
zY=471.5; EXTRA=[((367.,0.,122.),1.3),((367.,0.,262.),1.0),((110.,0.,410.),.7)]
def najbl(M): return M
def lay(cr,cp,tyl): 
    global SY,SX,EZ
    SY.clear(); SX.clear(); EZ.clear(); L=510.1
    return None
def strut(kc,Ls,EA): k=1/(Ls/EA+2/kc); return k*Ls/(.5*2e5)     # sztywnosc osiowa z dwoma zlaczami kc [N/mm]
def wariant(rogi,c,kc,EA=1.1e7,kt=2e6,base='sztywno',kb=None,extra=()):
    SY.clear();SX.clear();EZ.clear(); br=[]; Ls=c*2**.5; a=strut(kc,Ls,EA)
    for r in rogi:
        if r in('TG','PG'): z=zY; z2=zY-c
        elif r in('TD','PD'): z=10.; z2=10.+c
        if r in('TG','PG','TD','PD'):
            y0=0. if r[0]=='T' else -510.1; y1=-c if r[0]=='T' else -510.1+c; SY.setdefault(z,set()).add((y1+510.1)/510.1); EZ.add(z2)
            for x in(0.,510.1): br.append(((x,y0,z2),(x,y1,z),a))
        if r in('XG','XD'):
            z=490. if r=='XG' else 10.; z2=z-c if r=='XG' else z+c; SX.setdefault((0.,z),set()).update({c/510.1,1-c/510.1}); EZ.add(z2)
            for x0,x1 in((0.,c),(510.1,510.1-c)): br.append(((x0,0.,z2),(x1,0.,z),a))
    for q in SY: SY[q]=tuple(sorted(SY[q]))
    m=mass(zY,1.05)+EXTRA+list(extra)
    return lat(zY=zY,kt=kt,masses=m,brace=br,base=base,kb=kb)
if __name__=='__main__':
    print('bez',[round(q,1) for q in wariant([],100.,1)])
    for kt in(5e5,2e6,2e7): print('bez, kt',kt,[round(q,1) for q in wariant([],100.,1,kt=kt)])
    fl=lambda A:lat(zY=zY,kt=2e6,masses=mass(zY,1.05)+EXTRA,brace=[p for x in(0.,510.1) for p in(((x,0.,10.),(x,-510.1,zY),A),((x,-510.1,10.),(x,0.,zY),A))])
    EZ.clear();SY.clear();SX.clear(); print('plaskowniki',[round(q,1) for q in fl(60)],'M8',[round(q,1) for q in fl(36.6)])
    for n,r in(('tyl 2 rogi/bok (4 szt)',['TG','TD']),('+ przod dol (6)',['TG','TD','PD']),('wszystkie 4/bok (8)',['TG','TD','PG','PD']),('tyl 4 + sciana tylna 4 (8)',['TG','TD','XG','XD'])):
        for c in(106.,141.,200.):
            print(n,'odcinek %.0f:'%(c*2**.5),' | '.join('zlacze %d: X %.1f Y %.1f'%(kc,*wariant(r,c,kc)) for kc in(2000,5000,20000)))
    m=sum(q for _,q in mass(zY,1.05)+EXTRA); prof=(4*620+12*490+500)*ML*1000; print('masa: skupione %.1f kg + profile %.1f kg = %.1f'%(m,prof,m+prof))
    print('NOZKI (kx,kz na nozke N/mm)')
    for nm,kx,kz in(('sztywno',None,None),('ASA + guma 3 mm',700,20000),('TPU 95A pelne 10 mm',1600,15000),('TPU 95A 40% gyroid',250,1000),('odbojnik gumowy M8 30x20',60,250),('TPU 15%',60,190),('pilki squash',2,3.2)):
        for b,ro in(('bez zastrz',[]),('4 zastrz',['TG','TD'])):
            if kx is None: r=wariant(ro,141.,5000)
            else: r=wariant(ro,141.,5000,base='x',kb=(kx,kx,kz))
            M=m+prof; print(' %-26s %-10s X %.1f Y %.1f Hz | pionowo %s'%(nm,b,*r,'-' if kx is None else '%.0f Hz, ugiecie %.2f mm'%(math.sqrt(4*kz/M*1000)/6.283,M*9.81/4/kz)))
