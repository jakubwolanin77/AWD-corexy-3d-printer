# Dopisuje do projektow 3MF liste ustawien roznych od fabrycznych (Studio pokaze je na pomaranczowo) i sprawdza dane prywatne.
import zipfile,json,glob,os,re,sys
sys.stdout.reconfigure(encoding='utf-8'); SKIP={'from','inherits','name','print_settings_id','version'}; D={}
for f in glob.glob('druk/profile/*.json'): j=json.load(open(f,encoding='utf-8')); D[j['name']]=[k for k in j if k not in SKIP]
bad=0
for f in sorted(glob.glob('druk/*/*.3mf')):
    z=zipfile.ZipFile(f); c=json.loads(z.read('Metadata/project_settings.config')); d=D[c['print_settings_id']]+(['enable_support'] if c['enable_support']=='1' else [])
    want=[';'.join(sorted(d)),'','']
    if c['different_settings_to_system']!=want:
        c['different_settings_to_system']=want; t=f+'.tmp'
        with zipfile.ZipFile(t,'w',zipfile.ZIP_DEFLATED) as o:
            for i in z.infolist(): o.writestr(i,json.dumps(c,indent=4,ensure_ascii=False) if i.filename=='Metadata/project_settings.config' else z.read(i),zipfile.ZIP_DEFLATED)
        z.close(); os.replace(t,f)
    z=zipfile.ZipFile(f)
    for n in z.namelist():
        t=z.read(n)
        for m in set(re.findall(rb'(?i)(?:c:.{0,3}users|[cd]:[\\/][a-z0-9]|claude-work|'+os.environ['USERNAME'].encode()+rb'\b|file://|@gmail|dev_id|access_code|serial_?n|token|print_host)',t)): bad+=1; print('PRYWATNE?',f,n,m)
print('plikow',len(glob.glob('druk/*/*.3mf')),'trafien',bad)
