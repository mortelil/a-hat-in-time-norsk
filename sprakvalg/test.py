"""Kjør fra utpakket testpakke med stien til ren Localization."""
import json, re, shutil, subprocess, sys, tempfile
from pathlib import Path
from hashlib import sha256

her=Path(__file__).resolve().parent
kilde=Path(sys.argv[1]).resolve()
def summer(rot):
    return {p.relative_to(rot):sha256(p.read_bytes()).hexdigest() for p in rot.rglob('*') if p.is_file()}

def les(raw):
    return raw.decode('utf-16' if raw.startswith(b'\xff\xfe') else 'cp1252')

with tempfile.TemporaryDirectory(dir=her) as tmp:
    rot=Path(tmp)
    loc=rot/'HatinTimeGame/Localization'
    if (kilde/"NOB").exists(): raise SystemExit("Bruk en ren Localization uten NOB")
    shutil.copytree(kilde,loc)
    for f in ('velg.py','NorskBokmal.uc','data.json'):
        shutil.copyfile(her/f,rot/f)
    def kjør(*valg,feil=False):
        r=subprocess.run([sys.executable,rot/'velg.py',rot,*valg],text=True,capture_output=True)
        assert bool(r.returncode)==feil,(valg,r.stdout,r.stderr)
        return r.stdout.strip()
    original=summer(loc)
    assert kjør('vis')=='English'
    m=loc/'INT/menus.int'
    raw=m.read_bytes()
    m.write_bytes(raw+b'!')
    kjør('installer',feil=True)
    assert not (loc/'NOB').exists()
    m.write_bytes(raw)
    kjør('mod')
    kjør('installer')
    kjør('installer',feil=True)
    nob=loc/'NOB'
    assert summer(nob)==summer(rot/'NorskBokmal/Localization/NOB')
    manifest=json.loads((rot/'data.json').read_text())
    assert len(summer(nob))==len(manifest)==62
    tekst=''
    for fil,(_,etter,rows) in manifest.items():
        data=(nob/fil).with_suffix('.nob').read_bytes()
        assert data.startswith(b'\xff\xfe') and sha256(data).hexdigest()==etter
        a=les((loc/'INT'/fil).read_bytes()).splitlines(True)
        b=les(data).splitlines(True)
        tekst+=les(data)
        for i,start,n,t in rows:
            assert re.findall(r'\[.*?\]|\{.*?\}|%\w+|\\[rn]',a[i][start:start+n])==re.findall(r'\[.*?\]|\{.*?\}|%\w+|\\[rn]',t)
            a[i]=a[i][:start]+t+a[i][start+n:]
        assert ''.join(a)==''.join(b),fil
    assert set('æøåÆØÅ')<=set(tekst)
    assert 'Item_Language_Title = Språk' in les((nob/'menus.nob').read_bytes())
    for kode in ('INT','NOB','INT','DEU','NOB'):
        kjør(kode)
        assert kjør('argument')=='-LANGUAGE='+kode
        assert kjør('start',sys.executable,'-c','import sys;print(sys.argv[-1])')=='-LANGUAGE='+kode
    f=nob/'menus.nob'
    kopi=f.read_bytes()
    f.unlink()
    assert kjør('argument')=='-LANGUAGE=INT'
    kjør('fjern',feil=True)
    f.write_bytes(kopi)
    assert kjør('vis')=='Norsk bokmål'
    kjør('fjern')
    assert kjør('argument')=='-LANGUAGE=INT' and summer(loc)==original
    assert not (rot/'.norsk-bokmal.json').exists()
    # Utelat én ellers oversatt linje fra endringssettet. Forvent den engelske linja.
    r=manifest['menus.int']
    r[2]=[x for x in r[2] if x[0]!=58]
    linjer=les(kopi).splitlines(True)
    linjer[58]=les(raw).splitlines(True)[58]
    r[1]=sha256(b'\xff\xfe'+''.join(linjer).encode('utf-16-le')).hexdigest()
    (rot/'data.json').write_text(json.dumps(manifest))
    kjør('installer')
    assert 'Item_Language_Title = Language' in les(f.read_bytes())
    kjør('fjern')
    assert summer(loc)==original
    print('OK: 62 filer, språkbytte, reservetekst, fjerning og uendrede originaler')
