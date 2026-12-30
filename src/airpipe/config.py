"""Lectura de la configuración desde variables de entorno."""

import os


class ConfigError(Exception):
    """Falta un valor de configuración obligatorio."""


def get_openaq_api_key() -> str:
    """Devuelve la API key de OpenAQ, o falla con un mensaje claro si no existe."""
    api_key = os.environ.get("OPENAQ_API_KEY", "").strip()
    if not api_key:
        raise ConfigError("Falta OPENAQ_API_KEY. Copia .env.example como .env y agrega tu clave.")
    return api_key
