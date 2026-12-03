# Oppgave 8: Pensjon og livslønn

def pensjon_og_livslønn_kalkulator():
    # Leser startalder. Brukeren må skrive inn en alder fra og med 23 til og med 35.
    while True:
        try:
            startalder = int(input("Når er du ferdig utdannet innen IT? (23-35 år): "))
        except ValueError:
            print("Skriv inn alderen som et heltall.")
            continue
        if startalder >= 23 and startalder <= 35:
            break
        print("Startalderen må være fra 23 til 35 år.")

    # Leser pensjonsalder. Tillatt område er fra og med 62 til og med 75 år.
    while True:
        try:
            pensjonsalder = int(input("Når blir du pensjonist? (62-75 år): "))
        except ValueError:
            print("Skriv inn alderen som et heltall.")
            continue
        if pensjonsalder >= 62 and pensjonsalder <= 75:
            break
        print("Pensjonsalderen må være fra 62 til 75 år.")

    # Leser startlønn i kroner. Eksempel: 500000 betyr 500 000 kroner.
    while True:
        try:
            startlonn = int(input("Hva er startlønnen din per år? (400000-650000 kr): "))
        except ValueError:
            print("Skriv inn lønnen som et helt antall kroner.")
            continue
        if startlonn >= 400000 and startlonn <= 650000:
            break
        print("Startlønnen må være fra 400000 til 650000 kroner.")

    # Leser prosentverdiene. Desimalkomma og desimalpunktum godtas.
    while True:
        try:
            lonnsvekst_prosent = float(input("Hva er årlig lønnsvekst i prosent? (2-5): ").replace(",", "."))
        except ValueError:
            print("Skriv inn en prosent som et tall.")
            continue
        if lonnsvekst_prosent >= 2 and lonnsvekst_prosent <= 5:
            break
        print("Lønnsveksten må være fra 2 til 5 prosent.")

    while True:
        try:
            sparing_prosent = float(input("Hva er årlig pensjonssparing i prosent? (2-7): ").replace(",", "."))
        except ValueError:
            print("Skriv inn en prosent som et tall.")
            continue
        if sparing_prosent >= 2 and sparing_prosent <= 7:
            break
        print("Pensjonssparingen må være fra 2 til 7 prosent.")

    while True:
        try:
            avkastning_prosent = float(input("Hva er forventet årlig avkastning i prosent? (3-7): ").replace(",", "."))
        except ValueError:
            print("Skriv inn en prosent som et tall.")
            continue
        if avkastning_prosent >= 3 and avkastning_prosent <= 7:
            break
        print("Avkastningen må være fra 3 til 7 prosent.")

    # Gjør prosentene om til desimaltall, for eksempel 4 prosent blir 0.04.
    lonnsvekst = lonnsvekst_prosent / 100
    sparing = sparing_prosent / 100
    avkastning = avkastning_prosent / 100

    antall_arbeidsar = pensjonsalder - startalder
    alder = startalder
    arbeidsar = 1
    lonn = startlonn
    siste_ars_lonn = startlonn
    samlet_inntekt = 0
    pensjonsbeholdning = 0

    print("\nLønnsutvikling for utvalgte arbeidsår:")
    print("Alder       Arbeidsår       Årslønn")

    # Lønnen øker hvert år gjennom hele arbeidslivet. Den flater ikke ut.
    while arbeidsar <= antall_arbeidsar:
        samlet_inntekt = samlet_inntekt + lonn

        # Viser år 1, 5, 10, 15 og det siste arbeidsåret.
        if arbeidsar == 1 or arbeidsar == 5 or arbeidsar == 10 or arbeidsar == 15 or arbeidsar == antall_arbeidsar:
            print(str(alder) + "          " + str(arbeidsar) + "              " + str(round(lonn, 2)) + " kr")

        # Eksisterende pensjonssparing får årets avkastning før årets innskudd.
        pensjonsbeholdning = pensjonsbeholdning * (1 + avkastning)
        pensjonsbeholdning = pensjonsbeholdning + lonn * sparing

        siste_ars_lonn = lonn
        lonn = lonn * (1 + lonnsvekst)
        alder = alder + 1
        arbeidsar = arbeidsar + 1

    antall_pensjonsar = 85 - pensjonsalder
    pensjon_per_ar = pensjonsbeholdning / antall_pensjonsar
    pensjon_per_maned = pensjon_per_ar / 12

    print("\nRESULTAT")
    print("Siste årslønn før pensjon: " + str(round(siste_ars_lonn, 2)) + " kr")
    print("Samlet arbeidsinntekt før skatt: " + str(round(samlet_inntekt, 2)) + " kr")
    print("Estimert pensjonsbeholdning ved " + str(pensjonsalder) + " år: "
          + str(round(pensjonsbeholdning, 2)) + " kr")
    print("Pensjonen fordeles jevnt fram til fast uttaksalder på 85 år.")
    print("Estimert pensjon per år: " + str(round(pensjon_per_ar, 2)) + " kr")
    print("Estimert pensjon per måned: " + str(round(pensjon_per_maned, 2)) + " kr")
    print("Beregningen inkluderer ikke skatt eller folketrygd (NAV).")
    print("Det beregnes ikke avkastning etter pensjonsalder.")


