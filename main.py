import random

woorden = [
    "informatica",
    "informatiekunde",
    "spelletje",
    "aardigheidje",
    "scholier",
    "fotografie",
    "waardebepaling",
    "specialiteit",
    "verzekering",
    "universiteit",
]

# Galg-tekeningen
galg = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========
    """
]


def speel_galgje():
    woord = random.choice(woorden)
    beurten = 5
    geraden_letters = []
    toon_woord = ["-" for _ in woord]

    print("Welkom bij Galgje! Veel succes!")

    while beurten > 0 and "".join(toon_woord) != woord:
        print("\n" + "=" * 30)
        print("Woord:", "".join(toon_woord))
        print("Beurten over:", beurten)
        print("Geraden letters:", " ".join(geraden_letters))

        letter = input("Raad een letter: ").lower()

        if len(letter) != 1:
            print("Voer precies één letter in.")
            continue

        if letter in geraden_letters:
            print("Die letter heb je al opgenoemd.")
            continue

        geraden_letters.append(letter)
        gevonden = False

        for i in range(len(woord)):
            if woord[i] == letter:
                toon_woord[i] = letter
                gevonden = True

        if gevonden:
            print("Goed geraden! Ga zo door!")
        else:
            print("Helaas! Die letter zit niet in het woord.")
            beurten -= 1

    if "".join(toon_woord) == woord:
        print("\n Goed gedaan!")
        print("Dat is het juiste woord:", woord)
    else:
        print("\n Jammer! Helaas verloren.")
        print("Het woord was:", woord)


# Hoofdprogramma
while True:
    speel_galgje()

    print("\nWil je nog een spel spelen?")
    print("1. Ja")
    print("2. Nee")

    keuze = input("Maak je keuze (1 of 2): ")

    if keuze == "1":
        continue
    elif keuze == "2":
        print("Oké, hopelijk zien we je terug!")
        break
    else:
        print("Ongeldige keuze. Het spel wordt afgesloten.")
        print("Oké, hopelijk zien we je terug!")
        break
