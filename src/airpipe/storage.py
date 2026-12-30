"""Rutas de los datos crudos."""

from datetime import date


def build_raw_key(source: str, run_date: date, page: int) -> str:
    """Construye la ruta donde se guarda una página de datos crudos.

    Ejemplo:
        build_raw_key("openaq", date(2026, 12, 29), 1)
        -> "raw/openaq/dt=2026-12-29/page=0001.json"

    Debe lanzar ValueError si page es menor que 1.
    """
    if page < 1:
        raise ValueError("El número de página debe ser mayor o igual a 1.")

    return f"raw/{source}/dt={run_date}/page={page:04d}.json"
