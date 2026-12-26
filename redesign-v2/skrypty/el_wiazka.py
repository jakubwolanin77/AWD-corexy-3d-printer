# Wiazka glowicy jako sprezysty pret z ciezarem: minimum energii w plaszczyznie pionowej przez oba konce, oba konce wchodza pionowo od gory
import numpy as np,json,sys
from scipy.optimize import minimize
N=48
def luk(d,h,L,EI=.026,w=1.5,th0=np.pi/2,th1=-np.pi/2):   # mm, Nm2, N/m; th: kat stycznej na poczatku i koncu
    ds=L/N/1000; 
    def E(t):
        s=np.r_[th0,t,th1]; dt=np.diff(s); y=np.cumsum(np.sin(t))*ds
        return .5*EI/ds*(dt**2).sum()+w*ds*y.sum()
    def g(t):
        s=np.r_[th0,t,th1]; dt=np.diff(s)
        return EI/ds*(dt[:-1]-dt[1:])+w*ds*np.cos(t)*ds*np.arange(N,0,-1)
    c=[dict(type='eq',fun=lambda t:np.array([np.cos(t).sum()*ds*1000-d,np.sin(t).sum()*ds*1000-h])/100,jac=lambda t:np.array([-np.sin(t),np.cos(t)])*ds*10)]
    best=None
    for t0 in(np.linspace(th0,th1,N),np.r_[np.full(N//3,th0*.9),np.linspace(th0*.9,th1*.9,N-2*(N//3)),np.full(N//3,th1*.9)]):
        r=minimize(E,t0,jac=g,constraints=c,method='SLSQP',options=dict(maxiter=600,ftol=1e-11))
        if abs(c[0]['fun'](r.x)).max()<1e-4 and (best is None or r.fun<best.fun): best=r
    if best is None: return None
    t=best.x; p=np.c_[np.r_[0,np.cumsum(np.cos(t))],np.r_[0,np.cumsum(np.sin(t))]]*ds*1000
    k=np.abs(np.diff(np.r_[th0,t,th1]))/(ds*1000); return p,1/k.max()
if __name__=='__main__':
    F=np.array([255.,-22,650]); H=np.array([256.6,-248.,630.])
    for L in(520,560,600,650,700):
        for EI in(.012,.03):
            o=[]
            for dy in(-158.4,0,137.3):
                for dx in(0,162):
                    q=H+[dx,dy,0]-F; d=np.hypot(q[0],q[1]); r=luk(d,q[2],L,EI)
                    o.append('d%.0f '%d+('BRAK' if r is None else 'szczyt %.0f min %.0f R%.0f'%(650+r[0][:,1].max(),650+r[0][:,1].min(),r[1])))
            print(L,EI,' | '.join(o))
