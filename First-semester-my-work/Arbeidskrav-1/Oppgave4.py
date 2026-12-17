"""Oppgave 4 helle Oppgave
Lag en funksjon som oppretter en mappe kalt Files og genererer 30 tilfeldige
filer med følgende filtyper i denne mappen: .txt, .csv, og .log. Hver fil
skal ha:
• Et tilfeldig navn med mellom 5 og 10 tegn.
• En tilfeldig filtype valgt fra de tre typene.
• Innhold i disse filen er ikke viktig—lag gjerne disse filene uten innhold
Files
|-- G5zLehz4 .txt
|-- iTwTrTkU .txt
|-- vPcaO7jR .csv
|-- 1 Vgi2jbe .log
‘-- 7 NMaq7aa .csv
0 directories , 5 files

Lag en funksjon som leser filene i Files og sorterer dem i undermapper
basert p˚a filtype:
• Opprett en ny mappe kalt SortedFiles
• Opprett undermapper kalt txt-files, csv-files, og log-files inne
i denne mappen kalt SortedFiles.
• Flytt filene fra Files til riktig undermappe i SortedFiles basert p˚a
deres filtype.
SortedFiles
|-- csv
| |-- vPcaO7jR .csv
| ‘-- 7 NMaq7aa .csv
|-- log
| ‘-- 1 Vgi2jbe .log
‘-- txt
|-- G5zLehz4 .txt
‘-- iTwTrTkU .txt
3 directories , 5 files
8


"""


"""Forklaring:
1- Importere viktig bibbiotekene (OS) gir tilgang til windos funksjoenr.
shutil importert her for kunne flytte filer til undermappe.
2- Opperrette hovedmappe Files.
3- Opprette undermappe sortedFiles.
4- Opprette tre undermapper under sortedFiles for å sortere filer i.


"""


import os
import random
import string
import shutil

def opprett_og_sorter_filer():
    hovedmappe = "Files"
    filtyper = ['.txt', '.csv', '.log']
    os.makedirs(hovedmappe, exist_ok=True)
    sortert_mappe = os.path.join(hovedmappe, "sortedFiles")
    os.makedirs(sortert_mappe, exist_ok=True)
    for filtype in filtyper:
        sortert_undermappe = os.path.join(sortert_mappe, filtype.strip('.'))
        os.makedirs(sortert_undermappe, exist_ok=True)

    for _ in range(30):
        lengde = random.randint(5, 10)
        filnavn = ''.join(random.choices(string.ascii_letters + string.digits, k=lengde))
        filtype = random.choice(filtyper)
        full_filbane = os.path.join(hovedmappe, filnavn + filtype)

        with open(full_filbane, 'w') as f:
            f.write("Denne filen er for test og er ikke viktig.")

        destinasjon = os.path.join(sortert_mappe, filtype.strip('.'), filnavn + filtype)
        shutil.move(full_filbane, destinasjon)

opprett_og_sorter_filer()
