# A Hat in Time – språkvalg for Steam-bygg 27202116

Test på en ren kopi utenfor Steam-biblioteket. Originalinstallasjonen og lagringsmappa skal være urørt. Ikke kopier SaveData. Bruk en egen testprofil med separat Proton-prefiks og uten Steam Cloud. En vanlig Steam-start kan åpne feil installasjon. Ved gammel v0.1.0-patch velger du helst en ny kopi fra rene filer. Alternativt kjører du den gamle patchens avinstaller på testkopiens INT før du går videre. En versjonsfeil avbryter installasjonen.

## Eksternt språkvalg

Pakk ut ZIP-fila og åpne en terminal der. Python 3.9 eller nyere er eneste avhengighet for språkverktøyet. Bytt ut Kopi med stien til mappa som inneholder HatinTimeGame. Bruk anførselstegn ved mellomrom. På Windows kan du bruke py -3 i stedet for python3.

1. Kjør `python3 velg.py Kopi installer` én gang. Dette oppretter HatinTimeGame/Localization/NOB og .norsk-bokmal.json i kopiroten. Første valg er English.
2. Kjør `python3 velg.py Kopi` og skriv NOB for Norsk bokmål, INT for English eller en annen kode fra lista. Valget huskes for denne kopien.
3. Avslutt spillet mellom bytter. På Windows starter `py -3 velg.py Kopi start` kopiens Binaries/Win64/HatinTimeGame.exe. For en ferdig konfigurert isolert Linux-test bruker du f.eks. `python3 velg.py Kopi start wine Binaries/Win64/HatinTimeGame.exe` med separat WINEPREFIX. Alternativt kan en egen Proton-starter hente `python3 velg.py Kopi argument` ved hver start og gi resultatet som ett argument til spillet. Selve Steam-snarveien leser ikke dette valget.
4. Kontroller `python3 velg.py Kopi vis`. Ved feil kontrollsum i norsk pakke bruker starteren English. Ønsker du spillets opprinnelige menyvalg uten overstyring, starter du uten språkargument.
5. Fjern med `python3 velg.py Kopi fjern`. Dette nekter å slette fremmede eller endrede filer. Ved avvik behold kopien og undersøk den. Ingen endringer i INT er nødvendig.

## GameMod for innebygd meny

Dette er et separat forsøk. Ikke kombiner med oppstartsparameteren. Bruk en ren kopi. Kjør `python3 velg.py Kopi mod` i den utpakkede mappa for å generere NorskBokmal/Classes og NorskBokmal/Localization/NOB fra egne filer. Ingen spillressurser følger med i pakken.

1. I et isolert miljø med A Hat in Time Modding Tools velger du New Mod, med mappenavn NorskBokmal. Behold modinfo.ini fra verktøyet.
2. Kopier Classes og Localization inn ved siden av modinfo.ini. Test først menyprøven fra utviklingsmappa om den er tilgjengelig. Den endrer kun Language til Språk. Bruk deretter fullversjonen i samme mod.
3. Velg Mod Scripting Settings → Compile Scripts. Sjekk at verktøyet registrerer GameMod-klassen i modinfo.ini. Velg Upload Page → Cook Mod. Ikke last opp.
4. Aktiver modden på testkopien. Åpne språkvalget under spillinnstillinger for én spiller. Se etter både English og Norsk bokmål, også etter gjentatt åpning. Test omstart, dialog, dagbok og tredje språk. Velg English før normal deaktivering. Test også fjerning mens norsk er valgt på egen kopi. Hvis nødvendig kan du starte én gang med -LANGUAGE=INT og velge English.

## Bygg og test

Kjør `python3 test.py "Kopi/HatinTimeGame/Localization"` med en ren kopi med INT og DEU. Testen arbeider i sin egen midlertidige mappe. Bruk vanlig Python uten -O.

Fra sprakvalg i repoet kan du bygge med `python3 bygg_sprak.py ../original --prove` og `python3 bygg_sprak.py ../original`. I en utpakket pakke må du i tillegg angi `--repo /sti/til/repo` med en lokal kopi av [v0.2.0](https://github.com/mortelil/a-hat-in-time-norsk/tree/v0.2.0). Bruk en ny byggemappe. Bygget leser tekst/ fra repoet og kjører det opprinnelige byggeverktøyet i en midlertidig kopi. Rediger tekstene i tekst/ og de to sesongnavnene i sprakvalg/tillegg.json. null henter engelsk ved bygging. Genererte .nob-filer inneholder tekst fra din spillkopi og skal forbli lokale.

Se LICENSE for vilkårene som følger med den opprinnelige oversettelsen. Gears for Breakfast og øvrige rettighetshavere beholder rettighetene til spillet. Uoffisielt testarbeid uten garanti.

## Hva du kan forvente

I den eksterne løsningen kan spillets eget språkfelt fortsatt vise English mens du ser norsk. Bruk velgeren utenfor spillet. Den innebygde lista fikk ingen ekstra oppføring i testen uten kompilert mod. Åpningsbildet «PRESS ANY BUTTON!» og tekst i illustrasjoner var fortsatt på engelsk. Se etter «Opprett ny fil» og «Innstillinger» etter åpningsbildet.

Testet i isolert Linux-miljø med Wine fra Proton 11, separat prefiks, virtuell skjerm og AMD BC-250. Engelsk, tysk og norsk ble vist ved oppstart. Ved fjerning mens norsk var valgt viste neste oppstart engelsk. Windows, ordinær Steam-start, nettfunksjoner, fullstendig DLC-gjennomgang og kompilert GameMod er ikke testet.

Språkpakken dekker 3 698 kildefelt, derav 46 med uendret tekst, samt to menynøkler som mangler i INT. Disse finnes i tillegg.json. «Vinterfest» er testet i pausemenyen. «Sommerfest» er bare filtestet.

Kjente begrensninger i v0.2.0 omfatter en avkuttet Nyakuza-overskrift ved 1280 × 800. Norsk åpningstekst og menyer er sett i spillet. Dialog og selve DLC-nivåene gjenstår å kontrollere visuelt. Se [veiledningen for språkmodder](https://ahatintime.wiki.gg/wiki/Modding:Language_Pack) for bakgrunnen for GameMod-forsøket.
