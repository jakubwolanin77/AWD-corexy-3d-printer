# Etap 6 C: dostep do pozostalych srub (M3 silnikow i wozkow, blokada san, osie rolek, klocki nakretek). .venv-cad/Scripts/python.exe dc_montaz2.py
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('dc_montaz.py',encoding='utf-8').read())
q=lambda n,c,d,rh,rk,L,own: (lambda a,b:print('%-44s leb: %5.1f mm (%s) | klucz: %5.1f mm (%s)'%(n,*a,*b)))(ray(np.array(c,float),d,L,rh,own),ray(np.array(c,float)+np.array(d)*4,d,L,rk,own))
for t,x,y,z in(('RL',-5.7,-41.1,523.9),('RR',512.,-41.1,540.6),('FL',7.5,-477.,540.6),('FR',498.9,-455.9,523.9)):
    for a in(-1,1):
        for b in(-1,1): q('silnik %s M3 (%+d,%+d)'%(t,a,b),(x+a*15.5,y+b*15.5,z),(0,0,-1),2.9,1.6,60,'')
for t,x,z in(('RL',26.2,511.9),('RL',-37.6,511.9),('RR',480.1,528.6),('RR',543.9,528.6)):
    for y in(-51.1,-23.1): q('%s blokada san M5 x=%.0f y=%.0f'%(t,x,y),(x,y,z),(0,0,-1),4.6,2.5,60,'')
    q('%s sruba napinajaca x=%.0f'%(t,x),(x,-.5,538.9 if t=='RL' else 555.6),(0,1,0),4.6,2.5,80,'')
q('t022 os rolki od gory',(-8.5,-455.9,531.6),(0,0,1),4.6,2.5,60,''); q('t022 os: nakretka od dolu',(-8.5,-455.9,487.3),(0,0,-1),4.6,2.5,60,'')
q('t023 os rolki od gory',(518.9,-489.1,548.8),(0,0,1),4.6,2.5,60,''); q('t023 os: nakretka od dolu',(518.9,-489.1,503.9),(0,0,-1),4.6,2.5,60,'')
zt=256.25   # polozenie ruchomej czesci w siatce
import json as _j
zt=T['Ruch Z|nakretka L'].reshape(-1,3)[:,2].max()
for y in(-523.,-498.05):
    for z in(-13.,12.): q('ramie lewe M3 wozek y=%.0f z=%+.0f'%(y,z),(31.2,y,z+zt),(1,0,0),2.9,1.6,120,'')
for x in(212.75,237.7):
    for z in(-13.,12.): q('ramie tyl M3 wozek x=%.0f z=%+.0f'%(x,z),(x,-51.2,z+zt),(0,-1,0),2.9,1.6,120,'')
for x in(64.1,84.1): q('ramie lewe M5 klocek x=%.0f'%x,(x,-452.9,-23+zt),(0,-1,0),4.6,2.5,80,''); q('   nakretka',(x,-430.9,-23+zt),(0,1,0),4.6,4.6,60,'')
for x in(250.2,270.2): q('ramie tyl M5 klocek x=%.0f'%x,(x,-97.,-23+zt),(0,1,0),4.6,2.5,80,''); q('   nakretka',(x,-119.,-23+zt),(0,-1,0),4.6,4.6,60,'')
for m,sx,sy in(('lewy',74.1,-436.9),('tyl',260.2,-113.)):
    for a in(-1,1):
        for b in(-1,1): q('silnik Z %s M3 (%+d,%+d) od gory'%(m,a,b),(sx+a*15.5,sy+b*15.5,46.),(0,0,1),2.9,1.6,120,'')
for x,y in((132.2,-426.5),(114.2,-408.5),(236.15,-146.5),(272.15,-146.5)): q('kula M5 (%.0f,%.0f) od dolu'%(x,y),(x,y,-10+zt+FB if 0 else T['Ruch Z|NEW Z_kula_lewa'].reshape(-1,3)[:,2].min()),(0,0,-1),4.6,2.5,60,'')
print('t022 przy srubie w slupku:',[ [round(v,1) for v in hits(np.array([dx,-503.,516.5+dz]),np.array([0,1.,0]),T['Mocowania|t022_blok'])-503.] for dx,dz in((3.6,0),(-3.6,0),(0,3.6),(0,-3.6),(5.5,0),(0,6))])
for y in(-133.5,-72.5): c=(17.1,y,471.5); q('uchwyt krancowek y=%.0f'%y,c,(1,0,0),4.6,2.5,60,'')
for y in(-468,-416): q('Z_silnik lewy z boku y=%d'%y,(18.2,y,10),(1,0,0),4.6,2.5,60,'')
for x in(246,276): q('Z_silnik tyl z boku x=%d'%x,(x,-18.3,10),(0,-1,0),4.6,2.5,70,'')
