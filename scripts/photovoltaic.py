from scripts.input_config import InputConfig

class ZonnepanelenSysteem:
    def __init__(self):
        config = InputConfig()
        self.velden = [
            {
                'aantal_panelen': config.pv1_aantal_panelen,
                'vermogen_per_paneel': config.pv1_vermogen_per_paneel_kwp,
                'orientatie': config.pv1_orientatie,
                'hellingshoek': config.pv1_hellingshoek
            },
            {
                'aantal_panelen': config.pv2_aantal_panelen,
                'vermogen_per_paneel': config.pv2_vermogen_per_paneel_kwp,
                'orientatie': config.pv2_orientatie,
                'hellingshoek': config.pv2_hellingshoek
            }
        ]

    def bereken_opwek(self, instraling_kw_per_m2):
        totaal_opwek = 0
        for veld in self.velden:
            veld_opwek = instraling_kw_per_m2 * veld['aantal_panelen'] * veld['vermogen_per_paneel']
            totaal_opwek += veld_opwek
        return totaal_opwek
