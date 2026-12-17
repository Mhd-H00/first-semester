"""Oppgave 1.5
Utvid Oppgave 1.3 slik at brukeren kan angi et intervall [m, n] i stedet for
1-10, og programmet skriver ut en pent formatert tabell for tallet i hele
intervallet.
| 1 | 2 | 3 |
|---|---|---|
| 1 | 2 | 3 |
| 2 | 4 | 6 |
| 3 | 6 | 9 |


## Forklaring: Kilde er oppgave hjelp 01.09.2025.
1. Denne funksjonen tar et tall v, gjør det om til en tekst (streng), og returnerer hvor mange sifre det har.
2. Lager en rad med tall fra m til n. Eksempel: get_len(12) gir 2.
Justerer mellomrom slik at tall med 1 eller 2 sifre ser pene ut i tabellen.
3. Lager en linje som ser ut som |-----|-----|-----| under overskriften.
4. Ytre løkke (for i) går gjennom hver rad.
Indre løkke (for j) går gjennom hver kolonne.
v = j + i regner ut summen av rad- og kolonneverdien.
Resultatet blir en addisjonstabell fra m til n.
5.


Eksempel: get_len(12) gir 2.
"""

m = int(input("Skriv starttall: "))
n = int(input("Skriv sluttall: "))


def get_len(v):
    return len(str(v))


header = "|"

for i in range(m, n + 1):
    if get_len(i) >= 2:
        header += f"  {i} |"
    else:
        header += f"   {i} |"
print(header)

split = "|"
for i in range(m, n + 1):
    split += f"-----|"
print(split)

for i in range(m, n + 1):
    rad = "|"
    for j in range(m, n + 1):
        v = j + i
        if get_len(v) >= 2:
            rad += f"  {v} |"
        else:
            rad += f"   {v} |"
    print(rad)
