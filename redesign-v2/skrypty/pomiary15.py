# POMIARY_INSTRUKCJA.pdf: jedna strona na krok, z pomiar_kroki.py. python pomiary15.py (po rysunki15.py)
import re,subprocess,pathlib,sys,markdown,pypdf
sys.stdout.reconfigure(encoding='utf-8'); from pomiar_kroki import K,L,ZDJ,faza,DEM
W=pathlib.Path(__file__).resolve().parent; src=(W/'instrukcja13.py').read_text(encoding='utf-8'); P={r[0]:r for r in L}; Z=dict(ZDJ)
css=re.search(r"css='''(.*?)'''",src,re.S).group(1); css=re.sub(r'AWD CoreXY V3, etap \d+','Instrukcja pomiarów AWD CoreXY',css)
css+='''.pot{border:.5mm solid #1d5fa8;border-radius:2mm;background:#f1f6fc;padding:1.6mm 3mm;margin:1mm 0 2mm;font-size:11pt}.pot b.l{color:#1d5fa8}.pot p{display:inline;margin:0}
.rs{text-align:center;margin:1mm 0 2mm}.rs img{max-width:186mm;max-height:118mm;object-fit:contain}.rs.d img{max-height:78mm;display:block;margin:0 auto 1mm}.rs.z img{max-height:150mm}
ol.pr{margin:1mm 0 2.5mm;padding-left:7mm;font-size:11.6pt;line-height:1.34}ol.pr li{margin:.9mm 0}ol.pr p{margin:0}ul.pr{list-style:none;margin:1mm 0 2.5mm;padding:0;font-size:11.4pt;line-height:1.38}ul.pr li{margin:1.2mm 0}ul.pr p{margin:0}
.wr{border:.8mm solid #c0392b;border-radius:2mm;background:#fdf1ef;padding:1.5mm 3mm;margin:2mm 0;font-size:11pt}.wr p{margin:0}
table.w{border-collapse:collapse;width:100%;font-size:10pt;margin:0}table.w th{background:#e2e2e2;text-align:left;padding:1mm 1.6mm}table.w td{border:.2mm solid #999;padding:1.05mm 1.6mm}table.w td:first-child{width:14mm;font-weight:700}table.w td:nth-child(3){width:52mm}table.w td:nth-child(4){width:25mm}table.w tr.k td{background:#fff6e0}table.w.m{font-size:9pt}table.w.m td{padding:.7mm 1.6mm}
.st h2{margin:4mm 0 1.5mm;font-size:14pt}.st{font-size:11.5pt}.st p{margin:1.2mm 0}.st ul,.st ol{margin:1mm 0;padding-left:6mm}.st li{margin:.8mm 0}.st table{font-size:10.5pt}'''
md=lambda t: markdown.markdown(t,extensions=['tables','sane_lists']); S=[]
def tab(n):
    if not n: return ''
    q=n.split(); r=''.join(f'<tr class="k"><td>{x}</td><td>Zdjęcie: {Z[x]}</td><td>TAK</td><td>konieczne</td></tr>' if x in Z else f'<tr class="{"k" if P[x][6] else ""}"><td>{x}</td><td>{P[x][1]}</td><td>{P[x][2]}{" "+P[x][5] if P[x][5] in("mm","szt.","Ω") and re.search("[0-9]$",P[x][2]) else ""}</td><td>{"konieczne" if P[x][6] else "pomocnicze"}</td></tr>' for x in q)
    return f'<table class="w{" m" if len(q)>8 else ""}"><tr><th>Wpisz</th><th>Co</th><th>Oczekiwane</th><th></th></tr>{r}</table>'
N=len(K)
S.append(f'''<section class="page tekst st"><h1 style="margin:0;font-size:25pt">Pomiar drukarki krok po kroku</h1>{md(f"""{N} kroków, każdy na osobnej stronie. Mierzysz drukarkę taką, jaka stoi teraz, ze starymi mocowaniami. Z Twoich wyników dopasuję cały projekt.

## Wydrukuj
`claude-work/druk/POMIARY/POMIARY_1_Male_przyrzady_do_pomiaru.3mf`: PLA, ok. 1 h 32 min, 43 g, bez podpór. Szablony belki masz z płyty PLA 1.""")}
<div class="rs"><img src="instrukcja/druk/P1_1.png" style="max-height:62mm"></div>
{md(f"""## Przygotuj
Suwmiarka z głębokościomierzem, miara stalowa 1 m, śruba M3, klucze imbusowe 2,5 / 3 / 4 mm, telefon, taśma, opaski, karton. Przydadzą się waga i miernik.

## Gdzie zapisać
- **Wyniki:** `POMIARY_OD_JAKUBA/wyniki/POMIARY_formularz.xlsx`. Wiersze są w tej samej kolejności co kroki.
- **Zdjęcia:** `POMIARY_OD_JAKUBA/zdjecia`, nazwy F1 do F10.

## Kolejność
1. **Kroki 1 do {DEM-1}:** drukarka złożona. Najpierw zdjęcia, potem pomiary.
2. **Krok {DEM}:** zdejmujesz głowicę i belkę.
3. **Kroki {DEM+1} do {N}:** pomiary po demontażu.

Zarezerwuj ok. 2 do 3 godzin. To szacunek.""")}
<div class="wr">{md("**Nie drukuj jeszcze mocowań** (PLA 2 do 12, ASA, TPU). Zmienią się po pomiarach.")}</div></section>''')
S.append(f'''<section class="page tekst st"><h1 style="margin:0;font-size:22pt">Zasady mierzenia</h1>{md("""
- **Wyłącz drukarkę, wyjmij wtyczkę i poczekaj, aż dysza i stół ostygną.**
- Lewa i prawa strona: patrzysz od przodu drukarki. Strzałka PRZÓD na rysunku pokazuje kierunek do przodu.
- Suwmiarką podawaj dwa miejsca po przecinku, miarą pół milimetra.
- Pomiar **konieczny** (żółty wiersz) zrób dwa razy. Różnica ponad 0,3 mm: zmierz trzeci raz.
- Nie da się zmierzyć? Wpisz „brak” i idź dalej.
- Wynik inny niż oczekiwany jest w porządku. Wpisz to, co widzisz, i niczego nie poprawiaj.

## Trzy chwyty, które wracają w wielu krokach

| Co mierzysz | Jak |
|---|---|
| Rozstaw dwóch otworów albo śrub | od **lewej** krawędzi jednego do **lewej** krawędzi drugiego; średnica się skraca |
| Od ścianki do środka otworu | do **bliższej** krawędzi otworu, plus połowa jego średnicy |
| Długość ponad 150 mm | miara od kreski **100 mm**, potem odejmij 100; zaczep na końcu miary ma luz |

## Jak czytać rysunki

| Na rysunku | Znaczenie |
|---|---|
| Pomarańczowe | część, którą mierzysz |
| Niebieskie | przyrząd: suwmiarka albo wydruk |
| Niebieska strzałka z numerem | wymiar i jego numer w formularzu |
| Szare | reszta drukarki |

Rysunki pochodzą z modelu CAD. Twoje stare mocowania mogą wyglądać inaczej.""")}</section>''')
for i,(t,F,pt,pu,n,uw) in enumerate(K,1):
    for f in F: assert (W/f'instrukcja/{f}.png').exists(),f
    if not n: pr='<ul class="pr">'+''.join(f'<li>{md(q)}</li>' for q in pu)+'</ul>'
    else: pr='<ol class="pr">'+''.join(f'<li>{md(q)}</li>' for q in pu)+'</ol>'
    S.append(f'<section class="page tekst"><div class="top"><span class="nr">{i}</span><h2>{t}</h2><span class="cap">{faza(i)}</span></div><div class="pot"><b class="l">Potrzebne:</b> {md(pt)}</div><div class="rs{" d" if len(F)>1 else " z" if "zdjecia" in F[0] else ""}">'+''.join(f'<img src="instrukcja/{f}.png">' for f in F)+f'</div>{pr}{f"<div class=wr>{md(uw)}</div>" if uw else ""}{tab(n)}</section>')
S.append(f'''<section class="page tekst st"><h1 style="margin:0;font-size:22pt">Koniec: odeślij wyniki</h1>{md("""
1. W formularzu sprawdź licznik „Wypełnione konieczne”. Puste żółte pole uzupełnij albo wpisz „brak”.
2. Zapisz formularz **pod tą samą nazwą**, w tym samym folderze.
3. Sprawdź, czy w folderze `zdjecia` są F1 do F10.
4. Napisz w projekcie: „pomiary gotowe”.

Po pomiarach możesz złożyć drukarkę z powrotem w odwrotnej kolejności.

## Co zrobię z wynikami
- Sprawdzę, co pasuje do nowych części, a co trzeba zmienić.
- Przeliczę uchwyty gantry, ich mocowanie do wózków, zacisk paska i resztę projektu.
- Sprawdzę kolizje i sztywność, przygotuję nowe płyty do druku i dam Ci znać.

**Belka 400 mm zmieni najwięcej.** Uchwyty gantry musiałyby wtedy sięgnąć ok. 50 mm dalej z każdej strony. To nowa konstrukcja i nowe obliczenie sztywności.

**Do potwierdzenia:** „mocowanie głowicy” rozumiem jako połączenie głowicy z wózkiem osi X i zacisk paska. Samej głowicy i mocowania BLTouch nie zmieniam.""")}</section>''')
h=W/'cache/pomiary15.html'; h.write_text(f'<!doctype html><html lang="pl"><head><meta charset="utf-8"><title>Instrukcja pomiarów</title><base href="{W.as_uri()}/"><style>{css}</style></head><body>{"".join(S)}</body></html>',encoding='utf-8')
E=re.search(r"r?'([^']*msedge\.exe)'",src).group(1).replace('\\\\','\\'); out=W/'POMIARY_INSTRUKCJA.pdf'
subprocess.run([E,'--headless','--disable-gpu','--no-pdf-header-footer','--allow-file-access-from-files',f'--user-data-dir={W/"cache/edge14"}',f'--print-to-pdf={out}',h.as_uri()],capture_output=True,timeout=300)
r=pypdf.PdfReader(str(out)); w=pypdf.PdfWriter(); w.append(r); w.compress_identical_objects(); w.add_metadata({'/Producer':'','/Creator':'','/Title':'Instrukcja pomiarów AWD CoreXY'}); w.write(str(out)); print('stron',len(r.pages),'oczekiwane',len(S),'MB %.1f'%(out.stat().st_size/1e6))
