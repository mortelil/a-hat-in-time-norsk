"""Reversibel INT-patch for en separat kopi."""
import argparse, hashlib, json, os, tempfile, zipfile
from pathlib import Path

def digest(data):
    return hashlib.sha256(data).hexdigest()

def oversett(data, endringer):
    lines=data.decode('utf-16-le' if data.startswith(b'\xff\xfe') else 'cp1252').removeprefix('\ufeff').splitlines(True)
    for nummer, start, lengde, tekst in endringer:
        line=lines[nummer]
        lines[nummer]=line[:start]+tekst+line[start+lengde:]
    return b'\xff\xfe'+''.join(lines).encode('utf-16-le')

def skriv(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:
        f.write(data)
    try:
        os.chmod(f.name,path.stat().st_mode & 0o777)
        os.replace(f.name,path)
    finally:
        Path(f.name).unlink(missing_ok=True)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('valg',choices=['installer','avinstaller'])
    parser.add_argument('kopi',type=Path)
    args=parser.parse_args()
    root=args.kopi.resolve(strict=True)
    if {'steamapps','original','nb'} & {s.lower() for s in root.parts}:
        raise SystemExit('Bruk en separat kopi utenfor Steam og originalmappa.')
    backup=root/'.bokmal-27202116'
    install=args.valg=='installer'
    with zipfile.ZipFile(os.sys.argv[0]) as z:
        manifest=json.loads(z.read('data.json'))
    plan=[]
    for rel,(before,after,changes) in manifest.items():
        p=root/rel
        b=backup/rel
        if p.resolve()!=p or b.resolve()!=b:
            raise SystemExit(f'Avviser symbolsk lenke ved {rel}')
        raw=p.read_bytes()
        if digest(raw) not in ([before] if install else [after,before]):
            raise SystemExit(f'Feil versjon eller lokal endring i {rel}. Ingen filer skrevet.')
        result=oversett(raw,changes) if install else b.read_bytes()
        if digest(result)!=(after if install else before):
            raise SystemExit(f'Kontrollsumfeil for {rel}')
        plan.append((p,b,raw,result))
    if install:
        backup.mkdir()
        for p,b,raw,result in plan:
            b.parent.mkdir(parents=True,exist_ok=True)
            b.write_bytes(raw)
            if b.read_bytes()!=raw:
                raise SystemExit('Feil i sikkerhetskopi')
    done=[]
    try:
        for p,b,raw,result in plan:
            skriv(p,result)
            done.append((p,raw))
            if p.read_bytes()!=result:
                raise OSError(p)
    except BaseException:
        for p,raw in reversed(done):
            skriv(p,raw)
        raise
    if not install:
        for _,b,_,_ in plan:
            b.unlink()
        for d in sorted({b.parent for _,b,_,_ in plan},key=lambda p:-len(p.parts)):
            if not any(d.iterdir()):
                d.rmdir()
    print(args.valg,'OK',len(plan),'filer')
if __name__=='__main__':
    main()
