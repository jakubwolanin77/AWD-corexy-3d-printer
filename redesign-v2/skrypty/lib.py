import Part, json, os
W=r"D:\3d printer CoreXY\claude-work"
R=[r for r in json.load(open(os.path.join(W,"inventory_all.json"),encoding='utf-8')) if os.path.exists(os.path.join(W,"cache",r['name']+".brp"))]
def shp(r):
    s=Part.Shape(); s.importBrep(os.path.join(W,"cache",r['name']+".brp")); return s
