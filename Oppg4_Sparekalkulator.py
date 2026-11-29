# Oppg4 Sparekalkulator Isak
# Spør om oppstarts beløp, innskudd per måned, antall år/ mnd. du sparer
def sparekalkulator():
    startbelop = float(input("Skriv inn startbeløp: "))
    innskudd = float(input("Skriv inn innskudd per måned: "))
    årlig_rente = float(input("Skriv inn årlig rente i prosent: "))
    antall_år = int(input("Skriv inn antall år du sparer: "))


    # Print utviklingen av sparebeløpet for hvert år
    print("Utvikling av sparebeløpet:")

    sluttsum = 0

    # formel for å finne totalt opptjent rente og sluttsum
    totalt_innskudd = startbelop + innskudd * 12 * antall_år
    opptjent_rente = sluttsum - totalt_innskudd

    for år in range(1, antall_år + 1):
        # Beregn beløpet etter hvert år med innskudd og rente
        belop_etter_år = startbelop * (1 + årlig_rente / 100) ** år + innskudd * 12 * ((1 + årlig_rente / 100) ** år - 1) / (årlig_rente / 100)
        print(f"Etter {år} år: {belop_etter_år:.2f} kr")
        sluttsum = belop_etter_år

    totalt_innskudd = startbelop + innskudd * 12 * antall_år
    opptjent_rente = sluttsum - totalt_innskudd
    # Sluttsum

    # Totalt opptjent rente


