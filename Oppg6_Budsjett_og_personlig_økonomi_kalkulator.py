# Oppg6 Budsjett og personlig økonomi
# Spør om inntekt og utgifter som levekostnader.
# Skal vise hva man har igjen til sparing etter alle avgifter og
# viser gjerne hvilke avgifterer som tar mest penger.

def budsjett_og_personlig_økonomi_kalkulator():
    # setter opp kategorier for utgifter
    utgifts_kategorier = {
        "bolig": 0,
        "strøm": 0,
        "mat": 0,
        "transport": 0,
        "telefon/internett": 0,
        "forsikring": 0,
        "helse": 0,
        "fritid": 0,
        "andre utgifter": 0
    }

    # Variabel som har største utgift
    største_utgift = None
    største_utgift_beløp = None

    # Starter kalkulatoren, setter opp dekorasjonene og printer velkomstmelding.
    dekorasjon = "¨" * 60
    dekorasjon2 = "¤" * 60
    dekorasjon3 = "=" * 60
    print(dekorasjon2)
    print("Velkommen til Budsjett og personlig økonomi kalkulatoren!")
    print(dekorasjon)
    print("Budsjettet gjelder én måned.")
    print(dekorasjon)

    # Spør bruker om månedlig inntekt, Kontroller at den er et gyldig tall større enn 0.
    while True:
        try:
            inntekt = float(input("Hva er din månedlige inntekt? "))
            if inntekt <= 0:
                print("Vennligst oppgi en gyldig inntekt (et positivt tall).")
            else:
                break
        except ValueError:
            print("Vennligst oppgi en gyldig tallverdi.")

    # Spør bruker om månedlige utgifter for hver kategori, Kontroller at beløpet er et gyldig tall og ikke negativt. Lar bruker "skippe" en kategori ved å skrive 0.
    for kategori in utgifts_kategorier:
        while True:
            try:
                utgift = float(input(f"Hva er din månedlige utgift for {kategori}? skriv 0 hvis du ikke har noen utgifter i denne kategorien. "))
                if utgift < 0:
                    print("Vennligst oppgi en gyldig utgift (et positivt tall).")
                else:
                    utgifts_kategorier[kategori] = utgift
                    break
            except ValueError:
                print("Vennligst oppgi en gyldig tallverdi.")

    # Kalkulerer sum av utgifter, månedsresultat, årsinntekt, årsutgifter og årsresultat.
    sum_utgifter = sum(utgifts_kategorier.values())
    månedsresultat = inntekt - sum_utgifter
    årsinntekt = inntekt * 12
    årsutgifter = sum_utgifter * 12
    årsresultat = månedsresultat * 12


    # Viser resultater
    print(dekorasjon3)
    print("  RESULTATER")
    print(dekorasjon3)

    # Viser inntekt per måned og år.
    print("\n--- Inntekt ---")
    print(f"Månedsinntekt: {inntekt:.2f} kr")
    print(f"Årsinntekt: {årsinntekt:.2f} kr")

    # Skriver ut utgifter per kategori som har verdi større enn 0
    print("\n--- Utgifter ---")
    for kategori, utgift in utgifts_kategorier.items():
        if utgift > 0:
            andel = (utgift / inntekt) * 100
            print(f"{kategori}: {utgift:.2f} kr ({andel:.1f} % av inntekten)")
    print(dekorasjon)
    print(f"Totalt utgifter: {sum_utgifter:.2f} kr")
    print(f"Årsutgifter: {årsutgifter:.2f} kr")

    # Viser hva bruker har igjen i måneden og hvis det er samme utregnet for hele året. 
    print("\n--- Resultat ---")
    print(f"Månedsresultat: {månedsresultat:.2f} kr")
    print(f"Årsresultat med samme månedsresultat: {årsresultat:.2f} kr")

    # Viser anbefelinger på kutt i utgifter basert på resultatene.
    print("\n--- Anbefalinger ---")
    if månedsresultat < 0:
        print("Du har et underskudd i budsjettet. Vurder å kutte ned på utgifter")
        for kategori, utgift in utgifts_kategorier.items():
            if største_utgift_beløp is None or utgift > største_utgift_beløp:
                største_utgift_beløp = utgift
                største_utgift = kategori
        print(f"Største utgiftspost er {største_utgift}: {største_utgift_beløp:.2f} kr per måned.")
    # Viser anbefalinger for sparing hvis det er et overskudd i budsjettet.
    else:
        anbefalt_sparing_min = inntekt * 0.10
        anbefalt_sparing_maks = inntekt * 0.20
        årlig_anbefalt_sparing_min = anbefalt_sparing_min * 12
        årlig_anbefalt_sparing_maks = anbefalt_sparing_maks * 12
        print("Du har et overskudd i budsjettet. Vurder å sette av penger til sparing.")
        print(f"Anbefalt sparebeløp per måned: {anbefalt_sparing_min:.2f} kr - {anbefalt_sparing_maks:.2f} kr")
        print(f"Anbefalt sparebeløp per år: {årlig_anbefalt_sparing_min:.2f} kr - {årlig_anbefalt_sparing_maks:.2f} kr")

    print(dekorasjon3)
    print(dekorasjon2)

############################################################################
# Det er mulig å bruke denne koden for å fjerne mellomrom og ikke-brytende mellomrom fra inntekts-tekst,
# men det er ikke implementert i denne versjonen da det er utenfor PE1.
# Koden gjør det mulig for bruker å skrive inn inntekt med mellomrom eller ikke-brytende mellomrom,
# og programmet vil fortsatt kunne tolke det som et tall.

# inntekt_tekst = inntekt_tekst.replace(" ", "")
# inntekt_tekst = inntekt_tekst.replace("\u00a0", "")

# Med denne koden er det også sett for seg at variabelen inntekt byttes med inntekt_tekst + flere endringer.
############################################################################



# Pseudokode:
#
# START
#   Fortell brukeren at budsjettet gjelder én måned.
#   Les inn månedlig inntekt. Kontroller at den er et gyldig tall større enn 0.
#
#   Opprett forhåndsdefinerte kategorier:
#       bolig, strøm, mat, transport, telefon/internett,
#       forsikring, helse, fritid og andre utgifter
#   Sett utgiftene i alle kategoriene til 0.
#
#   FOR hver kategori:
#       Les inn månedlig utgift for kategorien.
#       Kontroller at beløpet er et gyldig tall og ikke negativt.
#       Lagre beløpet i kategorien.
#
#   sum_utgifter = summen av utgiftene i alle kategoriene
#   månedsresultat = inntekt - sum_utgifter
#   årsinntekt = inntekt * 12
#   årsutgifter = sum_utgifter * 12
#   årsresultat = månedsresultat * 12
#
#   FOR hver kategori:
#       andel_av_inntekt = kategoriens utgift / inntekt * 100
#       Vis kategorien, beløpet per måned og andelen av inntekten
#   Vis sum_utgifter per måned og årsutgifter per år
#   Vis månedsresultat og årsresultat som overskudd eller underskudd
#
#   Hvis månedsresultat < 0:
#       Vis at budsjettet går i underskudd
#       Finn den største utgiftsposten og foreslå å undersøke mulige kutt
#   Ellers:
#       anbefalt_sparing_min = inntekt * 0.10
#       anbefalt_sparing_maks = inntekt * 0.20
#       Vis anbefalt sparebeløp per måned og per år (beløp * 12)
#       Hvis månedsresultat < anbefalt_sparing_min:
#           Foreslå å redusere den største utgiftsposten
#       Ellers:
#           Foreslå å sette av 10–20 % av inntekten til sparing
# SLUTT