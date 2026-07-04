"""
Servicio de Integracion Meteorologica
Principio SRP: Solo maneja la obtencion de datos climaticos externos
Principio DIP: Depende de la abstraccion WeatherRepository, no de implementaciones concretas
"""

import os
import requests
from repositories.weather import WeatherRepository


class WeatherService:
    """
    Servicio para obtener y almacenar datos meteorologicos.
    Utiliza la API gratuita de OpenWeatherMap.
    """

    API_KEY = os.environ.get("OPENWEATHER_API_KEY", "")
    BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

    def __init__(self):
        self._repository = WeatherRepository()

    def fetch_current_weather(self, lat: float, lng: float) -> dict:
        """
        Obtiene datos meteorologicos actuales de OpenWeatherMap.

        Args:
            lat: Latitud de la ubicacion.
            lng: Longitud de la ubicacion.

        Returns:
            Dict con datos meteorologicos actuales.
        """
        if not self.API_KEY:
            return self._get_mock_weather()

        try:
            params = {
                "lat": lat,
                "lon": lng,
                "appid": self.API_KEY,
                "units": "metric",
                "lang": "es",
            }
            response = requests.get(self.BASE_URL, params=params, timeout=5)
            response.raise_for_status()
            data = response.json()

            weather_data = {
                "location": {"lat": lat, "lng": lng},
                "temperature": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "conditions": data["weather"][0]["description"],
                "wind_speed": data["wind"]["speed"],
            }

            # Almacenar en MongoDB para historial
            self._repository.save_weather(weather_data)

            return weather_data

        except (requests.RequestException, KeyError) as e:
            print(f"[Clima] Error obteniendo datos: {e}")
            return self._get_mock_weather()

    def get_recent_weather(self, lat: float, lng: float) -> dict:
        """
        Obtiene el dato meteorologico mas reciente del historial.

        Args:
            lat: Latitud de la ubicacion.
            lng: Longitud de la ubicacion.

        Returns:
            Dict con datos meteorologicos o None si no hay datos recientes.
        """
        results = self._repository.get_recent_weather(lat, lng)
        if results:
            return results[0]
        return None

    def get_weather_recommendations(
        self, plant_name: str, weather_data: dict
    ) -> dict:
        """
        Genera recomendaciones agricolas basadas en el clima actual.

        Args:
            plant_name: Nombre de la planta.
            weather_data: Datos meteorologicos actuales.

        Returns:
            Dict con recomendaciones contextualizadas.
        """
        recommendations = []
        temp = weather_data.get("temperature", 25)
        humidity = weather_data.get("humidity", 60)
        conditions = weather_data.get("conditions", "despejado")

        # Recomendaciones basadas en temperatura
        if temp > 32:
            recommendations.append(
                "Temperatura elevada: aumentar frecuencia de riego y "
                "aplicar mulch para retener humedad."
            )
        elif temp < 5:
            recommendations.append(
                "Temperatura baja: proteger cultivos con cobertores "
                "y evitar riego nocturno."
            )

        # Recomendaciones basadas en humedad
        if humidity > 85:
            recommendations.append(
                "Humedad alta: riesgo elevado de hongos. "
                "Monitorear signos de enfermedades fungicas."
            )
        elif humidity < 30:
            recommendations.append(
                "Humedad baja: aumentar riego y considerar "
                "sistemas de nebulizacion."
            )

        # Recomendaciones por condiciones
        if "lluvia" in conditions.lower():
            recommendations.append(
                "Lluvia presente: suspender aplicacion de productos "
                "foliares y monitorear drenaje."
            )
        elif "viento" in conditions.lower():
            recommendations.append(
                "Viento fuerte: verificar tutores y estructuras "
                "de soporte en cultivos altos."
            )

        return {
            "temperature": temp,
            "humidity": humidity,
            "conditions": conditions,
            "recommendations": recommendations,
            "has_risks": len(recommendations) > 0,
        }

    @staticmethod
    def _get_mock_weather() -> dict:
        """Retorna datos meteorologicos simulados (modo desarrollo)."""
        return {
            "location": {"lat": -12.0432, "lng": -77.0456},
            "temperature": 25.5,
            "humidity": 65,
            "conditions": "parcialmente nublado",
            "wind_speed": 3.5,
        }