from el_wiazka import *
C=[]; F=np.array([260.,-26,650]); H=np.array([256.6,-248.,646.]); R=[]
for dx in(-156,0,162):
    for dy in(-158.4,-60,40,137.3):
        q=H+[dx,dy,0]-F; d=np.hypot(q[0],q[1]); p,r=luk(d,q[2],560,.03); u=np.array([q[0],q[1],0])/d; P=F+p[:,:1]*u+np.c_[0*p[:,0],0*p[:,0],p[:,1]]
        C.append(dict(typ='glowica',d=[dx,dy,0],r=5.5,p=P.tolist())); R.append((dx,dy,round(P[:,2].max()),round(r)))
print(R)
for dz in(-165.4,-80,0,80,165.2):
    ym,ys=-127.,-17.; zm=302-32+dz; zs=280.; p,r=luk(ys-ym,-(zs-zm),350,.004,-1.2)   # lustro w pionie
    P=np.c_[np.full(len(p),184.),ym+p[:,0],zm-p[:,1]]; C.append(dict(typ='stol',d=[0,0,dz],r=5,p=P.tolist())); print('stol',dz,'dol petli z=%.0f R%.0f y %.0f..%.0f'%(P[:,2].min(),r,P[:,1].min(),P[:,1].max()))
json.dump(C,open('cache/krzywe.json','w'))
