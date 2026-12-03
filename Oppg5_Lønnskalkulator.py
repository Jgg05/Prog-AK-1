# Oppg5 Lønnskalkulator # KAIFI LAIFI SIN
#  Spør om timelønn, arbeidstimer i uka overtid inkludert, evt. tillegg for overtid og  Regner ut brutto og netto årslønn og månedslønn.

def lønnskalk(timelønn, timer_uke, overtidstimer_mnd, overtids_tillegg, skatteprosent):
    # Bruker 4 uker per måned som en forenklet beregning.
    ordiner_lonn = timelønn * timer_uke * 4 * 12

    # Overtid betales med timelønn pluss det faste tillegget per time.
    overtidsbetaling = overtidstimer_mnd * (timelønn + overtids_tillegg) * 12

    brutto_lonn_ar = overtidsbetaling + ordiner_lonn
    brutto_lonn_mnd = brutto_lonn_ar // 12

    # Skatten beregnes som en prosent av brutto årslønn.
    skattetrekk = brutto_lonn_ar * skatteprosent // 100

    lonn_etter_skatt_ar = brutto_lonn_ar - skattetrekk
    lonn_etter_skatt_mnd = lonn_etter_skatt_ar // 12

    print("Ordinær lønn er ", ordiner_lonn,  " kr i året.")
    print("Overtidsbetaling er ", overtidsbetaling, " kr i året.\n")
    print("Brutto lønn per år er ", brutto_lonn_ar, " kr i året.")
    print("Brutto lønn i mnd er ", brutto_lonn_mnd, " kr i mnd.\n")

    print("Skattetrekk er ", skattetrekk, " kr i året.\n")

    print("Lønn etter skatt er ", lonn_etter_skatt_ar, " kr i året.")
    print("Lønn etter skatt er ", lonn_etter_skatt_mnd, " kr i mnd.")



def lønnskalkulator():
    try:
        timelønn = float(input("Skriv inn timelønn: "))
        timer_uke = float(input("Skriv inn arbeidstimer per uke: "))
        overtidstimer_mnd = float(input("Skriv inn overtidstimer per måned: "))
        overtids_tillegg = float(input("Skriv inn overtids tillegg per time: "))
        skatteprosent = float(input("Skriv inn skatteprosent: "))
    except (ValueError, EOFError):
        print("Ugyldig tall.")
        return

    # Avviser negative verdier før lønnen beregnes.
    if timelønn < 0 or timer_uke < 0 or overtidstimer_mnd < 0 or overtids_tillegg < 0 or skatteprosent < 0:
        print("Du kan ikke skrive inn negative tall.")
        return

    lønnskalk(timelønn, timer_uke, overtidstimer_mnd, overtids_tillegg, skatteprosent)

