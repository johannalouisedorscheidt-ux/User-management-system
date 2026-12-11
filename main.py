# Här har jag skapat en funkion där man lägger till användare och annan information
def add_user(users):
    namn = input("Ange namn: ")
    alder = input("Ange ålder: ")
    epost = input("Ange e-post: ")

    user = {
        "namn": namn,
        "ålder": alder,
        "e-post": epost
    }

    users.append(user)
    print("Användaren har lagts till.")


# Här är en funktion där man söker efter en användare
def search_user(users):
    sokord = input("Skriv namn eller e-post att söka efter: ")

    hittad = False

    for user in users:
       if sokord in user["namn"] or sokord in user["e-post"]:
            print("\nNamn:", user["namn"])
            print("Ålder:", user["ålder"])
            print("E-post:", user["e-post"])
            hittad = True

    if hittad == False:
        print("Ingen användare hittades.")


# Detta är en funktion som visar alla användare
def show_users(users):
    if len(users) == 0:
        print("Det finns inga användare.")
        return
    
# När denna kod körs, sorteras alla användare alfabetiskt efter namn

    users = sorted(users, key=lambda u: u["namn"])
        

    for user in users:
        print("\nNamn:", user["namn"])
        print("Ålder:", user["ålder"])
        print("E-post:", user["e-post"])


# Har skapat upp en så kallad huvudfunktion som sköter både meny och programflöde
def main():
    users = []

    while True:
        print("Välkommen!")
        print("\n1. Lägg till användare")
        print("2. Sök användare")
        print("3. Visa alla användare")
        print("4. Avsluta")

        choice = input("Välj ett alternativ: ")

        if choice == "1":
            add_user(users)
        elif choice == "2":
            search_user(users)
        elif choice == "3":
            show_users(users)
        elif choice == "4":
            print("Programmet avslutas.")
            break
        else:
            print("Ogiltigt val, försök igen.")


# Genom att jag skapade funktionen main, startar programmet och hela menyn visas. 
main()

