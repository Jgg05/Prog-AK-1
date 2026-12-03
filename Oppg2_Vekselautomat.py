# Oppg2 Vekselautomat KAIF

def vekselautomat():
    dekorasjon = "¨" * 60

    try:
        pris = int(input("Hvor mye koster varen din? "))
        belop = int(input("Hvor mye betaler du med? "))
    except (ValueError, EOFError):
        print("Ugyldig tall.")
        return

    if pris < 0 or belop < 0:
            print("Du kan ikke skrive inn negative tall.")
            return

    sum = belop - pris

    print(dekorasjon)
    print("Du skal få tilbake", sum, "kr.")

    # Valørene må stå fra størst til minst for at vekselen skal beregnes riktig.
    sedler_og_mynter = [
        (1000, "tusenlapp"),
        (500, "femhundrelapp"),
        (200, "tohundrelapp"),
        (100, "hundrelapp"),
        (50, "femtilapp"),
        (20, "tjuekroner"),
        (10, "tikroner"),
        (5, "femkroner"),
        (1, "enkroner"),
    ]

    rest = sum
    print("Du får:")

    # Heltallsdivisjon finner antallet; resten blir beløpet som fortsatt må veksles.
    for verdi, navn in sedler_og_mynter:
        antall = rest // verdi
        rest %= verdi

        if antall > 0:
            print(antall, navn)
#