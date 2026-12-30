# Pipeline de calidad del aire y clima

Pipeline de datos de punta a punta para responder: **¿cómo influye el clima en la
contaminación de cada ciudad y cuándo se superan los límites de la OMS?**

## Estado

- [x] Fase 0: repositorio, entorno, pruebas y CI
- [ ] Fase 1: extracción desde OpenAQ y Open-Meteo
- [ ] Fase 2: datos crudos en almacenamiento compatible con S3
- [ ] Fase 3: transformación con PySpark (AWS Glue local)
- [ ] Fase 4: modelo estrella con dbt y DuckDB
- [ ] Fase 5: orquestación y calidad de datos
- [ ] Fase 6: dashboard y documentación final

## Uso

Requiere [uv](https://docs.astral.sh/uv/) y `make`.

```bash
make setup   # instala Python 3.11 y dependencias
make check   # lint y pruebas
```

## Ramas

- `main`: versión estable
- `dev`: integración
- `feature/<nombre>`: un cambio pequeño; entra a `dev` mediante un PR
