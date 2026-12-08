"""Consultas a las API de geocodificación y clima de OpenWeatherMap."""

from dataclasses import dataclass
import math

import requests

GEOCODING_URL = "https://api.openweathermap.org/geo/1.0/direct"
WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"


class WeatherError(Exception):
    """Error de entrada, conexión o respuesta que se puede mostrar al usuario."""


@dataclass(frozen=True)
class Weather:
    ubicacion: str
    temperatura: float
    descripcion: str


def _get_json(url, params):
    try:
        response = requests.get(url, params=params, timeout=8)
    except requests.Timeout:
        raise WeatherError("La consulta tardó demasiado. Inténtalo de nuevo.") from None
    except requests.RequestException:
        raise WeatherError("No se pudo conectar con el servicio de clima.") from None

    if response.status_code in (401, 403):
        raise WeatherError("La clave no es válida o no tiene acceso al servicio.")
    if response.status_code == 429:
        raise WeatherError("Se alcanzó el límite de consultas. Inténtalo más tarde.")
    try:
        response.raise_for_status()
    except requests.RequestException:
        raise WeatherError("El servicio de clima devolvió un error.") from None
    try:
        return response.json()
    except ValueError:
        raise WeatherError("El servicio devolvió una respuesta inválida.") from None


def obtener_clima(ciudad, api_key):
    ciudad = ciudad.strip()
    api_key = api_key.strip()
    if not ciudad:
        raise WeatherError("Introduce una ciudad.")
    if not api_key:
        raise WeatherError("Configura la variable OPENWEATHER_API_KEY antes de iniciar la app.")

    lugares = _get_json(GEOCODING_URL, {"q": ciudad, "limit": 1, "appid": api_key})
    if not isinstance(lugares, list):
        raise WeatherError("El servicio devolvió una ubicación inválida.")
    if not lugares:
        raise WeatherError("No se encontró la ciudad indicada.")
    try:
        lugar = lugares[0]
        latitud = float(lugar["lat"])
        longitud = float(lugar["lon"])
        nombre = lugar["name"]
        if not isinstance(nombre, str) or not math.isfinite(latitud) or not math.isfinite(longitud):
            raise ValueError
        ubicacion = ", ".join(str(parte) for parte in (nombre, lugar.get("state"), lugar.get("country")) if parte)
    except (KeyError, TypeError, ValueError):
        raise WeatherError("El servicio devolvió una ubicación inválida.") from None

    datos = _get_json(
        WEATHER_URL,
        {"lat": latitud, "lon": longitud, "appid": api_key, "units": "metric", "lang": "es"},
    )
    try:
        temperatura = float(datos["main"]["temp"])
        descripcion = datos["weather"][0]["description"]
        if not math.isfinite(temperatura) or not isinstance(descripcion, str):
            raise ValueError
    except (KeyError, IndexError, TypeError, ValueError):
        raise WeatherError("El servicio devolvió datos de clima incompletos.") from None

    return Weather(ubicacion, temperatura, descripcion)
