import hantera_telefonbok

while True:
    print("1. Visa alla kontakter")
    print("2. Sök efter ett telefonnummer")
    print("3. Lägg till ny kontakt")
    print("4. Ändra ett nummer")
    print("5. Ta bort ett kontakt")
    print("6. Avsluta")

    val = input("(1-6): ")

    if val == "1":
        print(hantera_telefonbok.lista_kontakter(hantera_telefonbok.telefonbok))

    elif val == "2":
        namn = input("Namn: ")
        resultat = hantera_telefonbok.sök_telefonnummer(hantera_telefonbok.telefonbok, namn)
        print(resultat)

    elif val == "3":
        namn = input("Namn: ")
        nummer = input("Nummer: ")
        print(hantera_telefonbok.lägg_till_ny_kontakt(hantera_telefonbok.telefonbok, namn, nummer))

    elif val == "4":
        namn = input("Namn: ")
        nytt_nummer = input("Nytt nummer: ")
        print(hantera_telefonbok.ändra_nummer(hantera_telefonbok.telefonbok, namn, nytt_nummer))

    elif val == "5":
        namn = input("Namn: ")
        print(hantera_telefonbok.ta_bort_kontakt(hantera_telefonbok.telefonbok, namn))

    elif val == "6":
        print("Programmet avslutas")
        break

    else:
        print("Ogiltigt val")
