# Oppgave 8: Pensjon og livslønn
  

def pensjon_og_livslønn_kalkulator():

    Startalder = int(input("Når er du ferdig utdannet innen IT? "))
    Pensjonsalder = int(input("Når blir du pensjonist? Hvor lenge skal du jobbe til? "))
    Startlonn = int(input("Hva er din startlønn? "))
    arlig_lonnsvekst_prosent = float(input("Hva er din årlig lønnsvekst? I prosent er du snill "))
    pensjonssparing_prosent  = float(input("Hva er din årlig pensjonssparing? I prosent er du snill "))
    arlig_avkastning_prosent  = float(input("Hva er din årlig avkastning? I prosent er du snill "))


    arlig_lonnsvekst = arlig_lonnsvekst_prosent / 100
    pensjonssparing  = pensjonssparing_prosent / 100
    arlig_avkastning = arlig_avkastning_prosent / 100


                                   