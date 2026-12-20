# Bidra

[Meld fra på norsk](https://github.com/mortelil/a-hat-in-time-norsk/issues/new/choose). Oppgi sted, tekst og forslag. Du trenger ikke Git. Unngå personopplysninger og spillfiler.

Søk etter en kort norsk frase under tekst/ på GitHub. Åpne JSON-fila, trykk på blyanten og endre verdien etter ID-en. Velg «Propose changes» og opprett en pull request. Forklar konteksten. Følg [språkguiden](TRANSLATION_GUIDE.md). Bidra bare med materiale du kan dele. Nye egne bidrag forutsettes levert under MIT for kode og CC0 for tekst og dokumentasjon, med forbeholdene i LICENSE.

## Bygg fra ren kopi

Klon repoet og åpne en terminal i roten. Bruk [Python](https://docs.python.org/3/license.html) 3.9+ med standardbiblioteket. Ingen tredjepartspakker eller Python-kjøremiljø distribueres. Kopier INT fra en egen kompatibel spillkopi til en mappe utenfor repoet.

Kjør `python3 bygg.py "/sti/til/INT"` eller `py -3 bygg.py "D:\Kopi\INT"` med din faktiske sti. Bygget sjekker kildeversjon, ID-er, markører og norske tegn. Det varsler om stor tekstvekst, bygger ZIP og SHA256SUMS.txt i dist/ og tester installasjon og tilbakeføring på en midlertidig kopi. Pakk ut ZIP-fila og følg README for manuell kontroll. Se etter avkuttede tekster og feilplasserte effekter. Kontroller git diff før innsending. Behold lokale ressurser utenfor Git.
