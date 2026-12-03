# Oppg4 Sparekalkulator Isak

def sparekalkulator():

    dekorasjon = "¨" * 60
    dekorasjon2 = "¤" * 60

    print(dekorasjon)
    print("Velkommen til sparekalkulatoren!")
    print(dekorasjon)
    
    # Spør om oppstarts beløp, innskudd per måned, antall år/ mnd. du sparer
    startbelop = float(input("Skriv inn startbeløp: "))
    innskudd = float(input("Skriv inn innskudd per måned: "))
    årlig_rente = float(input("Skriv inn årlig rente i prosent (Desimaltall skrives med punktum!): "))
    antall_år = int(input("Skriv inn antall år du sparer: "))

    print(dekorasjon)

    # Print utviklingen av sparebeløpet for hvert år
    print("Utvikling av sparebeløpet:")

    sluttsum = 0

    # formel for å finne totalt opptjent rente og sluttsum
    totalt_innskudd = startbelop + innskudd * 12 * antall_år
    opptjent_rente = sluttsum - totalt_innskudd

    for år in range(1, antall_år + 1):
        # Beregner beløpet etter hvert år med innskudd og rente
        belop_etter_år = startbelop * (1 + årlig_rente / 100) ** år + innskudd * 12 * ((1 + årlig_rente / 100) ** år - 1) / (årlig_rente / 100)
        print(f"Etter {år} år: {belop_etter_år:.2f} kr")
        sluttsum = belop_etter_år

    print(dekorasjon)

    # Utregning for sluttsum.
    totalt_innskudd = startbelop + innskudd * 12 * antall_år
    # Utregning for totalt opptjent rente.
    opptjent_rente = sluttsum - totalt_innskudd

    print(f"Sluttsum etter {antall_år} år: {sluttsum:.2f} kr")
    print(f"Totalt opptjent rente: {opptjent_rente:.2f} kr")
    # :.2f gjør sånn at jeg ikke får mer enn 2 desimaler.

    print(dekorasjon2)

    


