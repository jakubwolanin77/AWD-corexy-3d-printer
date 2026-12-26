# Etap 5a: drgania wlasne ramy 2020: model belkowy 3D (wlasny) z podatnymi wezlami + kontrola CalculiX. .venv-cad/Scripts/python.exe rama_mes.py
import numpy as np,math,subprocess,os,re
from scipy.linalg import eigh
E,G,I,A,ML=69000.,26000.,6531.,159.,.429e-6          # MPa, mm, t (tona/mm)
def build(zY=471.5,kt=None,J=3000.,masses=(),brace=(),base='sztywno',kb=None,ns=8,dzs=1e9):
    P={}; X=[]; el=[]; spr=[]
    def nd(p): X.append(p); return len(X)-1
    def J0(p):
        k=tuple(np.round(p,1))
        if k not in P: P[k]=nd(k)
        return P[k]
    zs=sorted({0.,10.,235.,490.,zY,610.,620.})
    z2=[]
    for a_,b_ in zip(zs,zs[1:]): k_=max(1,int(np.ceil((b_-a_)/dzs))); z2+=[a_+(b_-a_)*i/k_ for i in range(k_)]
    zs=z2+[zs[-1]]; xs=(0.,510.1); ys=(-510.1,0.)
    for x in xs:
        for y in ys:
            q=[J0((x,y,z)) for z in zs]; 
            for a,b in zip(q,q[1:]): el.append((a,b,1))
    def member(a,b,split=()):    # poziomy: polaczony ze slupkami sprezyna obrotowa kt [Nmm/rad]
        ts=sorted({float(t) for t in np.linspace(0,1,ns+1) if all(abs(t-s)>.07 for s in split)}|set(split)); a=np.array(a);b=np.array(b); n=[]
        for t in ts:
            p=a+(b-a)*t
            if t in(0,1):
                j=J0(p)
                if kt is None: n.append(j)
                else: m=nd(tuple(p)); spr.append((j,m,kt)); n.append(m)
            else: n.append(J0(p))
        for c,d in zip(n,n[1:]): el.append((c,d,1))
    for z in(10.,490.,610.):
        for y in ys: member((0.,y,z),(510.1,y,z),split=((225.2/510.1,) if y==0 and z!=610 else ()))
    for z in(10.,zY,610.):
        for x in xs: member((x,-510.1,z),(x,0.,z),split=())
    a,b=J0((225.2,0.,10.)),J0((225.2,0.,490.)); c=J0((225.2,0.,250.)); el.append((a,c,1)); el.append((c,b,1))
    for p,q,ar in brace: el.append((J0(p),J0(q),ar))
    n=len(X); X_=np.array(X,float); K=np.zeros((6*n,6*n)); M=np.zeros_like(K)
    for a,b,k in el:
        d=X_[b]-X_[a]; l=np.linalg.norm(d); ex=d/l; ref=np.array([0,0,1.]) if abs(ex[2])<.9 else np.array([1.,0,0]); ey=np.cross(ref,ex); ey/=np.linalg.norm(ey); R=np.array([ex,ey,np.cross(ex,ey)]); T=np.zeros((12,12))
        for i in range(4): T[3*i:3*i+3,3*i:3*i+3]=R
        if k==1: a_,i_,j_,m_=A,I,J,ML
        else: a_,i_,j_,m_=k*.5,1.,1.,k*7.85e-9;       # stezenie stalowe; polowa sztywnosci osiowej na podatnosc srub
        Ea=E if k==1 else 200000.; ke=np.zeros((12,12)); 
        for s,t in((0,6),): ke[s,s]=ke[t,t]=Ea*a_/l; ke[s,t]=ke[t,s]=-Ea*a_/l
        ke[3,3]=ke[9,9]=G*j_/l; ke[3,9]=ke[9,3]=-G*j_/l; e=Ea*i_/l**3
        for u1,r1,u2,r2,s in((1,5,7,11,1),(2,4,8,10,-1)):
            ix=[u1,r1,u2,r2]; ke[np.ix_(ix,ix)]+=e*np.array([[12,6*l*s,-12,6*l*s],[6*l*s,4*l*l,-6*l*s,2*l*l],[-12,-6*l*s,12,-6*l*s],[6*l*s,2*l*l,-6*l*s,4*l*l]])
        ix=np.r_[6*a:6*a+6,6*b:6*b+6]; K[np.ix_(ix,ix)]+=T.T@ke@T
        for q in(a,b): M[range(6*q,6*q+3),range(6*q,6*q+3)]+=m_*l/2; M[range(6*q+3,6*q+6),range(6*q+3,6*q+6)]+=m_*l*l*l/420+1e-9
    for a,b,k in spr:
        for i in range(6): s=1e6 if i<3 else k; K[6*a+i,6*a+i]+=s; K[6*b+i,6*b+i]+=s; K[6*a+i,6*b+i]-=s; K[6*b+i,6*a+i]-=s
    for p,m in masses: q=int(np.argmin(np.linalg.norm(X_-np.array(p),axis=1))); M[range(6*q,6*q+3),range(6*q,6*q+3)]+=m*1e-3
    fix=[]
    for x in xs:
        for y in ys:
            q=P[(x,y,0.)]
            if base=='sztywno': fix+=list(range(6*q,6*q+6))
            else: 
                for i in range(3): K[6*q+i,6*q+i]+=kb
    fr=np.setdiff1d(np.arange(6*n),fix); return X_,K,M,fr,el
def modes(nm=12,**kw):
    X_,K,M,fr,el=build(**kw); w,v=eigh(K[np.ix_(fr,fr)],M[np.ix_(fr,fr)],subset_by_index=[0,nm-1]); V=np.zeros((len(K),nm)); V[fr]=v; out=[]
    m=np.diag(M).reshape(-1,6)[:,:3]
    for i in range(nm): u=V[:,i].reshape(-1,6)[:,:3]; r=[(m[:,d]*u[:,d]).sum()**2/m[:,d].sum() for d in range(3)]; out.append((math.sqrt(max(w[i],0))/2/math.pi,*r))
    return out,(X_,V,el)
def lat(**kw):
    o,_=modes(**kw); f=lambda d:max(o[:6],key=lambda t:t[d])[0]; return f(1),f(2)
MOT=.38+.15; zm=525.
def mass(zY,mg=1.5): 
    c=[(0,0),(510.1,0),(0,-510.1),(510.1,-510.1)]; return [((x,y,490.),MOT) for x,y in c]+[((x,-255.05,zY),mg/2) for x in(0,510.1)]+[((x,y,235.),1.4) for x,y in((0,-510.1),(510.1,-510.1))]+[((225.2,0.,250.),1.4)]+[((x,y,10.),.45) for x,y in((0,-510.1),(510.1,-510.1),(225.2,0))]
if __name__=='__main__':
    print('A. rama jak w pracy: sztywne wezly, 2 kg na srodku (praca MES: Y 33.4, X 35.6 Hz)')
    for zY in(490.,471.5): print('   Y-profile na %.0f: X %.1f Hz, Y %.1f Hz'%(zY,*lat(zY=zY,masses=[((x,-255.05,zY),1.) for x in(0,510.1)])))
    print('B. pelne masy (silniki 0.38 kg + mocowania, stol 4.2 kg, gantry 1.5 kg)')
    for nm,kt in(('sztywne',None),('kt 20 kNm/rad',2e7),('kt 5 kNm/rad',5e6),('kt 2 kNm/rad',2e6),('kt 1 kNm/rad',1e6),('kt 0.5 kNm/rad',5e5)):
        print('   %-16s stara (490) X %.1f Y %.1f | nowa (471.5) X %.1f Y %.1f Hz'%(nm,*lat(zY=490.,kt=kt,masses=mass(490.)),*lat(zY=471.5,kt=kt,masses=mass(471.5))))
    kt=2e6; B=20*3.
    def dg(x0,y0,x1,y1,z0,z1): return ((x0,y0,z0),(x1,y1,z1),B)
    opt={'bez stezen':[], 'tyl X':[dg(0,0,510.1,0,10.,490.),dg(510.1,0,0,0,10.,490.)],
     'boki X':[dg(x,-510.1,x,0,10.,471.5) for x in(0,510.1)]+[dg(x,0,x,-510.1,10.,471.5) for x in(0,510.1)]}
    opt['tyl + boki X']=opt['tyl X']+opt['boki X']; opt['tyl + boki X + gora']=opt['tyl + boki X']+[dg(0,0,510.1,-510.1,610.,610.),dg(510.1,0,0,-510.1,610.,610.)]
    print('C. usztywnienia: plaskownik stalowy 20x3, kt 2 kNm/rad')
    for k,b in opt.items(): print('   %-22s X %.1f Y %.1f Hz'%(k,*lat(zY=471.5,kt=kt,masses=mass(471.5),brace=b)))
    print('   wezly wzmocnione plytkami (kt 10 kNm/rad): X %.1f Y %.1f'%lat(zY=471.5,kt=1e7,masses=mass(471.5)))
    print('D. nogi: gumowe 100 N/mm na noge: X %.1f Y %.1f; twarde 1000 N/mm: X %.1f Y %.1f'%(*lat(zY=471.5,kt=kt,masses=mass(471.5),base='g',kb=100.),*lat(zY=471.5,kt=kt,masses=mass(471.5),base='g',kb=1000.)))
    # sztywnosc statyczna: sila 10 N w poziomie na wysokosci gantry
    X_,K,M,fr,el=build(zY=471.5,kt=kt)
    for d,n in((0,'X'),(1,'Y')):
        F=np.zeros(len(K)); 
        for x in(0,510.1): q=int(np.argmin(np.linalg.norm(X_-np.array((x,-255.05,471.5)),axis=1))); F[6*q+d]+=5
        u=np.zeros(len(K)); u[fr]=np.linalg.solve(K[np.ix_(fr,fr)],F[fr]); print('E. 10 N w %s na gantry: %.4f mm'%(n,abs(u.reshape(-1,6)[:,d]).max()))
    # kontrola CalculiX: sztywne wezly, przekroj kwadratowy o tym samym E*I
    for n_,d_ in((4,120.),(8,60.),(16,30.)):
        os.makedirs('cache/ccx',exist_ok=True); b=(12*I)**.25; X_,K,M,fr,el=build(zY=471.5,ns=n_,dzs=d_)
        X2=list(map(tuple,X_)); e3=[]
        for a,c,_ in el: X2.append(tuple((X_[a]+X_[c])/2)); e3.append((a,len(X2)-1,c))
        s='*NODE,NSET=NALL\n'+''.join('%d,%.4f,%.4f,%.4f\n'%(i+1,*p) for i,p in enumerate(X2))
        G1=[i for i,(a,_,c) in enumerate(e3) if abs(X_[c][2]-X_[a][2])>1]; G2=[i for i in range(len(e3)) if i not in G1]
        for n,g in(('EV',G1),('EH',G2)): s+='*ELEMENT,TYPE=B32,ELSET=%s\n'%n+''.join('%d,%d,%d,%d\n'%(i+1,*(q+1 for q in e3[i])) for i in g)
        s+='*MATERIAL,NAME=AL\n*ELASTIC\n69000,0.33\n*DENSITY\n%.6e\n'%(ML/b/b)
        s+='*BEAM SECTION,ELSET=EV,MATERIAL=AL,SECTION=RECT\n%.3f,%.3f\n1,0,0\n*BEAM SECTION,ELSET=EH,MATERIAL=AL,SECTION=RECT\n%.3f,%.3f\n0,0,1\n'%(b,b,b,b)
        ne=len(e3)
        for i,(x) in enumerate((0,510.1)): q=int(np.argmin(np.linalg.norm(X_-np.array((x,-255.05,471.5)),axis=1))); s+='*ELEMENT,TYPE=MASS,ELSET=EM\n%d,%d\n'%(ne+1+i,q+1)
        s+='*MASS,ELSET=EM\n0.001\n*BOUNDARY\n'+''.join('%d,1,6\n'%(i+1) for i,p in enumerate(X_) if p[2]==0)+'*STEP\n*FREQUENCY\n8\n*NODE FILE\nU\n*END STEP\n'
        open('cache/ccx/rama.inp','w').write(s); subprocess.run([r'D:\freecad\bin\ccx.exe','-i','rama'],cwd='cache/ccx',capture_output=True,timeout=200)
        t=open('cache/ccx/rama.dat').read(); print('F. CalculiX B32 (%d el. na profil), 2 kg, sztywno: '%n_,[round(float(l.split()[3]),1) for l in t.split('E I G E N V A L U E')[1].splitlines() if re.match(r'\s+\d+\s+[\d.E+]+\s',l)][:8],'| model wlasny:',[round(o[0],1) for o in modes(zY=471.5,J=.141*b**4,masses=[((x,-255.05,471.5),1.) for x in(0,510.1)])[0][:8]])
    # rysunek postaci
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    o,(Xn,V,el)=modes(zY=471.5,kt=2e6,masses=mass(471.5)); fig=plt.figure(figsize=(14,6.4),dpi=110)
    for k,d in enumerate((1,2)):
        i=max(range(6),key=lambda j:o[j][d]); u=V[:,i].reshape(-1,6)[:,:3]; u=u/abs(u).max()*60; ax=fig.add_subplot(1,2,k+1,projection='3d')
        for a,c,_ in el: ax.plot(*Xn[[a,c]].T,c='#bbb',lw=1); ax.plot(*(Xn+u)[[a,c]].T,c='#d95f02',lw=2)
        ax.set_title('Drgania w osi %s: %.0f Hz (kątowniki podatne, wychylenie przeskalowane)'%('XY'[k],o[i][0]),fontsize=10); ax.set_box_aspect((1,1,1.2)); ax.view_init(20,-60)
    fig.tight_layout(); fig.savefig('raport/rama_drgania.png')
