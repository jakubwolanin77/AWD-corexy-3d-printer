import json,numpy as np
T=json.load(open('cache/zlozenie_mesh.json')); L=dict(lewo=(0,-10,-1),prawo=(0,520.1,1),przod=(1,-520.1,-1),tyl=(1,10,1),gora=(2,620,1),dol=(2,0,-1))
for n,(i,q,s) in L.items():
    r=[]
    for k,(v,f) in T.items():
        if k.startswith('Rama|') or not v: continue
        v=np.array(v); w=v.copy()
        if k.startswith('Ruch Y') or k.startswith('Ruch XY'):
            pass
        o=(v[:,i].max()-q) if s>0 else (q-v[:,i].min())
        if o>.4: b=v[(v[:,i]-q)*s>.3]; r.append((round(o,1),k,b.min(0).round(0).tolist(),b.max(0).round(0).tolist()))
    print('==',n); [print('  ',*x) for x in sorted(r,reverse=True)[:14]]
print({k:(np.min(v,0).round(1).tolist(),np.max(v,0).round(1).tolist()) for k,(v,f) in T.items() if k.startswith('Rama|')})
