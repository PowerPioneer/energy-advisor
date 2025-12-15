from geopy.geocoders import Nominatim


# Valideer adresgegevens met geopy
def valideer_adres(straat, postcode, woonplaats, land="Nederland"):
    """
    Controleert of het adres gevonden wordt en binnen Nederland ligt.
    Gooit ValueError bij problemen.
    """
    geolocator = Nominatim(user_agent="energie-simulatie")
    adres = f"{straat}, {postcode} {woonplaats}, {land}"
    locatie = geolocator.geocode(adres)

    if not locatie:
        raise ValueError(f"Adres niet gevonden: {adres}")

    if land.lower() not in (locatie.address or "").lower():
        raise ValueError(f"Adres ligt mogelijk niet in {land}: gevonden locatie '{locatie.address}'")

    return locatie.latitude, locatie.longitude
