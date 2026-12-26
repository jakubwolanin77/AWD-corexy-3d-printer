from mkk import *
P={f'podkladka_M5_{str(h).replace(".","_")}':(cyl(10,h,(0,0,0)).cut(cyl(5.3,9,(0,0,-1))),None) for h in(.4,.6,1.)}
save(P,'dodatki')
for n in P: os.remove(f'cache/swiat/{n}.step')
