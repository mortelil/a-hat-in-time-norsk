"""Lag den skriptfrie INT-pakken uten å lese eller endre spillinstallasjonen."""
import json
import tempfile
from pathlib import Path
from shutil import copyfile

HER = Path(__file__).resolve().parent
ROT = HER.parent


def unike(par):
    if len(dict(par)) != len(par):
        raise ValueError("Duplisert JSON-nøkkel")
    return dict(par)


def les(fil):
    return json.loads(fil.read_text(encoding="utf-8"), object_pairs_hook=unike)


def bygg(ut):
    manifest = les(ROT / "byggnummer.json")
    tillegg = les(ROT / "sprakvalg/tillegg.json")
    if len(manifest) != 62 or set(tillegg) != {"Winter Event", "Summer Event"}:
        raise ValueError("Kontroller filsett og sesongnavn")
    if ut.exists() or ut.is_symlink():
        raise FileExistsError(f"Flytt eksisterende mappe først: {ut}")
    ut.parent.mkdir(parents=True, exist_ok=True)
    antall = utelatt = 0
    with tempfile.TemporaryDirectory(dir=ut.parent) as tmp:
        mod = Path(tmp) / "NorskBokmal"
        for navn in manifest:
            rel = Path(navn)
            if rel.is_absolute() or ".." in rel.parts or rel.suffix != ".int":
                raise ValueError(navn)
            data = les((ROT / "tekst" / rel).with_suffix(".json"))
            felt = []
            for ident, tekst in data.items():
                if tekst is None:
                    utelatt += 1
                    continue
                # Seksjoner kan ha punktum. Behold gjentatte dialognøkler i kilderekkefølge.
                seksjon, key = ident.split(" ", 1)[1].rsplit(".", 1)
                felt.append((seksjon, key, tekst))
            if navn == "menus.int":
                felt.extend(("LoadoutMenuOptions", k, v) for k, v in tillegg.items())
            linjer = []
            sist = None
            for seksjon, key, tekst in felt:
                if not seksjon or not key or not tekst.strip() or tekst.splitlines() != [tekst]:
                    raise ValueError(f"Ugyldig verdi i {navn}, {key}")
                if seksjon != sist:
                    linjer.append(f"[{seksjon}]")
                    sist = seksjon
                linjer.append(f"{key} = {tekst}")
            antall += len(felt)
            fil = mod / "Localization/INT" / rel
            fil.parent.mkdir(exist_ok=True, parents=True)
            fil.write_bytes(b"\xff\xfe" + ("\r\n".join(linjer) + "\r\n").encode("utf-16-le"))
        copyfile(HER / "ikon.png", mod / "ikon.png")
        mod.rename(ut)
    return antall, utelatt


if __name__ == "__main__":
    mappe = ROT / "dist/NorskBokmal"
    try:
        n, m = bygg(mappe)
        print(f"{mappe} • {n} felt • {m} utelatt")
    except (ValueError, OSError) as feil:
        raise SystemExit(str(feil))
