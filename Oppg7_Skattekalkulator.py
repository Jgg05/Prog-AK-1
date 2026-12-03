# Oppg7_Skattekalkulator Jonas
# Spør om nettolønn, regner resten selv. Oppgir alle avgifter og skatt man betaler,
# viser også skattesatsen og lønn og månedslønn 

# Lager en funksjon for skattekalkulatoren
def skattekalkulator():
    def skattegrenser(brutto):
        grenser = [226100, 318300, 725050, 980100, 1467200]
        satser = [0.017, 0.04, 0.137, 0.168, 0.178]

        skatt = 0
        for i, sats in enumerate(satser):
            nedre_grense = grenser[i]
            øvre_grense = grenser[i + 1] if i + 1 < len(grenser) else brutto
            skatt += max(0, min(brutto, øvre_grense) - nedre_grense) * sats

        return skatt

    def les_belop(sporsmal):
        while True:
            try:
                belop = float(input(sporsmal).replace(",", "."))
            except ValueError:
                print("Ugyldig tall. Skriv for eksempel 350000 eller 350000,50.")
                continue
            except EOFError:
                print("\nProgrammet avsluttes fordi det ikke kom mer input.")
                return None

            if belop < 0:
                print("Beløpet kan ikke være negativt.")
            else:
                return belop

    # Start
    # Definerer faste verdier
    ALMINNELIG_SKATT_PROSENT = 0.22
    TRYGDEAVGIFT_PROSENT = 0.076
    MINSTEFRADRAG_PROSENT = 0.46
    MINSTEFRADRAG_MAKS = 90000
    PERSONFRADRAG = 100000


    # Starter kalkulatoren, setter opp dekorasjonene og printer velkomstmelding.
    dekorasjon = "¨" * 60
    dekorasjon2 = "¤" * 60
    dekorasjon3 = "=" * 60
    print(dekorasjon2)
    print("Velkommen til skattekalkulatoren!")
    print(dekorasjon)
    
    # Spør bruker om brutto årsinntekt
    brutto = les_belop("Skriv inn brutto årsinntekt: ")
    if brutto is None:
        return
    print(dekorasjon)

    # Spør om bruker har fradrag.
    while True:
        try:
            har_fradrag = input("Har du fradrag? (ja/nei): ").strip().lower()
        except EOFError:
            print("\nProgrammet avsluttes fordi det ikke kom mer input.")
            return

        if har_fradrag == "ja":
            fradrag = les_belop("Skriv inn fradrag i kroner: ")
            if fradrag is None:
                return
            break
        elif har_fradrag == "nei":
            fradrag = 0
            break
        else:
            print("Svar ja eller nei.")
    print(dekorasjon2)

    # Beregner minstefradrag
    minstefradrag = brutto * MINSTEFRADRAG_PROSENT
    minstefradrag = min(minstefradrag, MINSTEFRADRAG_MAKS)

    # Beregner alminnelig inntekt
    alminnelig_inntekt = brutto - minstefradrag - PERSONFRADRAG
    alminnelig_inntekt = alminnelig_inntekt - fradrag
    alminnelig_inntekt = max(alminnelig_inntekt, 0)

    # Beregner skatten  
    skatt_alminnelig = alminnelig_inntekt * ALMINNELIG_SKATT_PROSENT
    trinnskatt = skattegrenser(brutto)
    trygdeavgift = brutto * TRYGDEAVGIFT_PROSENT

    # Beregner total skatt, netto og skatteprosent
    total_skatt = skatt_alminnelig + trinnskatt + trygdeavgift
    netto = brutto - total_skatt
    skatteprosent = total_skatt / brutto * 100 if brutto > 0 else 0

    # Viser resultatene
    print(dekorasjon3)
    print("  RESULTATER")
    print(dekorasjon3)

    print("\n--- Inntekt ---")
    print(f"Brutto årslønn: {brutto:.2f} kr")
    print(f"Brutto per måned: {brutto / 12:.2f} kr")

    print("\n--- Fradrag ---")
    print(f"Fradrag: {fradrag:.2f} kr")
    print(f"Minstefradrag: {minstefradrag:.2f} kr")
    print(f"Personfradrag: {PERSONFRADRAG:.2f} kr")
    print(f"Alminnelig inntekt: {alminnelig_inntekt:.2f} kr")

    print("\n--- Skatt og avgifter ---")
    print(f"Skatt på alminnelig inntekt: {skatt_alminnelig:.2f} kr")
    print(f"Trinnskatt: {trinnskatt:.2f} kr")
    print(f"Trygdeavgift: {trygdeavgift:.2f} kr")
    print(f"Total skatt: {total_skatt:.2f} kr")
    print(f"Effektiv skattesats: {skatteprosent:.2f} %")

    print("\n--- Netto lønn ---")
    print(f"Netto årslønn: {netto:.2f} kr")
    print(f"Netto per måned: {netto / 12:.2f} kr")
    print(dekorasjon3)
    print(dekorasjon2)


############################################################################
# Mulighet til å formatere tallene til å vise tusenskiller og to desimaler,
# men det er ikke implementert i denne versjonen da det er utenfor PE1.

# F.eks.:
# brutto = 600000
# print(f"Brutto årslønn: {brutto:,.2f} kr")
# Output vil bli: Brutto årslønn: 600,000.00 kr

# for å få formatet til å bli "600 000,00 kr" kan man bruke:
# tall = f"{brutto:,.2f}".replace(",", " ").replace(".", ",")
############################################################################