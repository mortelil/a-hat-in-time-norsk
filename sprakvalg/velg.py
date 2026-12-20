"""Ekstern språkvelger for en separat spillkopi. Ingen skriverett til INT kreves."""
import argparse, json, os, subprocess, sys, tempfile
from hashlib import sha256
from pathlib import Path

her=Path(__file__).resolve().parent
navn={'INT':'English','NOB':'Norsk bokmål','DEU':'Deutsch','FRA':'Français',
      'ESN':'Español','PTB':'Português','ITA':'Italiano','JPN':'日本語','KOR':'한국어','CHN':'中文'}

def sjekk(vilkår, melding):
    if not vilkår:
        raise SystemExit(melding)

def hashfil(p):
    return sha256(p.read_bytes()).hexdigest()

def skriv(p, verdi):
    with tempfile.NamedTemporaryFile(dir=p.parent,delete=False) as f:
        f.write(verdi.encode('utf8'))
    os.replace(f.name,p)

def hoved():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('kopi',type=Path,help='Mappa som inneholder HatinTimeGame')
    p.add_argument('valg',choices=['installer','mod','fjern','vis','meny','start','argument',*navn],nargs='?',default='meny')
    p.add_argument('kommando',nargs=argparse.REMAINDER,help='Etter start kan du angi egen kommando med argumenter')
    args=p.parse_args()
    rot=args.kopi.resolve(strict=True)
    loc=rot/'HatinTimeGame/Localization'
    nob=loc/'NOB'
    state=rot/'.norsk-bokmal.json'
    sjekk('steamapps' not in [a.lower() for a in rot.parts] and loc.resolve()==loc and (loc/'INT').is_dir()
          and not (loc/'INT').is_symlink() and not state.is_symlink(),'Bruk en separat kopi utenfor Steam.')
    sjekk(not nob.is_symlink(),'Symbolsk lenke ved NOB')
    with (her/'data.json').open('rb') as z:
        data=json.load(z)
    forventet={Path(r).with_suffix('.nob'):v[1] for r,v in data.items()}
    sjekk(len(forventet)==62 and all(not r.is_absolute() and '..' not in r.parts for r in forventet),'Ugyldig manifest')
    valg=args.valg
    if valg in ('installer','mod'):
        if valg=='mod':
            mal=her/'NorskBokmal'
            sjekk(not mal.exists(),'Flytt eksisterende NorskBokmal før ny generering.')
        sjekk(not state.exists() and not any(x.name.lower()=='nob' for x in loc.iterdir()),'NOB eller språkvalg finnes allerede.')
        with tempfile.TemporaryDirectory(dir=her if valg=='mod' else loc) as tmp:
            base=Path(tmp)/'NOB'
            for rel,(før,etter,endringer) in data.items():
                fil=loc/'INT'/rel
                sjekk(fil.resolve()==fil and hashfil(fil)==før,'Feil bygg eller aktiv gammel patch: '+rel)
                raw=fil.read_bytes()
                linjer=raw.decode('utf-16' if raw.startswith(b'\xff\xfe') else 'cp1252').splitlines(True)
                for i,pos,n,tekst in endringer:
                    linjer[i]=linjer[i][:pos]+tekst+linjer[i][pos+n:]
                ut=(base/rel).with_suffix('.nob')
                ut.parent.mkdir(parents=True,exist_ok=True)
                ut.write_bytes(b'\xff\xfe'+''.join(linjer).encode('utf-16-le'))
                sjekk(hashfil(ut)==etter,'Ugyldig norsk fil')
            if valg=='mod':
                from shutil import copyfile
                mod=Path(tmp)/'NorskBokmal'
                (mod/'Classes').mkdir(parents=True)
                copyfile(her/'NorskBokmal.uc',mod/'Classes/NorskBokmal.uc')
                (mod/'Localization').mkdir()
                base.rename(mod/'Localization/NOB')
                mod.rename(mal)
                print(mal)
                return
            skriv(state,json.dumps({'sprak':'INT','bygg':'27202116'}))
            try:
                base.rename(nob)
            except BaseException:
                state.unlink()
                raise
        print('Installert. English er valgt.')
        return
    info=json.loads(state.read_text(encoding='utf8')) if state.exists() else {}
    aktiv=info.get('bygg')=='27202116'
    gyldig=aktiv and all((nob/r).resolve()==nob/r and (nob/r).is_file() and hashfil(nob/r)==h for r,h in forventet.items())
    språk=[s for s in navn if (gyldig if s=='NOB' else (loc/s/('menus.'+s.lower())).is_file())]
    sjekk('INT' in språk,'Mangler English')
    nå=info.get('sprak','INT')
    if nå not in språk:
        nå='INT'
        print('Språkpakken mangler eller er endret. Bruker English.',file=sys.stderr)
    if valg=='fjern':
        sjekk(aktiv,'Ingen installasjon registrert')
        if nob.exists():
            sjekk(gyldig,'Fremmede eller endrede filer. Beholder NOB.')
            kataloger={p for r in forventet for p in r.parents if p!=Path('.')}
            sjekk({f.relative_to(nob) for f in nob.rglob('*')}==set(forventet)|kataloger,'Ekstra filer i NOB. Avbryter.')
            for r in forventet:
                (nob/r).unlink()
            for d in sorted(kataloger,key=lambda r:-len(r.parts)):
                (nob/d).rmdir()
            nob.rmdir()
        state.unlink()
        print('Fjernet. Neste oppstart via velgeren bruker English.')
        return
    if valg=='meny':
        for s in språk:
            print('*' if s==nå else ' ',s,navn[s])
        valg=input('Språkkode (Enter beholder valget): ').strip().upper() or 'vis'
        sjekk(valg in språk or valg=='vis','Ukjent språk')
    if valg in navn:
        sjekk(aktiv and valg in språk,'Språket er ikke installert')
        info['sprak']=nå=valg
        skriv(state,json.dumps(info))
    parameter='-LANGUAGE='+nå
    if valg=='start':
        kommando=args.kommando or [str(rot/'Binaries/Win64/HatinTimeGame.exe')]
        raise SystemExit(subprocess.call([*kommando,parameter],cwd=rot))
    print(parameter if valg=='argument' else navn[nå])

if __name__=='__main__':
    hoved()
