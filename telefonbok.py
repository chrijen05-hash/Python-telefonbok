# Uppgift 1
skapa_telefonbok = {
    "Anna": "0701234567",
        "Erik": "0739876453",
        "Anders": "0745891231",
        "Lucy": "0707568931",
        "Aragorn": "0759851234"
                     }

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

print(sök_telefonnummer(telefonbok, "Anna"))
print(lista_kontakter(telefonbok))

