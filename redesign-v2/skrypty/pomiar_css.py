CSS='''.wr{border:.8mm solid #c0392b;border-radius:2mm;background:#fdf1ef;padding:1.5mm 3mm;margin:2mm 0;font-size:11pt}.wr p{margin:0}
.fg{text-align:center;margin:1mm 0 2mm}.fg img{max-width:186mm;max-height:112mm;object-fit:contain}  .fg.s{margin:.5mm 0 1mm}.fg.s img{max-height:72mm;max-width:150mm}.fg.n2{display:flex;gap:2mm;justify-content:center}.fg.n2 img{width:92mm;max-height:92mm}
table.pm{font-size:9.6pt}table.pm td{padding:1.05mm 1.5mm}table.pm td:nth-child(1){white-space:nowrap;width:15mm}table.pm td:nth-child(3){width:27mm}table.pm td:nth-child(4){width:38mm}table.pm td.po{width:34mm;text-align:right;color:#777;font-size:8pt;background:#fff}table.pm tr.k td{background:#fff6e0}table.pm tr.k td.po{background:#fff;border:.6mm solid #d07a00}
table.ark{font-size:8.6pt}table.ark td{padding:.95mm 1.3mm}table.ark td:nth-child(3){width:43mm}table.ark td:nth-child(4){width:27mm}table.ark td:nth-child(5){width:38mm}
.ob{display:flex;gap:4mm}.ob p{margin:0}.ob img{width:112mm;flex:none}.ob>div{flex:1}'''
import re
def tomd(t):
    def tb(m):
        R=re.findall(r'<tr[^>]*>(.*?)</tr>',m.group(0),re.S); o=[]
        for i,x in enumerate(R):
            c=[re.sub(r'<[^>]+>','',re.sub(r'</?b>','**',q)).strip() for q in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>',x,re.S)]; o.append('| '+' | '.join(c)+' |'); 
            if i==0: o.append('|'+'---|'*len(c))
        return '\n\n'+'\n'.join(o)+'\n\n'
    t=re.sub(r'<table.*?</table>',tb,t,flags=re.S); t=re.sub(r'<img src="([^"]+)">',r'![](\1)',t); t=re.sub(r'<div class="fg[^>]*>(.*?)</div>',lambda m:'\n'+m.group(1).replace(')![',')\n![')+'\n',t,flags=re.S); t=re.sub(r'<div class="wr">(.*?)</div>',r'> \1',t,flags=re.S); t=re.sub(r'</?div[^>]*>','',t); return re.sub(r'\n{3,}','\n\n',t)
