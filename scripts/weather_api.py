import requests
import pandas as pd
from datetime import datetime
from geopy.geocoders import Nominatim
from input_config import OPENWEATHER_API_KEY

def geocode_adres(straat, postcode, woonplaats, land="Nederland"):
    geolocator = Nominatim(user_agent="energie-simulatie")
    adres = f"{straat}, {postcode} {woonplaats}, {land}"
    locatie = geolocator.geocode(adres)
    if not locatie:
        raise ValueError(f"Adres niet gevonden: {adres}")
    return locatie.latitude, locatie.longitude

def download_openweather_hourly(lat, lon, start_timestamp):
    """
    Haalt historische temperatuurdata per uur op via OpenWeather.
    `start_timestamp` is UNIX time (in seconden).
    """
    url = f"https://api.openweathermap.org/data/3.0/onecall/timemachine"
    params = {
        "lat": lat,
        "lon": lon,
        "dt": start_timestamp,
        "appid": OPENWEATHER_API_KEY,
        "units": "metric",
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()

    df = pd.DataFrame(data['data'])
    df['dt'] = pd.to_datetime(df['dt'], unit='s')
    df.rename(columns={'temp': 'TEMP'}, inplace=True)
    return df[['dt', 'TEMP']].rename(columns={'dt': 'DATETIME'})

