# Oppg5 Lønnskalkulator # KAIFI LAIFI SIN
#  Spør om timelønn, arbeidstimer i uka overtid inkludert, evt. tillegg for overtid og  Regner ut brutto og netto årslønn og månedslønn.

# Funksjonen regner ut lønn og skriver resultatene ut.
# Verdiene kommer fra inputen som leses i lønnskalkulator().
def lønnskalk(timelønn, timer_uke, overtidstimer_mnd, overtids_tillegg, skatteprosent):
    # Regner ut ordinær årslønn med 4 uker per måned og 12 måneder per år.
    ordiner_lonn = timelønn * timer_uke * 4 * 12

    # Regner ut overtidsbetaling for et helt år.
    overtidsbetaling = overtidstimer_mnd * (timelønn + overtids_tillegg) * 12

    # Legger sammen ordinær lønn og overtidsbetaling for å finne brutto lønn.
    brutto_lonn_ar = overtidsbetaling + ordiner_lonn
    brutto_lonn_mnd = brutto_lonn_ar // 12

    # Regner ut skattetrekket fra brutto årslønn.
    skattetrekk = brutto_lonn_ar * skatteprosent // 100

    # Trekker skatten fra lønnen og regner ut månedslønn etter skatt.
    lonn_etter_skatt_ar = brutto_lonn_ar - skattetrekk
    lonn_etter_skatt_mnd = lonn_etter_skatt_ar // 12

    # Skriver ut lønnsresultatene.
    print("Ordinær lønn er ", ordiner_lonn,  " kr i året.")
    print("Overtidsbetaling er ", overtidsbetaling, " kr i året.\n")
    print("Brutto lønn per år er ", brutto_lonn_ar, " kr i året.")
    print("Brutto lønn i mnd er ", brutto_lonn_mnd, " kr i mnd.\n")

    print("Skattetrekk er ", skattetrekk, " kr i året.\n")

    print("Lønn etter skatt er ", lonn_etter_skatt_ar, " kr i året.")
    print("Lønn etter skatt er ", lonn_etter_skatt_mnd, " kr i mnd.")



# Denne funksjonen spør brukeren om tallene kalkulatoren trenger.
def lønnskalkulator():
    try:
        # Leser inn lønn, arbeidstid, overtidstillegg og skatteprosent.
        timelønn = float(input("Skriv inn timelønn: "))
        timer_uke = float(input("Skriv inn arbeidstimer per uke: "))
        overtidstimer_mnd = float(input("Skriv inn overtidstimer per måned: "))
        overtids_tillegg = float(input("Skriv inn overtids tillegg per time: "))
        skatteprosent = float(input("Skriv inn skatteprosent: "))
    except (ValueError, EOFError):
        print("Ugyldig tall.")
        return

    # Stopper kalkulatoren dersom minst én verdi er negativ.
    if timelønn < 0 or timer_uke < 0 or overtidstimer_mnd < 0 or overtids_tillegg < 0 or skatteprosent < 0:
        print("Du kan ikke skrive inn negative tall.")
        return

    # Sender inputverdiene videre til funksjonen som regner ut lønnen.
    lønnskalk(timelønn, timer_uke, overtidstimer_mnd, overtids_tillegg, skatteprosent)

