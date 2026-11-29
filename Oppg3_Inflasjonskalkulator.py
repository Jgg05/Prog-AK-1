# Oppg3 Inflasjonskalkulator Jonas
# Spør om prisen på varen og antall år, Kalkulerer økning over tid,
# viser økning for hvert år du velger grensa

# Pseudokode:
# 1. Skrive ut en velkomstmelding
# 2. Spør om prisen på varen
# 3. Spør om antall år
# 4. Spør om inflasjonsrate
# 5. Kalkuler økning for hvert år
# 6. Skriv ut Prisen på varen etter x år er y kr


def inflasjonskalkulator():
    # Starter kalkulatoren, setter opp dekorasjonene og printer velkomstmelding.
    dekorasjon = "¨" * 60
    dekorasjon2 = "¤" * 60
    dekorasjon3 = "=" * 60

    print(dekorasjon2)
    print("Velkommen til inflasjonskalkulatoren!")
    print(dekorasjon)

    # Spør bruker om prisen på varen, sjekker om input er gyldig og håndterer feil.
    while True:
        try:
            pris = float(input("Skriv inn prisen på varen i kroner: "))
            if pris < 0:
                print("Prisen kan ikke være negativ. Prøv igjen.")
                continue
            break
        except ValueError:
            print("Ugyldig input. Vennligst skriv inn et tall.")

    # Spør bruker om antall år, sjekker om input er gyldig og håndterer feil.
    while True:
        try:
            antall_år = int(input("Skriv inn antall år: "))
            if antall_år < 0:
                print("Antall år kan ikke være negativt. Prøv igjen.")
                continue
            break
        except ValueError:
            print("Ugyldig input. Vennligst skriv inn et heltall.")

    # Spør bruker om inflasjonsrate, sjekker om input er gyldig og håndterer feil.
    while True:
        try:
            inflasjonsrate = float(input("Skriv inn inflasjonsraten i prosent (f.eks. 2 for 2%): "))
            if inflasjonsrate < 0:
                print("Inflasjonsraten kan ikke være negativ. Prøv igjen.")
                continue
            break
        except ValueError:
            print("Ugyldig input. Vennligst skriv inn et tall.")


    # Kalkulerer økning for hvert år og skriver ut resultatet.
    for år in range(1, antall_år + 1):
        pris = pris * (1 + inflasjonsrate / 100)

    # Kalkulerer prisstigning i prosent etter antall år.
    prisstigning = (pris - pris / (1 + inflasjonsrate / 100) ** antall_år) / (pris / (1 + inflasjonsrate / 100) ** antall_år) * 100

    # Viser resultatene
    print(dekorasjon3)
    print("  RESULTATER")
    print(dekorasjon3)

    print("\n---Utvikling år for år---")
    print(f"Prisen på varen etter {år} år er {pris:.2f} kr")

    print("\n--- prisstigning i % ---")
    print(f"Prisstigningen etter {antall_år} år er {prisstigning:.2f} %")
