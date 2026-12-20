# Bidra

[Meld fra på norsk](https://github.com/mortelil/a-hat-in-time-norsk/issues/new/choose). Oppgi sted, tekst og forslag. Du trenger ikke Git. Unngå personopplysninger og spillfiler.

Søk etter en kort norsk frase under tekst/ på GitHub. Åpne JSON-fila, trykk på blyanten og endre verdien etter ID-en. Velg «Propose changes» og opprett en pull request. Forklar konteksten. Følg [språkguiden](TRANSLATION_GUIDE.md). Send bare bidrag som prosjektet kan bruke, redigere og publisere.

## Bygg for Steam Workshop

Følg [veiledningen for INT-pakken](workshop/README.md). Oppdater tekstene i samme JSON-filer som for ZIP-utgaven. De to sesongnavnene ligger i `sprakvalg/tillegg.json`.

## Bygg den manuelle ZIP-utgaven fra ren kopi

Klon repoet og åpne en terminal i roten. Bruk [Python](https://docs.python.org/3/license.html) 3.9+ med standardbiblioteket. Ingen tredjepartspakker eller Python-kjøremiljø distribueres. Kopier INT fra en egen kompatibel spillkopi til en mappe utenfor repoet.

Følg [byggeveiledningen for språkvelgeren](sprakvalg/TEST.md#bygg-og-test). Hold spillfiler utenfor Git.
