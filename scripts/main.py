from scripts.input_config import InputConfig
from scripts.battery import Batterij
from scripts.photovoltaic import ZonnepanelenSysteem
from scripts.Warmtepomp import Warmtepomp
from weather_api import geocode_adres, download_openweather_hourly
import time

def start_simulatie():
    config = InputConfig()

    batterij = Batterij(
        config.batterij_capaciteit_kwh,
        config.batterij_rendement,
        config.batterij_max_laadvermogen_kw
    )

    zonnepanelen = ZonnepanelenSysteem(
        config.aantal_panelen,
        config.vermogen_per_paneel_kwp,
        config.paneel_orientatie,
        config.paneel_hellingshoek
    )

    warmtepomp = Warmtepomp(
        config.warmtepomp_cop,
        config.warmtepomp_vermogen_kw
    )

    print("Simulatie gestart met:")
    print(f"  - Batterij capaciteit: {batterij.capaciteit} kWh")
    print(f"  - Aantal panelen: {zonnepanelen.aantal_panelen}")
    print(f"  - Warmtepomp COP: {warmtepomp.cop}")


if __name__ == '__main__':
    start_simulatie()
