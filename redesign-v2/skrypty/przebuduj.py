# Przebudowa calego projektu z pomiarow (Etap 14). Biezacych plikow nie rusza: liczy w kopii przebudowa/.
#   python przebuduj.py --arkusz [plik.xlsx]    wczytaj wypelniony arkusz do pomiary.json i pokaz decyzje
#   python przebuduj.py --decyzje                         tylko decyzje (POMIARY_DECYZJE.md)
#   python przebuduj.py --buduj [cad] [kontrole] [plyty] [dok]    przebuduj w kopii (bez nazw: wszystko)
#   python przebuduj.py --porownaj                        roznice bryl: kopia wobec biezacych plikow
import json,csv,os,re,sys,shutil,subprocess,glob,time,pathlib
sys.stdout.reconfigure(encoding='utf-8'); from pomiary_lista import L
W=pathlib.Path(__file__).resolve().parent; K=W/'przebudowa'; FC='D:/freecad/bin/freecadcmd.exe'; VE=str(W/'.venv-cad/Scripts/python.exe')
J=lambda: json.load(open(W/'pomiary.json',encoding='utf-8'))
def liczba(t):
    if re.search(r'\d[./-]\d+[./-]\d|\d[ .-]*(sty|lut|mar|kwi|maj|cze|lip|sie|wrz|pa[zź]|lis|gru)',str(t).lower()): return None   # Excel zamienil liczbe na date
    m=re.search(r'[-−+]?\d+(?:[.,]\d+)?',str(t)); return float(m.group(0).replace('−','-').replace(',','.')) if m else None
def arkusz(f):
    d=J(); n=0
    if str(f).lower().endswith('.xlsx'):
        from formularz import czytaj
        o=czytaj(f); br=[k for k in d if k not in o]
        if br: print('BRAK WIERSZY',br)
        R=[dict(nr=k,zmierzone=v[0],uwagi=v[1]) for k,v in o.items()]
    else: R=csvw(f)
    for r in R:
        k=(r.get('nr') or '').strip(); z=(r.get('zmierzone') or '').strip()
        if k in d: d[k]['zmierzone']=z or None; d[k]['uwagi']=(r.get('uwagi') or '').strip(); n+=bool(z)
        elif re.fullmatch(r'F\d+|UWAGI',k):
            if z or r.get('uwagi'): print(k,z,r.get('uwagi') or '')
        elif k: print('NIEZNANY NUMER',k)
    shutil.copy(W/'pomiary.json',W/'cache/pomiary_poprzednie.json'); json.dump(d,open(W/'pomiary.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print('wczytano',n,'wartosci')
def csvw(f):   # stary formularz csv
    raw=open(f,'rb').read(); t=None
    for e in('utf-8-sig','cp1250'):
        try: t=raw.decode(e); break
        except UnicodeDecodeError: pass
    return list(csv.DictReader(t.splitlines(),delimiter=max(';,\t',key=t.splitlines()[0].count)))
# zakres, w ktorym przebudowa z parametru jest dopuszczona; poza nim zmiana konstrukcji
ZAKRES={'L1':(5.5,9.5),'L2':(18.5,22.5),'P1':(5.5,9.5),'P2':(18.5,22.5),'BELKA_L':(496,504),'MOTOR_LEN':(34,50.5),'SW_ROZSTAW':(9,10.5)}
RECZNIE={'przyrzad':'odczyty tym przyrządem trzeba skorygować o różnicę','rama':'pozycje mocowań i złożenia (layout_core, parts2, zaxis2), przyrządy ramy (jigs)','kat':'najpierw skręcić ramę prosto','prof':'położenie starych profili; nowy projekt i tak je przestawia','slupek':'mocowanie i ramię Z2, wzorzec słupka','rowek':'długości śrub M5 i nakrętki T','szyna':'inna szyna: uchwyty, siodła, zderzaki','otwszyny':'zderzak przedni i wzorzec końca szyny','wozek':'rozstaw śrub w uchwytach gantry (parts2: hy, c)','belka':'NOWE uchwyty gantry: dłuższe ramię','przekroj':'gniazdo belki w uchwytach gantry','otwory':'otwory w uchwytach poza zakresem fasolek','sred':'średnica otworów i śruby belki','rozstaw':'sprawdzić M21, M23 i M24','rolki':'wysokości i osie rolek, tuleje dystansowe','osx':'płyta pośrednia głowicy i zacisk paska','plyta':'zacisk paska (belt_clamp)','paskiX':'wysokość kanałów w zacisku paska','dysza':'wysokość stołu i skok Z','pasek':'koła, rowki zacisku','silnik':'mocowania silników XY','wozekz':'ramiona Z: rozstaw śrub wózka','silnikz':'mocowania silników Z i wysokość śrub','klocek':'gniazdo nakrętki w ramionach Z','krancowka':'uchwyt krańcówek','krancowkab':'uchwyt krańcówek'}
def decyzje(cicho=False):
    d=J(); G={'brak':[],'ok':[],'auto':[],'recznie':[],'info':[]}; E={}
    for nr,op,ocz,mod,tol,jed,kon,cz,par,kat in L:
        z=d[nr]['zmierzone']; v=liczba(z) if z is not None and mod is not None else None
        if z is None or str(z).lower() in('','brak'): G['brak'].append((nr,op,ocz,'','konieczny' if kon else 'pomocniczy'))
        elif mod is None or kat in('info','opis','rozstaw'): G['info'].append((nr,op,ocz,z,d[nr]['uwagi']))
        elif v is None: G['recznie'].append((nr,op,ocz,z,'nie rozpoznaję liczby'))
        elif par:
            lo,hi=ZAKRES[par]
            if abs(v-mod)<=.005: G['ok'].append((nr,op,ocz,z,'jak w projekcie'))
            elif lo<=v<=hi: E[par]=str(v); G['auto'].append((nr,op,ocz,z,f'parametr {par}'+(' (model silnika i luz nad nim, wydruk bez zmian)' if par=='MOTOR_LEN' else '')))
            else: G['recznie'].append((nr,op,ocz,z,RECZNIE[kat]))
        elif abs(v-mod)<=tol+1e-9: G['ok'].append((nr,op,ocz,z,'mieści się w regulacji'))
        else: G['recznie'].append((nr,op,ocz,z,RECZNIE[kat]))
    n=lambda k: liczba(d[k]['zmierzone']) if d[k]['zmierzone'] else None
    for a,b in(('M4a','M4b'),('M4c','M4d'),('M5a','M5b'),('M5c','M5d')):
        if n(a) and n(b) and abs(n(a)-n(b))>1: G['recznie'].append((a+'/'+b,'różnica przekątnych','do 1 mm',f'{abs(n(a)-n(b)):.1f}'.replace('.',','),RECZNIE['kat']))
    if all(n(k) for k in('M21','M23a','M24a','M26')):
        q=n('M21')-n('M23a')-n('M24a')-n('M26')
        if abs(q)>.6: G['recznie'].append(('M26','spójność belki: M21 − M23a − M24a','jak M26',f'różnica {q:+.2f}'.replace('.',','),'zmierzyć belkę ponownie'))
    T={'recznie':'Zmiana konstrukcji albo decyzja','auto':'Przeliczy się samo z parametru','ok':'Bez zmian','info':'Do wglądu','brak':'Brak pomiaru'}; o=['# Decyzje po pomiarach','','Plik tworzy `przebuduj.py --decyzje` z `pomiary.json`.','']
    for k,t in T.items():
        o+=[f'## {t} ({len(G[k])})','']
        if G[k]: o+=['| Nr | Opis | Oczekiwane | Zmierzone | Co dalej |','|---|---|---|---|---|']+['| '+' | '.join(str(q) for q in r)+' |' for r in G[k]]+['']
    (W/'POMIARY_DECYZJE.md').write_text('\n'.join(o),encoding='utf-8')
    if not cicho:
        for k,t in T.items(): print(f'{t}: {len(G[k])}',[r[0] for r in G[k]][:40] if k!='brak' else '| koniecznych brakuje '+str(sum(r[4]=='konieczny' for r in G[k])))
        print('parametry:',E)
    return G,E
FLD='parts_v2 os_Z os_Z_400 pasek_X krancowki dodatki przyrzady elektronika kable nozki tuleje druk instrukcja raport'.split()
def kopia():
    if K.exists():
        for i in range(1,100):
            q=W/f'przebudowa_{time.strftime("%Y%m%d")}_{i}'
            if not q.exists(): K.rename(q); print('poprzednia kopia:',q.name); break
    (K/'cache').mkdir(parents=True)
    for f in glob.glob(str(W/'*.py'))+glob.glob(str(W/'*.json'))+glob.glob(str(W/'*.md'))+glob.glob(str(W/'*.txt')):
        t=open(f,encoding='utf-8',errors='surrogateescape').read(); t=t.replace(str(W),str(K)) if f.endswith('.py') else t; open(K/os.path.basename(f),'w',encoding='utf-8',errors='surrogateescape',newline='').write(t)
    for f in glob.glob(str(W/'cache/*')):
        if os.path.isfile(f) and f.endswith(('.brp','.json','.step','.md','.txt')): shutil.copy(f,K/'cache')
    shutil.copytree(W/'cache/swiat',K/'cache/swiat'); (K/'cache/dc').mkdir(exist_ok=True)
    if (W/'cache/plyty').exists(): (K/'cache/plyty').mkdir(); [shutil.copy(f,K/'cache/plyty') for f in glob.glob(str(W/'cache/plyty/*.json'))+glob.glob(str(W/'cache/plyty/*.stl'))]
    for d in FLD: shutil.copytree(W/d,K/d,ignore=shutil.ignore_patterns('*.log'))
P=sys.executable; SY={'cad':[(FC,'parts2.py',{}),(FC,'zaxis2.py',{'SRUBA':'350'}),(FC,'zaxis2.py',{'SRUBA':'400'}),(FC,'belt_clamp.py',{}),(FC,'jigs.py',{}),(FC,'krancowki.py',{}),(FC,'dodatki.py',{}),(VE,'styl12.py --baza parts_v2 os_Z os_Z_400 krancowki',{}),(FC,'zlozenie.py',{}),(VE,'tuleje.py',{}),(FC,'zlozenie_final.py',{})],
 'kontrole':[(FC,'montaz12.py',{})]+[(FC,'symulacja.py',{'CZ':c}) for c in 'ABC'],
 'plyty':[(VE,'plyty.py',{}),(P,'popraw3mf.py',{}),(VE,'plyty_rys.py',{})],
 'dok':[(VE,'rysunki13.py',{}),(VE,'kroki_rys.py',{}),(P,'instrukcja13.py',{})]}
def buduj(et):
    G,E=decyzje()
    if G['recznie'] and '--mimo' not in sys.argv: print('\nSTOP: najpierw zmiany konstrukcji z listy „Zmiana konstrukcji albo decyzja”. Po ich wprowadzeniu uruchom z --mimo.'); return 2
    if 'cad' in et or not K.exists(): kopia()
    (K/'logi').mkdir(exist_ok=True); zle=[]
    for e in et:
        for ex,sc,env in SY[e]:
            t=time.time(); a=sc.split(); ln=K/'logi'/(a[0][:-3]+''.join('_'+v for v in env.values())+'.log')
            r=subprocess.run([ex,*a],cwd=K,env={**os.environ,**E,**env,'PYTHONIOENCODING':'utf-8'},capture_output=True); o=(r.stdout+r.stderr).decode('utf-8','replace'); ln.write_text(o,encoding='utf-8')
            b=[q for q in o.splitlines() if re.search(r'\bBLAD\b|Traceback|Error\b',q)]; m=[int(x) for x in re.findall(r'BLEDOW\D{0,3}(\d+)',o)]; ok=not b and r.returncode==0 and not any(m); zle+=[] if ok else [ln.name]
            print(('OK  ' if ok else 'BLAD'),e,sc,env or '',f'{time.time()-t:.0f} s',b[:3] if b else '',flush=True)
            if 'Traceback' in o and e=='cad': print('STOP, zobacz',ln); return 1
    print('GOTOWE, do sprawdzenia:' if zle else 'GOTOWE bez bledow',zle); return bool(zle)
def porownaj():
    code='''
import cadquery as cq,glob,os,sys
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
# przesuniety otwor nie zmienia objetosci ani obrysu, dlatego tez srodek masy i momenty bezwladnosci
def wl(q):
    g=GProp_GProps(); BRepGProp.VolumeProperties_s(cq.Compound.makeCompound(q.solids().vals()).wrapped,g); c=g.CentreOfMass(); m=g.MatrixOfInertia(); return (c.X(),c.Y(),c.Z()),[m.Value(i,j) for i in(1,2,3) for j in(1,2,3)]
sys.stdout.reconfigure(encoding='utf-8'); n=z=0
for d in %r:
    for f in sorted(glob.glob(d+'/*.step')):
        g='przebudowa/'+f.replace(chr(92),'/'); n+=1
        if not os.path.exists(g): print('BRAK',g); z+=1; continue
        a,b=[cq.importers.importStep(q) for q in(f,g)]; va,vb=[sum(s.Volume() for s in q.solids().vals()) for q in(a,b)]; A,B=[q.combine().val().BoundingBox() for q in(a,b)]; e=max(abs(getattr(A,k)-getattr(B,k)) for k in('xmin','xmax','ymin','ymax','zmin','zmax'))
        (ca,ma),(cb,mb)=wl(a),wl(b); ds=max(abs(i-j) for i,j in zip(ca,cb)); dm=max(abs(i-j) for i,j in zip(ma,mb))/max(map(abs,ma))
        if abs(va-vb)>1 or e>.02 or ds>.002 or dm>2e-5: z+=1; print('INNA',f,'objetosc %%.0f -> %%.0f mm3, obrys do %%.2f mm, srodek masy %%.3f mm, bezwladnosc %%.4f%%%%'%%(va,vb,e,ds,dm*100))
print('bryl',n,'zmienionych',z)
'''%FLD[:11]
    f=W/'cache/porownaj.py'; f.write_text(code,encoding='utf-8'); subprocess.run([VE,str(f)],cwd=W)
if __name__=='__main__':
    A=sys.argv[1:]
    if '--arkusz' in A: q=A[A.index('--arkusz')+1:]; arkusz(q[0] if q and not q[0].startswith('--') else W.parent/'POMIARY_OD_JAKUBA/wyniki/POMIARY_formularz.xlsx'); decyzje()
    elif '--buduj' in A: sys.exit(buduj([q for q in SY if q in A] or list(SY)))
    elif '--porownaj' in A: porownaj()
    else: decyzje()
