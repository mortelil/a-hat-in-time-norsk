# 🇳🇴 A Hat in Time – Norsk oversettelse

## Bytt språk med v0.2.0

[Last ned forhåndsutgaven v0.2.0](https://github.com/mortelil/a-hat-in-time-norsk/releases/tag/v0.2.0) og velg **a-hat-in-time-norsk-v0.2.0.zip**. [Følg veiledningen for språkvelgeren](sprakvalg/TEST.md). Du trenger en separat kopi av Steam-bygg 27202116 og Python 3.9 eller nyere.

Velg Norsk bokmål, English eller et annet originalspråk uten å installere på nytt. Start spillet på nytt med velgeren eller språkargumentet. Vanlig Steam-start leser ikke valget. Spillets eget språkfelt kan fremdeles vise English. Testet på Linux med Wine fra Proton 11.

## Eldre patch som erstatter engelsk (v0.1.0)

[Last ned forhåndsutgaven v0.1.0](https://github.com/mortelil/a-hat-in-time-norsk/releases/tag/v0.1.0). Velg **a-hat-in-time-norsk-v0.1.0.zip** for bokmål i menyer, dialog, dagbok og utfordringer. GitHubs «Source code»-arkiver er for bidragsytere.

**Steam, app 253230, bygg 27202116.** Verktøyet sjekker de 62 engelske INT-filene før installasjon. 3 652 felt er oversatt og 46 står med samme tekst på norsk. Tekstene er gjennomgått og krysslest. Tale, tekst i bilder og separat CreatorDLC er utenfor pakken.

Pakken er testet på en separat filkopi i Linux. Windows og SteamOS/Steam Deck bruker samme pakke, men er ikke testet direkte. Spillet er ikke startet med patchen. Andre bygg, konsoller, GOG og Workshop er ikke verifisert.

### Installer v0.1.0 på en kopi

1. Installer [Python 3](https://www.python.org/downloads/) versjon 3.9 eller nyere. Lukk spillet. Pakk ut hele ZIP-fila i en ny mappe.
2. Finn A Hat in Time i Steam-biblioteket. Åpne spillets egenskaper, velg installerte filer og bla gjennom filene. Finn `HatinTimeGame/Localization/INT`. For en ren filtest kopierer du INT-mappa inn i den utpakkede mappa. For spilltest trenger du en separat kopi av hele spillet utenfor Steam-biblioteket. Behold den opprinnelige installasjonen og en urørt kopi av INT.
3. Åpne en terminal i den utpakkede mappa. På Steam Deck bruker du skrivebordsmodus. Kjør kommandoen for systemet ditt. Ved spilltest erstatter du siste `INT` med hele stien i anførselstegn til spillkopiens INT-mappe.

   **Linux og SteamOS**
   ```sh
   python3 NorskBokmal-27202116.pyz installer INT
   ```
   **Windows (PowerShell)**
   ```powershell
   py -3 NorskBokmal-27202116.pyz installer INT
   ```
4. Se etter «installer OK 62 filer». La sikkerhetskopien `.bokmal-27202116` ligge inne i INT. Du kan åpne menus.int i et tekstprogram og søke etter «Spillinnstillinger».
5. Hvis du kan starte den separate spillkopien, velg **English**. Se etter «Innstillinger» i hovedmenyen. Ingen Workshop-mod må aktiveres. Steam kan starte originalinstallasjonen i stedet. En isolert INT-mappe alene endrer ikke spillet.

### Angre, oppdatere eller rette feil

Kjør samme kommando med `avinstaller` i stedet for `installer`. Da gjenopprettes de engelske filene. Verktøyet berører ikke lagringsfiler. Avinstaller gammel pakke før oppdatering. Ved avvik i filversjon, behold sikkerhetskopien og bruk en ny, ren kopi fra et kompatibelt bygg.

Fortsatt engelsk? Sjekk hvilken kopi som kjører, språkvalget og om en oppdatering har erstattet filene. Ved manglende æøå eller avkuttet tekst, [meld fra](https://github.com/mortelil/a-hat-in-time-norsk/issues/new/choose). Sjekk særlig forklaringen av supersampling. Fem linjer beholder ubalanserte effektkoder fra spillet i conductor_ship (11), scienceowls (74) og snatcher_deathwish (56–58). Visningen må sjekkes i spillet.

## Rettigheter

Dette er en uoffisiell fanoversettelse. Rettighetene til originalspillet og originalteksten tilhører Gears for Breakfast og øvrige rettighetshavere. [Lisensene](LICENSE) gir ingen ytterligere rettigheter til originalverket. Egen kode er MIT-lisensiert. Egne oversettelsesbidrag og dokumentasjon er frigitt under CC0 der det er mulig. Prosjektet leveres uten garanti. Ansvar fraskrives så langt gjeldende lov tillater.

Se [utviklerens informasjon om språkmodder](https://support.hatintime.com/hc/en-us/articles/360001399254-Will-A-Hat-in-Time-be-translated-into-other-languages), [Steams abonnentavtale](https://store.steampowered.com/subscriber_agreement/) og [bidragsveiledningen](CONTRIBUTING.md).
