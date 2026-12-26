# INSTRUKCJA_MONTAZU.md -> PDF A4 (Edge bez okna). python pdf_instrukcja.py
import markdown,re,subprocess,os,pathlib,pypdf,sys
sys.stdout.reconfigure(encoding='utf-8'); W=pathlib.Path(__file__).parent; s=(W/'INSTRUKCJA_MONTAZU.md').read_text(encoding='utf-8')
i=s.index('## Zanim zaczniesz'); s=s[:i]+'![](raport/widoki_final/01_izo_przod.png)\n\n[TOC]\n\n'+s[i:]
h=markdown.markdown(s,extensions=['tables','toc','sane_lists'],extension_configs={'toc':{'toc_depth':'1-2'}})
h=re.sub(r'<p><img alt="" src="([^"]+)" ?/?></p>',r'<div class="fig"><img src="\1"></div>',h)
css='''@page{size:A4;margin:13mm 14mm 15mm;@bottom-center{content:"AWD CoreXY, montaż i serwis, V3    " counter(page) " / " counter(pages);font:8pt Arial;color:#444}}
body{font:9.6pt/1.38 "Segoe UI",Arial,sans-serif;color:#111;margin:0}h1{font-size:19pt;margin:0 0 6pt;border-bottom:2pt solid #111;break-before:page}h1:first-child{break-before:auto}
h2{font-size:13pt;margin:13pt 0 4pt;break-after:avoid}h1+h2{margin-top:6pt}.fig{text-align:center;break-inside:avoid;break-after:avoid;margin:3pt 0 5pt}.fig img{width:160mm;border:.6pt solid #999;max-height:118mm;object-fit:contain}
p,ul,ol{margin:3pt 0 5pt}li{margin:1.4pt 0}table{border-collapse:collapse;width:100%;margin:4pt 0 7pt;font-size:8.7pt}th,td{border:.6pt solid #777;padding:2pt 4pt;text-align:left;vertical-align:top}th{background:#e4e4e4}tr{break-inside:avoid}thead{display:table-header-group}
code{font:8.6pt Consolas,monospace;background:#f1f1f1}.toc{columns:2;font-size:9pt;break-after:page}.toc ul{list-style:none;padding-left:8pt;margin:0}.toc a{color:#111;text-decoration:none}'''
H=W/'cache'/'instrukcja.html'; H.write_text(f'<!doctype html><html lang="pl"><head><meta charset="utf-8"><base href="{W.as_uri()}/"><title>AWD CoreXY: montaż i serwis</title><style>{css}</style></head><body>{h}</body></html>',encoding='utf-8')
T=W/'cache'/'instr_tmp.pdf'; subprocess.run([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe','--headless','--disable-gpu','--no-pdf-header-footer',f'--user-data-dir={W/"cache"/"edge_tmp"}',f'--print-to-pdf={T}',H.as_uri()],check=True,capture_output=True,timeout=120)
r=pypdf.PdfReader(str(T)); w=pypdf.PdfWriter(clone_from=r); w.metadata=None; w.add_metadata({'/Title':'AWD CoreXY: montaż i serwis, V3'}); w.write(str(W/'INSTRUKCJA_MONTAZU.pdf'))
r=pypdf.PdfReader(str(W/'INSTRUKCJA_MONTAZU.pdf')); t=''.join(p.extract_text() for p in r.pages); b=(W/'INSTRUKCJA_MONTAZU.pdf').read_bytes()
im=sum(len(p.images) for p in r.pages); print('stron',len(r.pages),'obrazow',im,'w tekscie',s.count('![]('),'MB %.1f'%(len(b)/1e6),'meta',dict(r.metadata),'pl znaki',{c:t.count(c) for c in 'ąćęłńóśźż'},'prywatne',[q for q in(os.environ.get('USERNAME','?'),'file:///') if q.lower().encode() in b.lower() or q.lower() in t.lower()])
