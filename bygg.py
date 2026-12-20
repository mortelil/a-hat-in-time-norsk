"""Bygg og test fra prosjektroten med en lokal INT-mappe."""
import json, re, shutil, subprocess, sys, tempfile, zipfile
from pathlib import Path
from patch import digest, oversett

def les(par):
    if len(dict(par)) != len(par):
        raise ValueError('Duplisert ID')
    return dict(par)

def data(p):
    return json.loads(p.read_text(encoding='utf8'), object_pairs_hook=les)

def krav(ok, sted):
    if not ok:
        raise ValueError(sted)

def pakk(filer):
    with zipfile.ZipFile(patch, 'w', zipfile.ZIP_DEFLATED) as z:
        z.write('patch.py','__main__.py')
        z.writestr('data.json', json.dumps(filer, ensure_ascii=False))
    with zipfile.ZipFile(pakke, 'w', zipfile.ZIP_DEFLATED) as z:
        for f in [patch,Path('LESMEG.txt'),Path('README.md'),Path('LICENSE'),
                  Path('LICENSES/MIT.txt'),Path('LICENSES/CC0-1.0.txt')]:
            z.write(f, f.name if f==patch else str(f))
    with zipfile.ZipFile(pakke) as z:
        krav(z.testzip() is None, pakke)
    (ut/'SHA256SUMS.txt').write_text(digest(pakke.read_bytes())+'  '+pakke.name+'\n',encoding='ascii')

def test(filer):
    with tempfile.TemporaryDirectory(dir=ut) as tmp:
        root=Path(tmp)/'INT'
        for rel in filer:
            (root/rel).parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(kilde/rel,root/rel)
        for i,val in [(1,'installer'),(0,'avinstaller')]:
            subprocess.run([sys.executable,patch,val,root],check=True)
            for rel,info in filer.items():
                krav(digest((root/rel).read_bytes())==info[i],rel)

kilde=Path(sys.argv[1])
ut=Path('dist')
ut.mkdir(exist_ok=True)
patch=ut/'NorskBokmal-27202116.pyz'
pakke=ut/'a-hat-in-time-norsk-v0.1.0.zip'
tags=re.compile(r'\[[^\]]+\]|\{[^}]+\}|%[a-zA-Z0-9]+|\\[nr]')
filer={}
antall=endret=0
for rel,sha in data(Path('byggnummer.json')).items():
    raw=(kilde/rel).read_bytes()
    krav(digest(raw)==sha,rel)
    d=data((Path('tekst')/rel).with_suffix('.json'))
    linjer=raw.decode('utf-16' if raw.startswith(b'\xff\xfe') else 'cp1252').splitlines(True)
    endringer=[]
    ids=[]
    seksjon=''
    for i,line in enumerate(linjer):
        s=line.strip()
        if not s or s.startswith((';','//')):
            continue
        if s.startswith('[') and s.endswith(']'):
            seksjon=s[1:-1]
            continue
        key,en=map(str.strip,s.split('=',1))
        ident=f'{i+1} {seksjon}.{key}'
        ids.append(ident)
        nb=d[ident]
        if nb is None:
            continue
        krav(nb.strip() and nb!=en and nb.splitlines()==[nb] and not nb.endswith(('\r','\n')),ident)
        krav(tags.findall(nb)==tags.findall(en),ident)
        if len(nb)>max(40,len(en)*1.65):
            print('Sjekk lengde',rel,ident)
        endringer.append([i,line.index(en,line.index('=')+1),len(en),nb])
    krav(ids==list(d),rel)
    antall+=len(ids)
    endret+=len(endringer)
    filer[rel]=[sha,digest(oversett(raw,endringer)),endringer]
krav(len(filer)==62 and antall==3698,antall)
krav(set('æøåÆØÅ')<=set(str(filer)),'Norske tegn')
print(antall,'felt,',endret,'oversatt')
pakk(filer)
test(filer)
