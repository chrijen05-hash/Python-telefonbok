# Uppgift 1
skapa_telefonbok = { "Anna": "0701234567",
        "Erik": "0739876453",
        "Anders": "0745891231",
        "Lucy": "0707568931",
        "Aragorn": "0759851234"}

#Uppgift 2
def sök_telefonnummer(telefonbok, namn):
    if namn in telefonbok:
        return telefonbok[namn]
    else:
        return "Kontakten finns inte."

# Uppgift 3
def lista_kontakter(telefonbok):
    for namn, nummer in telefonbok.items():
        print(namn, nummer)


telefonbok = skapa_telefonbok

# Del 2

def lägg_till_ny_kontakt(telefonbok, namn, nummer):
    if namn not in telefonbok:
        telefonbok[namn] = nummer
        print("Kontakten har lagts till")
    else:
        print("Kontakten finns redan")

def ta_bort_kontakt(telefonbok, namn):
    if namn in telefonbok:
        del telefonbok[namn]
        print("Kontakten har tagits bort")
    else:
        print("Kontakten hittades inte")

def ändra_nummer(telefonbok, namn, nytt_nummer):
    if namn in telefonbok:
        telefonbok[namn] = nytt_nummer
        return "Numret har uppdaterats."
    else:
        return "Kontakten finns inte."