# Oppg3 Inflasjonskalkulator Jonas
# Spør om prisen på varen og antall år, Kalkulerer økning over tid,
# viser økning for hvert år du velger grensa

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
            print("Ugyldig input. Vennligst skriv inn et tall uten mellomrom.")

    # Spør bruker om antall år, sjekker om input er gyldig og håndterer feil.
    while True:
        try:
            antall_år = int(input("Skriv inn antall år: "))
            if antall_år <= 0:
                print("Antall år må være positivt. Prøv igjen.")
                continue
            break
        except ValueError:
            print("Ugyldig input. Vennligst skriv inn et heltall.")

    # Spør om inflasjonsraten er den samme hvert år.
    while True:
        samme_inflasjon = input("Er inflasjonsraten den samme for hvert år? (ja/nei): ").strip().lower()
        if samme_inflasjon in ("ja", "nei"):
            break
        print("Skriv enten ja eller nei.")

    # Lager en tom liste for å lagre inflasjonsrater for hvert år.
    årlige_inflasjonsrater = []

    #kjører om bruker svarer ja på om inflasjonsraten er det samme hvert år.
    if samme_inflasjon == "ja":
        while True:
            try:
                inflasjonsrate = float(input("Skriv inn inflasjonsraten i prosent (f.eks. 2 for 2%): "))
                if inflasjonsrate < 0:
                    print("Inflasjonsraten kan ikke være negativ. Prøv igjen.")
                    continue
                break
            except ValueError:
                print("Ugyldig input. Vennligst skriv inn et tall.")

        årlige_inflasjonsrater = [inflasjonsrate] * antall_år
    # Kjører om bruker svarer nei på om inflasjonsraten er det samme hvert år.
    else:
        for år in range(1, antall_år + 1):
            while True:
                try:
                    inflasjonsrate = float(input(f"Skriv inn inflasjonsraten for år {år} i prosent: "))
                    if inflasjonsrate < 0:
                        print("Inflasjonsraten kan ikke være negativ. Prøv igjen.")
                        continue
                    break
                except ValueError:
                    print("Ugyldig input. Vennligst skriv inn et tall.")

            årlige_inflasjonsrater.append(inflasjonsrate)

    # Kalkulerer økning for hvert år
    startpris = pris
    kumulativ_faktor = 1

    # Lager en overskrift for resultatene
    print(dekorasjon3)
    print("  RESULTATER")
    print(dekorasjon3)
    # Lager en tabell for å vise inflasjon, fremtidig pris og kjøpekraft for hvert år.
    print(f"{'År':<5} {'Inflasjon':<12} {'Fremtidig pris':<18} {'Kjøpekraft av startbeløpet':<28}")

    # Kalkulerer fremtidig pris og kjøpekraft for hvert år basert på inflasjonsraten.
    for år, inflasjonsrate in enumerate(årlige_inflasjonsrater, start=1):
        kumulativ_faktor *= 1 + inflasjonsrate / 100
        fremtidig_pris = startpris * kumulativ_faktor
        kjøpekraft = startpris / kumulativ_faktor

        print(
            f"{år:<5} "
            f"{inflasjonsrate:<12.2f}% "
            f"{fremtidig_pris:<18.2f} kr "
            f"{kjøpekraft:.2f} kr"
        )

    samlet_prisstigning = (kumulativ_faktor - 1) * 100

    # Lager samlet visning av prisstigning etter antall år.
    print("\n--- prisstigning i % ---")
    print(f"Samlet prisstigning: {samlet_prisstigning:.2f} %")

    # Legger til utskrift av fremtidig pris og kjøpekraft i dagens kroner
    print("\n--- Fremtidig pris og kjøpekraft ---")
    print(f"Fremtidig pris etter perioden: {fremtidig_pris:.2f} kr")
    print(f"Kjøpekraft i dagens kroner: {kjøpekraft:.2f} kr")
    print(dekorasjon3)
    print(dekorasjon2)


# Pseudokode:
# 1. Skrive ut en velkomstmelding
# 2. Spør om prisen på varen
# 3. Spør om antall år
# 4. Spør om inflasjonsrate
# 5. Kalkuler økning for hvert år
# 6. Skriv ut Prisen på varen etter x år er y kr