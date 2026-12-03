# Oppg1 Momskalkulator ISAK

# Utregninger for pris mod og uten moms
def med_moms(pris, momsprosent):
    totalpris = pris * (1 + momsprosent / 100)
    return round(totalpris, 1)
def uten_moms(pris, momsprosent):
    totalpris = pris * (1 - momsprosent / 100)
    return round(totalpris, 1)

# Definerer at dette er mom's calculator til menyen.
def momskalkulator():
    # Lister som er i bruk hvis brukeren har flere varer.
    varepris = []
    momsliste = []
    inkl_moms = []
    dekorasjon = "¨" * 60
    dekorasjon2 = "¤" * 60

    print(dekorasjon)
    print("Velkommen til momskalkulatoren!")
    # Hele denne while-løkka kaller jeg for informasjonssamleren!
    while True:
        print(dekorasjon)
        try:
            pris = float(input("Skal du ikke kjøpe noe eller er ferdig skriver du 0\nHvor mye koster varen du skal kjøpe?\nBeløp: "))
        except (ValueError, EOFError):
            print("Ugyldig beløp.")
            continue

        
        if pris == 0:
            break

        print(dekorasjon)
        try:
            momsprosent = float(input("Skriv inn momsprosenten 0, 12, 15 eller 25: "))
        except (ValueError, EOFError):
            print("Ugyldig momsprosent.")
            continue

        print(dekorasjon)
        while True:
            try:
                moms_med = input("Er momsen inkludert i prisen? (Ja/Nei): ").strip().lower()
            except EOFError:
                print("Ugyldig input.")
                continue
            # her velger man hvilken utregning som jeg definerte på toppen
            if moms_med == "ja":
                inkl_moms.append(1)
                break
            elif moms_med == "nei":
                inkl_moms.append(0)
                break
            else:
                print("Ugyldig input. Skriv 'ja' eller 'nei'.")

        varepris.append(pris)
        momsliste.append(momsprosent)

    total = 0
    moms_12 = 0
    moms_15 = 0
    moms_25 = 0

    print(dekorasjon)

    # utregning og print av med og uten moms og samlet momskostnad.
    for i in range(len(varepris)):
        if inkl_moms[i] == 1:
            total_u_moms = uten_moms(varepris[i], momsliste[i])
            total_m_moms = varepris[i]
        else:
            total_m_moms = med_moms(varepris[i], momsliste[i])
            total_u_moms = varepris[i]

        print(f"Totalpris med moms: {total_m_moms}kr")
        print(f"Totalpris uten moms: {total_u_moms}kr")
        print("Samlet momskostnad:", total_m_moms - total_u_moms)

        print(dekorasjon)

        # Utregning for bare moms, for å vise hvor mange kr moms som er betalt.
        total += total_m_moms
        if momsliste[i] == 12:
            moms_12 += total_m_moms - total_u_moms
        elif momsliste[i] == 15:
            moms_15 += total_m_moms - total_u_moms
        elif momsliste[i] == 25:
            moms_25 += total_m_moms - total_u_moms

    # Printer ut hvilken momsprosent som er valgt
    print(f"Totalsummen ble: {total}kr")
    if moms_12 > 0:
        print(f"Hvor mange kroner du betalte tilsammen på 12% momssats: {moms_12}kr")
    if moms_15 > 0:
        print(f"Hvor mange kroner du betalte tilsammen på 15% momssats: {moms_15}kr")
    if moms_25 > 0:
        print(f"Hvor mange kroner du betalte tilsammen på 25% momssats: {moms_25}kr")

    print(dekorasjon2)