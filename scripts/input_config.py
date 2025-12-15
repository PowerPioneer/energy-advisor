# Op deze pagina kunnen alle variabelen ingesteld worden.

class InputConfig:
    def __init__(self):
        # Adresgegevens
        STRAAT = "Maliebaan 45"
        POSTCODE = "3581 CG"
        WOONPLAATS = "Utrecht"
        LAND = "Nederland"
        
        # Warmtepomp instellingen
        self.warmtepomp_cop = 4.0
        self.warmtepomp_vermogen_kw = 5.0

        # Batterij instellingen
        self.batterij_capaciteit_kwh = 10.0
        self.batterij_rendement = 0.95
        self.batterij_max_laadvermogen_kw = 3.0

        # Zonnepanelen veld 1
        self.pv1_aantal_panelen = 12
        self.pv1_vermogen_per_paneel_kwp = 0.375
        self.pv1_hellingshoek = 35
        self.pv1_orientatie = 'zuid'

        # Zonnepanelen veld 2
        self.pv2_aantal_panelen = 8
        self.pv2_vermogen_per_paneel_kwp = 0.375
        self.pv2_hellingshoek = 15
        self.pv2_orientatie = 'west'

        # Simulatieperiode
        self.start_datum = '2024-01-01'
        self.eind_datum = '2024-12-31'

        # Energieprijzen
        self.gebruik_dynamische_prijzen = True
        self.salderen = True

        # Weer API instellingen
        self.OPENWEATHER_API_KEY = "27524879f96cd21b5a78910b43949e60"
        self.KNMI_API_KEY = "eyJvcmciOiI1ZTU1NGUxOTI3NGE5NjAwMDEyYTNlYjEiLCJpZCI6IjQ2N2EyMGQyMDhmNzQzMzFiZjIwN2IxNmVmZWFlODFhIiwiaCI6Im11cm11cjEyOCJ9"




