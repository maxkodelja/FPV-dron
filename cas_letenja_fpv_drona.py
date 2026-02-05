# Program za izračun časa letenja FPV drona
print("Izračun časa letenja FPV drona")

print()

print("Program je namenjen uporabnikom, ki želijo na enostaven način oceniti, kako dolgo lahko dron leti glede na lastnosti baterije in porabo energije.")

print()

print("Uporabnik vnese kapaciteto baterije v miliamperurah (mAh), napetost baterije v voltih (V) in povprečni tok drona v amperih (A). Program nato iz kapacitete in napetosti izračuna energijo baterije v vatnih urah (Wh). S pomočjo napetosti in toka izračuna porabo energije drona v vatih (W).Na podlagi izračunane energije in porabe program izračuna čas letenja FPV drona v urah, ki ga nato pretvori v minute. Na koncu program izpiše povprečno porabo drona in približen čas letenja v minutah.")

print()

kapaciteta = float(input("Vnesite kapaciteto baterije v mAh: "))
napetost = float(input("Vnesite napetost baterije v voltih (V): "))
tok = float(input("Vnesite povprečni tok drona v amperih (A): "))

# Pretvorba kapacitete
kapacitetaAh = kapaciteta / 1000

# Izračun energije baterije
energija = kapacitetaAh * napetost

# Izračun porabe energije
poraba = napetost * tok

# Izračun časa letenja
cas = energija / poraba
casMin = cas * 60

print()

# Končni izpis
print("Povprečna poraba FPV drona je", round(poraba, 2), "W.")
print("Čas letenja FPV drona je približno", round(casMin, 2), "minut.")
