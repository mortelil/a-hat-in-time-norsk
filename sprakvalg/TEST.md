# A Hat in Time – språkvalg for Steam-bygg 27202116

Bruk en separat kopi av spillet utenfor Steam-biblioteket. Ikke kopier SaveData. Bruk en separat profil uten Steam Cloud og et eget Proton-prefiks på Linux.

## Eksternt språkvalg

Pakk ut ZIP-fila og åpne en terminal der. Python 3.9 eller nyere er eneste avhengighet for språkverktøyet. Bytt ut Kopi med stien til mappa som inneholder HatinTimeGame. Bruk anførselstegn ved mellomrom. På Windows kan du bruke py -3 i stedet for python3.

1. Kjør `python3 velg.py Kopi installer` én gang. Dette oppretter HatinTimeGame/Localization/NOB og .norsk-bokmal.json i kopiroten. Første valg er English.
2. Kjør `python3 velg.py Kopi` og skriv NOB for Norsk bokmål, INT for English eller en annen kode fra lista. Valget huskes for denne kopien.
3. Avslutt spillet mellom bytter. På Windows starter `py -3 velg.py Kopi start` kopiens Binaries/Win64/HatinTimeGame.exe. For en ferdig konfigurert Linux-profil bruker du f.eks. `python3 velg.py Kopi start wine Binaries/Win64/HatinTimeGame.exe` med separat WINEPREFIX. Alternativt kan en egen Proton-starter hente `python3 velg.py Kopi argument` ved hver start og gi resultatet som ett argument til spillet. Selve Steam-snarveien leser ikke dette valget.
4. Kontroller `python3 velg.py Kopi vis`. Ved feil kontrollsum i norsk pakke bruker starteren English. Ønsker du spillets opprinnelige menyvalg uten overstyring, starter du uten språkargument.
5. Fjern med `python3 velg.py Kopi fjern`. Dette nekter å slette fremmede eller endrede filer. Ved avvik behold kopien og undersøk den. Ingen endringer i INT er nødvendig.

Spillets språkfelt kan fortsatt vise English. Se etter «Opprett ny fil» og «Innstillinger» etter åpningsbildet.

## For utviklere – GameMod for innebygd meny

Dette er et separat forsøk. Ikke kombiner med oppstartsparameteren. Bruk en ren kopi. Kjør `python3 velg.py Kopi mod` i den utpakkede mappa for å generere NorskBokmal/Classes og NorskBokmal/Localization/NOB fra egne filer. Ingen spillressurser følger med i pakken.

1. I et isolert miljø med A Hat in Time Modding Tools velger du New Mod, med mappenavn NorskBokmal. Behold modinfo.ini fra verktøyet.
2. Kopier Classes og Localization inn ved siden av modinfo.ini. Test først menyprøven fra utviklingsmappa om den er tilgjengelig. Den endrer kun Language til Språk. Bruk deretter fullversjonen i samme mod.
3. Velg Mod Scripting Settings → Compile Scripts. Sjekk at verktøyet registrerer GameMod-klassen i modinfo.ini. Velg Upload Page → Cook Mod. Ikke last opp.
4. Aktiver modden på testkopien. Åpne språkvalget under spillinnstillinger for én spiller. Se etter både English og Norsk bokmål, også etter gjentatt åpning. Test omstart, dialog, dagbok og tredje språk. Velg English før normal deaktivering. Test også fjerning mens norsk er valgt på egen kopi. Hvis nødvendig kan du starte én gang med -LANGUAGE=INT og velge English.

## Bygg og test

Kjør `python3 test.py "Kopi/HatinTimeGame/Localization"` med en ren kopi med INT og DEU. Testen arbeider i sin egen midlertidige mappe. Bruk vanlig Python uten -O.

Fra sprakvalg i repoet kan du bygge med `python3 bygg_sprak.py ../original --prove` og `python3 bygg_sprak.py ../original`. I en utpakket pakke må du i tillegg angi `--repo /sti/til/repo` med en lokal kopi av [v0.2.0](https://github.com/mortelil/a-hat-in-time-norsk/tree/v0.2.0). Bruk en ny byggemappe. Bygget leser tekst/ fra repoet og kjører det opprinnelige byggeverktøyet i en midlertidig kopi. Rediger tekstene i tekst/ og de to sesongnavnene i sprakvalg/tillegg.json. null henter engelsk ved bygging. Genererte .nob-filer inneholder tekst fra din spillkopi og skal forbli lokale.

Se LICENSE for vilkårene som følger med den opprinnelige oversettelsen. Gears for Breakfast og øvrige rettighetshavere beholder rettighetene til spillet. Uoffisielt testarbeid uten garanti.
