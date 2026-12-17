import math

def les_float(prompt: str) -> float:


    while True:
        s = input(prompt).strip().replace(",", ".")
        try:
            return float(s)
        except ValueError:
            print("Ugyldig tall. Prøv igjen ( for eksempel: 12,5 eller 3.14).")

def les_to_tall() -> tuple[float, float]:


    a = les_float("Skriv inn første tall: ")
    b = les_float("Skriv inn andre tall: ")
    return a, b

def addisjon(a: float, b: float) -> float:
    return a + b

def subtraksjon(a: float, b: float) -> float:
    return a - b

def multiplikasjon(a: float, b: float) -> float:
    return a * b

def divisjon(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Deling på null er ikke lovlig.")
    return a / b

def potens(x: float, y: float) -> float:
    return x ** y

def kvadratrot(x: float) -> float:
    if x < 0:
        raise ValueError("Kvadratroten av negative tall er ikke definert i reelle tall.")
    return math.sqrt(x)

def vis_meny() -> None:
    print("\n=== Kalkulator ===")
    print("1. Addisjon (pluss)")
    print("2. Subtraksjon (minus)")
    print("3. Multiplikasjon")
    print("4. Divisjon")
    print("5. Potens (x opphøyd i y)")
    print("6. Kvadratrot")
    print("7. Avslutt")

def main() -> None:
    print("Velkommen til kalkulatoren!")
    while True:
        vis_meny()
        valg = input("Velg operasjon (1–7): ").strip()

        if valg == "1":
            a, b = les_to_tall()
            resultat = addisjon(a, b)
            print(f"Resultat: {a} + {b} = {resultat}")

        elif valg == "2":
            a, b = les_to_tall()
            resultat = subtraksjon(a, b)
            print(f"Resultat: {a} - {b} = {resultat}")

        elif valg == "3":
            a, b = les_to_tall()
            resultat = multiplikasjon(a, b)
            print(f"Resultat: {a} * {b} = {resultat}")

        elif valg == "4":
            a, b = les_to_tall()
            try:
                resultat = divisjon(a, b)
                print(f"Resultat: {a} / {b} = {resultat}")
            except ZeroDivisionError as e:
                print(f"Feil: {e}")

        elif valg == "5":
            x = les_float("Grunnverdi (x): ")
            y = les_float("Eksponent (y): ")
            resultat = potens(x, y)
            print(f"Resultat: {x} ^ {y} = {resultat}")

        elif valg == "6":
            x = les_float("Skriv inn et tall: ")
            try:
                resultat = kvadratrot(x)
                print(f"Resultat: √{x} = {resultat}")
            except ValueError as e:
                print(f"Feil: {e}")

        elif valg == "7":
            print("Takk for at du brukte kalkulatoren. Ha en fin dag Oliver")
            break

        else:
            print("Ugyldig valg. Skriv inn et tall mellom 1 og 7.")

        input("\nTrykk Enter for å fortsette...")

if __name__ == "__main__":
    main()
