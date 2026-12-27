# Instrukcja obrazkowa: dane krokow -> HTML -> PDF A4 (Edge bez okna) + INSTRUKCJA_MONTAZU.md. python instrukcja13.py
import json,os,re,subprocess,pathlib,sys,html,collections,markdown,pypdf
sys.stdout.reconfigure(encoding='utf-8'); W=pathlib.Path(__file__).parent; esc=html.escape
from tresc13 import *
from pomiar_tresc import tomd; from pomiar_css import CSS
MD=[]; HT=[]; TOC=[]; SUM=collections.Counter(); NUTS=collections.Counter()
def mm(d,L,kind):         # sruba z boku, skala 1:1
    H,D={'':({5:5,3:3,2.5:2.5}[d],{5:8.5,3:5.5,2.5:4.5}[d]),'K':({5:2.75,3:1.65,2.5:1.5}[d],{5:9.5,3:5.7,2.5:4.5}[d]),'N':({5:3,3:2,2.5:1.5}[d],{5:8.5,3:5.5,2.5:4.5}[d])}[kind]
    h=10; y=h/2; W_=H+L+.6; hd=f'<rect x=".3" y="{y-D/2}" width="{H}" height="{D}" rx=".4"/>' if kind!='K' else f'<path d="M{H+.3} {y-D/2} Q.3 {y-D/2} .3 {y} Q.3 {y+D/2} {H+.3} {y+D/2}Z"/>'
    th=''.join(f'<path d="M{H+.3+q} {y-d/2}l.4 {d}" stroke="#fff" stroke-width=".18"/>' for q in range(2,int(L),1))
    return f'<svg width="{W_}mm" height="{h}mm" viewBox="0 0 {W_} {h}"><g fill="#3f474e">{hd}<rect x="{H+.3}" y="{y-d/2}" width="{L}" height="{d}"/></g>{th}</svg>'
def nut(t):
    if t=='nakrętka M5': b='<polygon points="8.9,5 6.7,9 2.3,9 .1,5 2.3,1 6.7,1" fill="#777d84"/><circle cx="4.5" cy="5" r="2.5" fill="#fff"/>'; w=9
    elif t=='nakrętka M5 samohamowna': b='<polygon points="8.9,5 6.7,9 2.3,9 .1,5 2.3,1 6.7,1" fill="#777d84"/><circle cx="4.5" cy="5" r="3.2" fill="#5aa9e6"/><circle cx="4.5" cy="5" r="2.4" fill="#fff"/>'; w=9
    elif t.startswith('nakrętka T'): b='<rect x=".2" y="2" width="10.6" height="6" rx="1" fill="#777d84"/><circle cx="5.5" cy="5" r="2.4" fill="#fff"/>' if 'M5' in t else '<rect x=".2" y="2" width="10.6" height="6" rx="1" fill="#777d84"/><circle cx="5.5" cy="5" r="1.5" fill="#fff"/>'; w=11
    elif t.startswith('podkładka M5'): b='<circle cx="5" cy="5" r="4.9" fill="#a9b1b8"/><circle cx="5" cy="5" r="2.65" fill="#fff"/>'; w=10
    elif t.startswith('podkładka M3'): b='<circle cx="3.6" cy="5" r="3.5" fill="#a9b1b8"/><circle cx="3.6" cy="5" r="1.6" fill="#fff"/>'; w=7.2
    elif t.startswith('nakrętka M'): b='<polygon points="5.9,5 4.5,7.6 1.6,7.6 .2,5 1.6,2.4 4.5,2.4" fill="#777d84"/><circle cx="3.05" cy="5" r="1.4" fill="#fff"/>'; w=6.2
    elif t.startswith('kula'): b='<circle cx="5" cy="5" r="5" fill="#8fb6d8"/>'; w=10
    elif t.startswith('kołek'): b='<rect x="0" y="2.5" width="20" height="5" rx=".5" fill="#3f474e"/>'; w=20
    else: return ''
    return f'<svg width="{w}mm" height="10mm" viewBox="0 0 {w} 10">{b}</svg>'
key=lambda k: f'<svg width="12mm" height="10mm" viewBox="0 0 12 10"><path d="M1.5 9V2.2Q1.5 1.2 2.5 1.2H11" fill="none" stroke="#1d5fa8" stroke-width="{1.7 if k=="4" else 1.3 if k=="3" else 1}"/></svg>'
def scr(t): m=re.fullmatch(r'(K|N)?M([\d.]+)x(\d+)',t); return (m.group(1) or ''),float(m.group(2)),int(m.group(3))
nice=lambda t: {'K':t[1:]+' łeb kulisty','N':t[1:]+' niski łeb'}.get(t[0],t)
def strip(it):
    h=[]; m=[]
    for q in it:
        k=q[0]
        if k=='p': f,cod,n=q[1:]; im=f'instrukcja/mini/{os.path.basename(f)}.png'; assert (W/im).exists(),im; h.append(f'<div class="it"><img class="mi" src="{im}"><b>{n} ×</b> {esc(cod)}</div>'); m.append(f'{n} × `{os.path.basename(f)}`' + (f' ({cod})' if cod!=os.path.basename(f) else ''))
        elif k=='s':
            t,n=q[1:3]; w=q[3] if len(q)>3 else 0; kd,d,L=scr(t); SUM[t]+=n; h.append(f'<div class="it">{mm(d,L,kd)}<b>{n} ×</b> {nice(t)}'+(f'<br>podkładki: {w}' if w else '')+'</div>'); m.append(f'{n} × {nice(t)}'+(f' (podkładki: {w})' if w else ''))
        elif k=='n': t,n=q[1:]; NUTS[t]+=n; h.append(f'<div class="it">{nut(t)}<b>{n} ×</b> {t}</div>'); m.append(f'{n} × {t}')
        elif k=='k': h.append(f'<div class="it">{key(q[1])}klucz<br>{q[1].replace(".",",")} mm</div>'); m.append(f'klucz {q[1].replace(".",",")} mm')
        else: h.append(f'<div class="it tx">{esc(q[1])}</div>'); m.append(q[1])
    return '<div class="strip"><div class="sl">Potrzebne w tym kroku <span>śruby w skali 1:1</span></div>'+''.join(h)+'</div>' if it else '', 'Potrzebne: '+', '.join(m)+'.' if it else ''
pmd=lambda t: markdown.markdown(t,extensions=['tables','sane_lists','md_in_html'])
def page(inner,cls=''): HT.append(f'<section class="page {cls}">{inner}</section>')
def figs(F):
    for f in F: assert (W/f'instrukcja/{f}.png').exists(),f
    if len(F)==1: return f'<div class="fig"><img src="instrukcja/{F[0]}.png"></div>'
    return '<div class="fig two">'+''.join(f'<img src="instrukcja/{f}.png">' for f in F)+'</div>'
last=None
for ch in CZESCI:
    page(f'<div class="ch"><div class="chl">{ch["lit"]}</div><h1 id="c{ch["lit"]}">{ch["tyt"]}</h1><div class="chp">{pmd(ch["op"])}</div></div>','chap'+(' img' if ch.get('rys') else '')) if ch.get('strona') else None
    TOC.append((ch['lit'],ch['tyt'],None)); MD.append(f'\n# {ch["lit"]}. {ch["tyt"]}\n'); MD.append(ch['op']+'\n')
    for st in ch['kroki']:
        if st[0]=='tekst':
            _,tyt,md=st; TOC.append(('',tyt,f'x{len(HT)}')); page(f'<div class="top" id="x{len(HT)}"><span class="cap">{ch["lit"]}. {ch["tyt"]}</span></div><h2>{tyt}</h2><div class="txt">{pmd(md)}</div>','tekst'); MD.append(f'\n## {tyt}\n\n{tomd(md) if ch["lit"]=="M" else md}\n'); continue
        nr,tyt,F,it,tx,wa=st; h,m=strip(it); idn=f'k{nr}'
        TOC.append((nr,tyt,idn))
        page(f'<div class="top" id="{idn}"><span class="nr">{nr}</span><h2>{tyt}</h2><span class="cap">{ch["lit"]}. {ch["tyt"]}</span></div>{h}{figs(F)}<div class="tx1">{pmd(tx)}</div>'+(f'<div class="warn"><b>!</b><div>{pmd(wa)}</div></div>' if wa else ''))
        MD.append(f'\n## {nr}. {tyt}\n\n'+(m+'\n\n' if m else '')+'\n'.join(f'![](instrukcja/{f}.png)' for f in F)+f'\n\n{tx}\n'+(f'\n> **Uwaga:** {wa}\n' if wa else ''))
err=[(k,SUM[k],v) for k,v in RAZEM.items() if SUM[k]!=v]+[(k,v,'brak w tabeli') for k,v in SUM.items() if k not in RAZEM]+[(k,NUTS[k],v) for k,v in RAZEM_N.items() if NUTS[k]!=v]
print('suma srub zgodna z lista' if not err else ('BLAD SUM',err),dict(SUM),dict(NUTS))
toc='<div class="toc">'+''.join(f'<p class="t1">{n}. {t}</p>' if i is None else f'<p><a href="#{i}"><b>{n}</b> {t}</a></p>' for n,t,i in TOC)+'</div>'
H0=f'''<section class="page okl"><h1>Drukarka AWD CoreXY</h1><p class="sub">Montaż, druk części i serwis krok po kroku. Wersja części V3, etap 14</p><img src="instrukcja/00_calosc.png"><div class="tx1">{pmd(OKLADKA)}</div></section><section class="page tekst"><h2>Spis kroków</h2>{toc}</section>'''
css='''@page{size:210mm 297mm;margin:0}*{box-sizing:border-box}body{margin:0;font:10.5pt/1.36 "Segoe UI",Arial,sans-serif;color:#111;counter-reset:p}
.page{width:210mm;height:296.8mm;padding:10mm 12mm 13mm;position:relative;break-after:page;overflow:hidden;counter-increment:p}.page:after{content:"AWD CoreXY V3, etap 14   |   " counter(p);position:absolute;bottom:5mm;left:0;right:0;text-align:center;font-size:8pt;color:#555}
.top{display:flex;align-items:center;gap:4mm;border-bottom:.7mm solid #111;padding-bottom:1.5mm;margin-bottom:3mm}.nr{font:700 23pt "Segoe UI";background:#111;color:#fff;padding:0 3.5mm;border-radius:1.5mm;line-height:1.25}.top h2{margin:0;font-size:16pt;flex:1;line-height:1.15}.cap{font-size:8.5pt;color:#444;text-align:right;max-width:46mm}
.strip{border:.5mm solid #1d5fa8;border-radius:2mm;padding:1.5mm 2.5mm 1.5mm;display:flex;flex-wrap:wrap;gap:1.5mm 5mm;align-items:flex-end;margin-bottom:3mm}.sl{width:100%;font-weight:700;color:#1d5fa8;font-size:9pt}.sl span{font-weight:400;color:#444}.it{text-align:center;font-size:8.6pt;line-height:1.2;max-width:52mm}.it svg{display:block;margin:0 auto .6mm}.mi{width:19mm;height:19mm;display:block;margin:0 auto;object-fit:contain}.tx{max-width:46mm;border:.3mm solid #aaa;border-radius:1mm;padding:1mm 1.6mm}
.fig{text-align:center;margin:0 0 3mm}.fig img{width:186mm;max-height:158mm;object-fit:contain}.fig.two{display:flex;gap:2mm}.fig.two img{width:92mm}
.tx1{font-size:12pt;line-height:1.4}.tx1 p{margin:0 0 1.5mm}.tx1 ul,.tx1 ol{margin:0 0 1mm;padding-left:6mm}.tx1 table{font-size:9.5pt}
.warn{display:flex;gap:3mm;border:.8mm solid #c0392b;border-radius:2mm;padding:1.5mm 3mm;margin-top:2mm;font-size:11pt;align-items:center;background:#fdf1ef}.warn>b{font-size:22pt;color:#c0392b;line-height:1}.warn p{margin:.5mm 0}
table{border-collapse:collapse;width:100%;margin:1mm 0 3mm;font-size:9pt}th,td{border:.25mm solid #777;padding:.7mm 1.5mm;text-align:left;vertical-align:top;overflow-wrap:anywhere}th{background:#e4e4e4}h1{font-size:25pt;margin:0}h2{font-size:15pt;margin:0 0 2mm}h3{font-size:11.5pt;margin:3mm 0 1mm}.txt{font-size:10pt}.txt p{margin:0 0 1.6mm}.txt ul,.txt ol{margin:0 0 2mm;padding-left:6mm}code{font:8.8pt Consolas,monospace;background:#f1f1f1}
.toc{columns:3;font-size:8.6pt;column-gap:5mm}.toc p{margin:.35mm 0}.t1{font-weight:700;font-size:10pt;margin-top:2mm!important;break-after:avoid}.toc a{color:#111;text-decoration:none}.okl{text-align:center}.okl img{width:186mm}.okl .tx1{text-align:left;font-size:11pt}.sub{font-size:13pt;margin:1mm 0 3mm}
.gal{display:flex;flex-wrap:wrap;gap:1.2mm}.gal div{width:29.9mm;text-align:center;font-size:6.9pt;line-height:1.15;overflow-wrap:anywhere;border:.2mm solid #bbb;border-radius:1mm;padding:.6mm}.gal img{width:20mm;height:20mm}.sk{display:flex;flex-wrap:wrap;gap:3mm 7mm;align-items:flex-end}.sk div{text-align:center;font-size:9pt}.sk svg{display:block;margin:0 auto}
.dr{display:flex;gap:4mm}.im2{width:112mm;display:block;flex:none}.im2 img{width:74mm!important;display:block;margin:0 auto}.dr>div{flex:1;min-width:0;overflow-wrap:anywhere}.dr>p{margin:0;flex:none}.dr img{flex:none;width:108mm;object-fit:contain;align-self:flex-start}'''
css+=CSS; HTML=H0+''.join(HT)
def gal(m):
    o=[]; a,b=map(int,m.group(1).split('-'))
    for f,cod,n in GALERIA[a:b]: o.append(f'<div><img src="instrukcja/mini/{os.path.basename(f)}.png"><br><b>{esc(cod)}</b>{" ×"+str(n) if n>1 else ""}</div>')
    return '<div class="gal">'+''.join(o)+'</div>'
HTML=re.sub(r'<p>@@GALERIA(.*?)@@</p>',gal,HTML)
sk='<div class="sk">'+''.join(f'<div>{mm(*(lambda q:(q[1],q[2],q[0]))(scr(t)))}{nice(t)}<br><b>{n} szt.</b></div>' for t,n in RAZEM.items())+''.join(f'<div>{nut(t)}{t}</div>' for t in('nakrętka M5','nakrętka M5 samohamowna','nakrętka T M5','podkładka M5','podkładka M3','kula Ø10','kołek Ø5×20'))+'</div>'
rul='<svg width="180mm" height="12mm" viewBox="0 0 180 12">'+''.join(f'<path d="M{i+.2} 0v{6 if i%10==0 else 4 if i%5==0 else 2.5}" stroke="#111" stroke-width=".2"/>' for i in range(0,171))+''.join(f'<text x="{i}" y="10" font-size="3">{i}</text>' for i in range(0,171,10))+'</svg>'
HTML=HTML.replace('<p>@@SKALA@@</p>',sk).replace('<p>@@LINIJKA@@</p>',rul); assert '@@' not in HTML
H=W/'cache'/'instrukcja13.html'; H.write_text(f'<!doctype html><html lang="pl"><head><meta charset="utf-8"><base href="{W.as_uri()}/"><title>AWD CoreXY: montaż</title><style>{css}</style></head><body>{HTML}</body></html>',encoding='utf-8')
T=W/'cache'/'instr13_tmp.pdf'; subprocess.run([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe','--headless','--disable-gpu','--no-pdf-header-footer',f'--user-data-dir={W/"cache"/"edge_tmp"}',f'--print-to-pdf={T}',H.as_uri()],check=True,capture_output=True,timeout=300)
w=pypdf.PdfWriter(clone_from=pypdf.PdfReader(str(T))); w.metadata=None; w.add_metadata({'/Title':'AWD CoreXY: montaż, druk i serwis, V3'}); w.write(str(W/'INSTRUKCJA_MONTAZU.pdf'))
md='# Drukarka AWD CoreXY: montaż, druk części i serwis\n\nWersja obrazkowa: `INSTRUKCJA_MONTAZU.pdf`. Ten plik ma tę samą treść.\n\n![](instrukcja/00_calosc.png)\n\n'+OKLADKA+'\n'+'\n'.join(MD)
md=re.sub('@@GALERIA.*?@@','Miniatury wszystkich części są w PDF.',md).replace('@@SKALA@@','Rysunki śrub w skali 1:1 są w PDF.').replace('@@LINIJKA@@',''); md=re.sub(r'<div class="dr" markdown="1">.*?src="([^"]+)".*?<div markdown="1">','![](\\1)\n\n',md,flags=re.S).replace('</div></div>','')
(W/'INSTRUKCJA_MONTAZU.md').write_text(md,encoding='utf-8')
r=pypdf.PdfReader(str(W/'INSTRUKCJA_MONTAZU.pdf')); print('stron',len(r.pages),'oczekiwane',len(HT)+2,'MB %.1f'%((W/'INSTRUKCJA_MONTAZU.pdf').stat().st_size/1e6),r.pages[0].mediabox)
