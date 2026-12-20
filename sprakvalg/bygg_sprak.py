"""Lag en menyprøve eller hele språkpakken fra v0.1.0-kilden."""
import argparse, json, shutil, subprocess, sys, tempfile, zipfile
from pathlib import Path
from hashlib import sha256

her = Path(__file__).resolve().parent
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('intmappe', type=Path)
p.add_argument('--repo', type=Path, default=her.parent)
p.add_argument('--prove', action='store_true')
args = p.parse_args()
src = args.intmappe.resolve()
repo = args.repo.resolve()
out = her/('menyprove' if args.prove else 'full')
if (src/'.bokmal-27202116').exists():
    sys.exit('Gammel patch eller sikkerhetskopi funnet. Bruk ren INT.')
with tempfile.TemporaryDirectory(dir=her) as tmp:
    work = Path(tmp)
    for name in ['bygg.py','patch.py','tekst','byggnummer.json','LICENSES','README.md','LICENSE','LESMEG.txt']:
        (shutil.copytree if (repo/name).is_dir() else shutil.copyfile)(repo/name,work/name)
    subprocess.run([sys.executable,'bygg.py',str(src)],cwd=work,check=True)
    with zipfile.ZipFile(next((work/'dist').glob('*.pyz'))) as z:
        info = json.loads(z.read('data.json'))
    sys.path.insert(0,str(work))
    from patch import oversett
    dest = work/'NorskBokmal'
    (dest/'Classes').mkdir(parents=True)
    shutil.copyfile(her/'NorskBokmal.uc',dest/'Classes/NorskBokmal.uc')
    for rel,(before,after,changes) in info.items():
        if args.prove and rel!='menus.int':
            continue
        raw=(src/rel).read_bytes()
        if args.prove:
            changes=[row for row in changes if row[0]==58]
            if len(changes)!=1 or changes[0][-1]!='Språk':
                raise ValueError('Menyfeltet er endret')
        if not args.prove and rel=='menus.int':
            # To dynamiske nøkler som finnes i spillets kode, men mangler i INT.
            ekstra=json.loads((her/'tillegg.json').read_text(encoding='utf8'))
            lines=raw.decode('cp1252').splitlines(True)
            pos=next(i for i,l in enumerate(lines) if l.strip()=='[LoadoutMenuOptions]')
            if set(ekstra)!={'Winter Event','Summer Event'} or any(not t or t.splitlines()!=[t] for t in ekstra.values()):
                raise ValueError('Kontroller tillegg.json')
            nytt=''.join(k+' = '+v+'\r\n' for k,v in ekstra.items())
            changes.append([pos,len(lines[pos]),0,nytt])
            after=sha256(oversett(raw,changes)).hexdigest()
            info[rel][1]=after
        result=oversett(raw,changes)
        if not args.prove and sha256(result).hexdigest()!=after:
            raise ValueError(rel)
        target=(dest/'Localization/NOB'/rel).with_suffix('.nob')
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(result)
    if out.exists():
        # Erstatt bare egne genererte filer, behold brukerens andre filer.
        for f in dest.rglob('*'):
            if f.is_file():
                t=out/f.relative_to(dest)
                t.parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(f,t)
    else:
        dest.rename(out)
    if not args.prove:
        (her/'data.json').write_text(json.dumps(info,ensure_ascii=False),encoding='utf-8')
        with zipfile.ZipFile(her/'a-hat-in-time-norsk-v0.2.0.zip','w',zipfile.ZIP_DEFLATED) as z:
            for name in ['NorskBokmal.uc','bygg_sprak.py','velg.py','TEST.md','test.py','tillegg.json']:
                z.write(her/name,name)
            for name in ['LICENSE','LICENSES/MIT.txt','LICENSES/CC0-1.0.txt']:
                z.write(repo/name,name)
            z.write(her/'TEST.md','LESMEG.txt')
            z.writestr('data.json',json.dumps(info,ensure_ascii=False))
print(out)
