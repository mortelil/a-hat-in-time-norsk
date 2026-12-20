# Bygg språkpakken for Steam Workshop

Spillere kan [abonnere på Norsk bokmål](https://steamcommunity.com/sharedfiles/filedetails/?id=3859822237) og velge English. Denne veiledningen er for deg som vedlikeholder pakken.

## Bygg og kontroller

Kjør fra prosjektroten med Python 3.9 eller nyere. Du trenger bare standardbiblioteket.

    python3 workshop/test.py
    python3 workshop/bygg.py

Resultatet ligger i `dist/NorskBokmal`. Flytt tidligere bygg før du kjører på nytt. Skriptet skriver aldri til spillmappen. Kilden er `tekst/`, filoversikten i `byggnummer.json` og sesongnavnene i `sprakvalg/tillegg.json`. Den første Workshop-pakken inneholder 62 INT-filer med 3 652 oversatte felt og to sesongnavn. De 46 feltene merket `null` er utelatt. Kontroller i spillet hvordan disse vises.

## Oppdater den eksisterende modden

1. Ta sikkerhetskopi av den lokale modmappen utenfor Mods. Behold koblingen til Workshop-oppføring **3859822237**.
2. Oppdater bare `Localization/INT` i den eksisterende modden `NorskBokmal`. Behold lokal `modinfo.ini` og eksisterende ikon. Ved behov kan du velge `workshop/ikon.png` i Mod Manager. Unngå å kopiere filer inn i selve spillets språkkatalog.
3. Kontroller at Mod Manager viser Language Pack. Denne varianten har ingen Classes, NOB-mappe eller UnrealScript. Den trenger ingen skriptkompilering.
4. Test med English aktivert. Kontroller menyer, oppdrag, dagbok, æøå og avmelding. Kontroller at den eksterne språkvelgeren er slått av.
5. Ved oppdatering bruker du den eksisterende Workshop-oppføringen. Kontroller tittelen og beskrivelsen etter lagring og på Steam. Under Proton kan Save Changes erstatte norske tegn med spørsmålstegn. Ta kopi før manuell redigering. UTF-16 LE med BOM fungerte ved gjenåpning i Mod Manager i det opprinnelige oppsettet.

[ZIP-utgaven](../sprakvalg/TEST.md) bruker en annen metode. Endringer i GitHub oppdaterer ikke en publisert Workshop-pakke automatisk.
