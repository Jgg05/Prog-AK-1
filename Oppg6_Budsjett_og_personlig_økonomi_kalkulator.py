# Oppg6 Budsjett og personlig økonomi
# Spør om inntekt og utgifter som levekostnader.
# Skal vise hva man har igjen til sparing etter alle avgifter og
# viser gjerne hvilke avgifterer som tar mest penger.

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


def budsjett_og_personlig_økonomi_kalkulator():
    print("Budsjettkalkulatoren er ikke ferdig implementert ennå.")