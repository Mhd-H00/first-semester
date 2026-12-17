"""Lag en funksjon som tar en annen funksjon som parameter, noen argumenter
og et forventet resultat, og som returnerer sant hvis det faktiske resultatet
stemmer overens med det forventede resultatet, ellers usant."""

"""Forklaring: 1. Test funksjon here er en (HOF) som betyr:
-tar en eller mer funksjon som argument
-retunere en funksjon som egen resultat
her test funksjon tar en annen funksjon som argument.
"""


def test_funksjon(funksjon, args, forventet_resultat):

    faktisk_resultat = funksjon(*args)
    return faktisk_resultat == forventet_resultat


def legg_sammen(a, b):
    return a + b

# Test1: retunere forventer at 2 + 3 = 5
print(test_funksjon(legg_sammen, (2, 3), 5))

# Test2: retunere forventer at 2 + 3 = 6
print(test_funksjon(legg_sammen, (2, 3), 6))

