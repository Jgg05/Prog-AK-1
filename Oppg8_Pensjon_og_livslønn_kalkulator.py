# Oppgave 8: Pensjon og livslønn
  

def pensjon_og_livslønn_kalkulator():

    Startalder = int(input(«Når er du ferdig utdannet innen IT?»))
#23-35 range er tillat
    Pensjonsalder = int(input(«Når blir du pensjonist? Hvor lenge skal du jobbe til?»)
#62-75 f.eks. dette blir rangen, ikke høyere eller lavere enn dette.
    Startlonn = int(input(«Hva er din startlønn?»))
#kan være 400-650 k rangen, mest realistisk for IT
    arlig_lonnsvekst = float(input(«Hva er din årlig lønnsvekst? I prosent er du snill»))
#2-5% range
    Pensjonssparing = float(input(«Hva er din årlig pensjonssparing? I prosent er du snill»))
#2-7% range
    arlig_avkastning = float(input(«Hva er din årlig avkastning? I prosent er du snill»))
#3-7% range
#Bruker må prøve på nytt hvis inputen som er skrevet ikke tilhører rangen