import numpy as np

def simuleer_batterij(verbruik, zonneproductie, batterij_grootte):
    batterij_lading = 0
    energie_opgeslagen = 0
    energie_tekort = 0

    for v, z in zip(verbruik, zonneproductie):
        overschot = z - v
        if overschot > 0:  # Overschot opslaan
            batterij_lading = min(batterij_grootte, batterij_lading + overschot)
        else:  # Tekort aanvullen
            if batterij_lading >= abs(overschot):
                batterij_lading += overschot  # Negatieve waarde trekt af
            else:
                energie_tekort += abs(overschot) - batterij_lading
                batterij_lading = 0

    return energie_tekort

# Test met fictieve data
verbruik = np.random.uniform(0.5, 2, 96)  # 96 kwartieren in een dag
zonneproductie = np.random.uniform(0, 3, 96)
batterij_grootte = 5  # kWh

tekort = simuleer_batterij(verbruik, zonneproductie, batterij_grootte)
print(f"Energie tekort met batterij van {batterij_grootte} kWh: {tekort:.2f} kWh")

from scipy.optimize import minimize

res = minimize(lambda b: simuleer_batterij(verbruik, zonneproductie, b), x0=[5], bounds=[(0, 20)])
print(f"Optimale batterijgrootte: {res.x[0]:.2f} kWh")
