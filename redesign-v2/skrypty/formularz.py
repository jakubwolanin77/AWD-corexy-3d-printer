# POMIARY_formularz.xlsx z pomiar_kroki.py i pomiary_lista.py (zapis wprost w formacie xlsx, bez dodatkowych bibliotek) oraz czytnik dla przebuduj.py
import zipfile,re,html,sys
from xml.etree import ElementTree as ET
from pomiar_kroki import K,L,ZDJ,LISTY,faza
KOL=['Krok','Nr','Co zmierzyć','Czym','Oczekiwane','ZMIERZONE','Jedn.','Konieczne','Uwagi']; SZ=[6,7,46,17,24,17,8,11,30]; HR=5
def zapisz(out,wart={}):
    P={r[0]:r for r in L}; Z=dict(ZDJ); R=[]; DV=[]; mer=[]
    E=lambda t: html.escape(str(t),quote=False)
    def c(ref,t,s): return f'<c r="{ref}" s="{s}" t="inlineStr"><is><t xml:space="preserve">{E(t)}</t></is></c>' if t!='' else f'<c r="{ref}" s="{s}"/>'
    def row(n,v,st,h): R.append(f'<row r="{n}" ht="{h}" customHeight="1">'+''.join(c('ABCDEFGHI'[i]+str(n),t,s) for i,(t,s) in enumerate(zip(v,st)))+'</row>')
    B=[]; n=HR; lp=0
    for i,k in enumerate(K,1):
        n+=1; B.append((n,[f'KROK {i}',"",k[0]+('' if k[4] else ': bez pomiaru, opis w instrukcji'),'','','','','',faza(i)],[2]*9,20)); 
        for nr in k[4].split():
            n+=1; lp+=1
            if nr in P: q=P[nr]; v=[i,nr,q[1],q[7],q[2],wart.get(nr,('',''))[0],q[5],'TAK' if q[6] else 'pomocnicze',wart.get(nr,('',''))[1]]; kon=q[6]
            else: v=[i,nr,'Zdjęcie: '+Z[nr],'telefon','TAK, gdy zrobione',wart.get(nr,('',''))[0],'','TAK',wart.get(nr,('',''))[1]]; kon=True
            a,b=(5,6) if kon else (3,4); B.append((n,v,[a,a,a,a,a,b,a,a,7],31 if len(v[2])>46 or len(v[4])>25 or len(v[3])>17 else 19))
            if nr in LISTY: DV.append((n,LISTY[nr]))
    n+=1; B.append((n,['UWAGI','','Co jeszcze wygląda inaczej niż na rysunkach:','','','','','',''],[2]*9,20))
    for _ in range(4): n+=1; B.append((n,['','UWAGI' if _==0 else '',wart.get('UWAGI',('',''))[0] if _==0 else '','','','','','',''],[7]*9,24)); mer.append(f'C{n}:I{n}')
    row(1,['Formularz pomiarów, drukarka AWD CoreXY']+['']*8,[1]+[0]*8,26)
    row(2,['Wypełnij tylko kolumnę ZMIERZONE i ewentualnie Uwagi. Kolejność jest taka jak kroki w POMIARY_INSTRUKCJA.pdf.']+['']*8,[8]+[0]*8,17)
    row(3,['Milimetry, przecinek albo kropka. Pomiar niemożliwy: wpisz „brak”. Pola z listą: kliknij strzałkę; możesz też wpisać własną wartość.']+['']*8,[8]+[0]*8,17)
    kon=sum(1 for b in B if b[1][7]=='TAK'); wyp=sum(1 for b in B if b[1][7]=='TAK' and b[1][5])
    R.append(f'<row r="4" ht="18" customHeight="1"><c r="A4" s="9" t="str"><f>"Wypełnione konieczne: "&amp;COUNTIFS(H{HR+1}:H{n},"TAK",F{HR+1}:F{n},"?*")&amp;" z {kon}"</f><v>Wypełnione konieczne: {wyp} z {kon}</v></c></row>')
    row(HR,KOL,[10]*9,20)
    for b in B: row(*b)
    f=lambda i,sz=10,b=0,col='FF111111': f'<font>{"<b/>" if b else ""}<sz val="{sz}"/><color rgb="{col}"/><name val="Calibri"/></font>'
    fonts=[f(0),f(1,17,1),f(2,11,1,'FFFFFFFF'),f(3,12,1,'FF0B5394'),f(4,10,1),f(5,11)]; fill=lambda c_: f'<fill><patternFill patternType="solid"><fgColor rgb="{c_}"/></patternFill></fill>'
    fills=['<fill><patternFill patternType="none"/></fill>','<fill><patternFill patternType="gray125"/></fill>',fill('FF3F474E'),fill('FFFFF6E0'),fill('FFFFFFFF'),fill('FFE2E2E2')]
    br=lambda s,c_: '<border>'+''.join(f'<{q} style="{s}"><color rgb="{c_}"/></{q}>' for q in('left','right','top','bottom'))+'<diagonal/></border>'
    bord=['<border><left/><right/><top/><bottom/><diagonal/></border>',br('thin','FFAAAAAA'),br('medium','FFD07A00'),br('medium','FF0B5394')]
    WR=' wrapText="1"'; CE=' horizontal="center"'
    x=lambda fo,fi,bo,w=1,ce=0,unl=0: f'<xf numFmtId="49" fontId="{fo}" fillId="{fi}" borderId="{bo}" xfId="0" applyNumberFormat="1" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment vertical="center"'+(WR if w else '')+(CE if ce else '')+'/></xf>'
    xf=[x(0,0,0,0),x(1,0,0,0),x(2,2,0,0),x(0,0,1),x(3,4,3,1,1),x(0,3,1),x(3,4,2,1,1),x(0,4,1),x(0,0,0,0),x(3,0,0,0).replace('numFmtId="49"','numFmtId="0"'),x(4,5,1,1,1)]
    styles='<?xml version="1.0" encoding="UTF-8" standalone="yes"?><styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'+f'<fonts count="{len(fonts)}">{"".join(fonts)}</fonts><fills count="{len(fills)}">{"".join(fills)}</fills><borders count="{len(bord)}">{"".join(bord)}</borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="{len(xf)}">{"".join(xf)}</cellXfs><cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>'
    # listy: wartosci z przecinkiem nie moga byc wpisane wprost, dlatego lezace w ukrytym arkuszu
    ul=[]; [ul.append(v) for _,v in DV if v not in ul]; col=lambda i: chr(65+i)
    sh2=''.join(f'<row r="{r+1}">'+''.join(c(col(i)+str(r+1),v[r],0) for i,v in enumerate(ul) if r<len(v))+'</row>' for r in range(max(map(len,ul))))
    dv=''.join(f'<dataValidation type="list" allowBlank="1" showInputMessage="1" showErrorMessage="0" promptTitle="Lista" prompt="Wybierz albo wpisz własną wartość" sqref="F{r}"><formula1>Listy!${col(ul.index(v))}$1:${col(ul.index(v))}${len(v)}</formula1></dataValidation>' for r,v in DV)
    X='<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'; NS='xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
    sh=f'{X}<worksheet {NS}><sheetPr><pageSetUpPr fitToPage="1"/></sheetPr><dimension ref="A1:I{n}"/><sheetViews><sheetView showGridLines="0" tabSelected="1" workbookViewId="0"><pane ySplit="{HR}" topLeftCell="A{HR+1}" activePane="bottomLeft" state="frozen"/><selection pane="bottomLeft" activeCell="F{HR+2}" sqref="F{HR+2}"/></sheetView></sheetViews><sheetFormatPr defaultRowHeight="15"/><cols>'+''.join(f'<col min="{i+1}" max="{i+1}" width="{w}" customWidth="1"/>' for i,w in enumerate(SZ))+f'</cols><sheetData>{"".join(R)}</sheetData><mergeCells count="{len(mer)}">'+''.join(f'<mergeCell ref="{q}"/>' for q in mer)+f'</mergeCells><dataValidations count="{len(DV)}">{dv}</dataValidations><printOptions horizontalCentered="1"/><pageMargins left=".4" right=".4" top=".45" bottom=".55" header=".2" footer=".25"/><pageSetup paperSize="9" orientation="landscape" fitToWidth="1" fitToHeight="0"/><headerFooter><oddFooter>&amp;CFormularz pomiarów AWD CoreXY, strona &amp;P z &amp;N</oddFooter></headerFooter><ignoredErrors><ignoredError sqref="A1:I{n}" numberStoredAsText="1"/></ignoredErrors></worksheet>'
    wb=f'{X}<workbook {NS}><bookViews><workbookView activeTab="0"/></bookViews><sheets><sheet name="Pomiary" sheetId="1" r:id="rId1"/><sheet name="Listy" sheetId="2" state="hidden" r:id="rId2"/></sheets><definedNames><definedName name="_xlnm.Print_Area" localSheetId="0">Pomiary!$A$1:$I${n}</definedName><definedName name="_xlnm.Print_Titles" localSheetId="0">Pomiary!${HR}:${HR}</definedName></definedNames></workbook>'
    T='http://schemas.openxmlformats.org/officeDocument/2006/relationships'; PR='http://schemas.openxmlformats.org/package/2006/relationships'; CT='application/vnd.openxmlformats-officedocument.spreadsheetml'
    F={'[Content_Types].xml':f'{X}<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="{CT}.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="{CT}.worksheet+xml"/><Override PartName="/xl/worksheets/sheet2.xml" ContentType="{CT}.worksheet+xml"/><Override PartName="/xl/styles.xml" ContentType="{CT}.styles+xml"/></Types>',
     '_rels/.rels':f'{X}<Relationships xmlns="{PR}"><Relationship Id="rId1" Type="{T}/officeDocument" Target="xl/workbook.xml"/></Relationships>','xl/workbook.xml':wb,
     'xl/_rels/workbook.xml.rels':f'{X}<Relationships xmlns="{PR}"><Relationship Id="rId1" Type="{T}/worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="{T}/worksheet" Target="worksheets/sheet2.xml"/><Relationship Id="rId3" Type="{T}/styles" Target="styles.xml"/></Relationships>',
     'xl/worksheets/sheet1.xml':sh,'xl/worksheets/sheet2.xml':f'{X}<worksheet {NS}><sheetData>{sh2}</sheetData></worksheet>','xl/styles.xml':styles}
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
        for k,v in F.items(): ET.fromstring(v.encode()); z.writestr(zipfile.ZipInfo(k,(2026,1,1,0,0,0)),v,zipfile.ZIP_DEFLATED)
    return lp,kon,len(DV)
def czytaj(f):
    """{nr:(zmierzone,uwagi)}; dziala tez po zapisaniu przez Excela"""
    N='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'; tx=lambda e: ''.join(t.text or '' for t in e.iter(N+'t'))
    with zipfile.ZipFile(f) as z:
        ss=[tx(e) for e in ET.fromstring(z.read('xl/sharedStrings.xml'))] if 'xl/sharedStrings.xml' in z.namelist() else []
        o={}
        for r in ET.fromstring(z.read('xl/worksheets/sheet1.xml')).iter(N+'row'):
            C={}
            for c in r.iter(N+'c'):
                v=c.find(N+'v'); t=c.get('t'); C[re.match('[A-Z]+',c.get('r')).group()]=(ss[int(v.text)] if t=='s' and v is not None else tx(c) if t=='inlineStr' else v.text if v is not None else '').strip()
            nr=C.get('B','')
            if nr=='UWAGI': o[nr]=(C.get('C',''),'')
            elif re.fullmatch(r'[MF]\d+[a-f]?',nr): o[nr]=(C.get('F',''),C.get('I',''))
    return o
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8'); print('wierszy %d, koniecznych %d, list %d'%zapisz('POMIARY_formularz.xlsx')); o=czytaj('POMIARY_formularz.xlsx'); print('odczyt',len(o),'niepuste',sum(any(v) for v in o.values()))
