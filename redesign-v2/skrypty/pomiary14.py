# POMIARY_STANU_OBECNEGO.pdf i .md. python pomiary14.py (po pomiary_lista.py i rysunki14.py)
import re,subprocess,pathlib,sys,markdown,pypdf,html
sys.stdout.reconfigure(encoding='utf-8'); from pomiar_tresc import *
W=pathlib.Path(__file__).parent; css=re.search(r"css='''(.*?)'''",(W/'instrukcja13.py').read_text(encoding='utf-8'),re.S).group(1); css=re.sub(r'AWD CoreXY V3, etap \d+','AWD CoreXY, pomiar stanu obecnego, etap 14',css)
from pomiar_css import CSS
pmd=lambda t: markdown.markdown(re.sub(r'<div class="(wr|ob)">','<div class="\\1" markdown="1">',t).replace('"><div>\n','"><div markdown="1">\n'),extensions=['tables','sane_lists','md_in_html'])
P=[]
def page(t,b): P.append(f'<section class="page tekst"><div class="top"><h2>{t}</h2><span class="cap">Pomiar stanu obecnego</span></div><div class="txt">{pmd(b)}</div></section>')
P.append(f'<section class="page okl"><h1>Pomiar obecnej drukarki</h1><p class="sub">Instrukcja pomiarowa przed dopasowaniem projektu, etap 14</p><img src="instrukcja/pom_01_rama.png" style="width:130mm"><div class="tx1">{pmd("**Zmierz to, co stoi teraz**, ze starymi mocowaniami. Do każdego pomiaru jest rysunek, gdzie przyłożyć przyrząd, wartość oczekiwana i miejsce na wynik."+chr(10)+chr(10)+"Na końcu jest formularz na wszystkie wartości. Jest też osobno jako `POMIARY_formularz.csv` i `.pdf`. **Mocowania drukuj dopiero, gdy projekt będzie dopasowany do Twoich wyników.**"+chr(10)+chr(10)+"Rysunki pochodzą z modelu CAD. Twoja drukarka może się od niego różnić, dlatego ją mierzymy.")}</div></section>')
for t,b,i in S: page(t,b)
I0=len(P); n=28
for a in range(0,len(L),n): page(f'Formularz, część {a//n+1}',arkusz(a,a+n))
page('Formularz: zdjęcia i uwagi',zdjecia()); I1=len(P)
page(KON[0],KON[1])
(W/'cache/pomiary.html').write_text(f'<!doctype html><html lang="pl"><head><meta charset="utf-8"><title>Pomiar obecnej drukarki</title><base href="{W.as_uri()}/"><style>{css}{CSS}</style></head><body>{"".join(P)}</body></html>',encoding='utf-8')
src=(W/'instrukcja13.py').read_text(encoding='utf-8'); E=re.search(r"r?'([^']*msedge\.exe)'",src).group(1).replace('\\\\','\\')
out=W/'POMIARY_STANU_OBECNEGO.pdf'; subprocess.run([E,'--headless','--disable-gpu','--no-pdf-header-footer','--allow-file-access-from-files',f'--user-data-dir={W/"cache/edge14"}',f'--print-to-pdf={out}',(W/'cache/pomiary.html').as_uri()],capture_output=True,timeout=300)
r=pypdf.PdfReader(str(out)); w=pypdf.PdfWriter(); w.append(r); w.compress_identical_objects(); w.add_metadata({'/Producer':'','/Creator':'','/Title':'Pomiar obecnej drukarki'}); w.write(str(out)); print('stron',len(r.pages),'oczekiwane',len(P),'MB %.1f'%(out.stat().st_size/1e6))
f=pypdf.PdfWriter(); [f.add_page(r.pages[i]) for i in range(I0,I1)]; f.compress_identical_objects(); f.add_metadata({'/Producer':'','/Creator':'','/Title':'Formularz pomiarow'}); f.write(str(W/'POMIARY_formularz.pdf')); print('formularz stron',I1-I0)
# markdown: tabele HTML -> md, rysunki -> ![]
(W/'POMIARY_STANU_OBECNEGO.md').write_text('# Pomiar obecnej drukarki (etap 14)\n\nTo samo co POMIARY_STANU_OBECNEGO.pdf. Arkusz do wpisania: POMIARY_formularz.csv albo POMIARY_formularz.pdf. Kropka ● = pomiar konieczny.\n\n'+'\n\n'.join(f'## {t}\n\n{tomd(b)}' for t,b,i in S+[KON])+'\n',encoding='utf-8')
