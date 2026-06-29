# Reproducibilidad

## Entornos

El repositorio soporta dos rutas:

- `requirements.txt` para usuarios de `pip`.
- `environment.yml` para usuarios de Conda/Mamba.

Para trabajos evaluados o publicaciones, registra siempre:

- Version de Python.
- Sistema operativo.
- Semilla aleatoria.
- Parametros del modelo.
- Tiempo de paso, tolerancias y metodo numerico.

## Notebooks pesados

Algunos notebooks contienen outputs embebidos grandes. Eso es comodo para leer
en GitHub, pero vuelve lento el historial de Git. Antes de publicar una version
estable, ejecuta:

```powershell
python scripts/strip_notebook_outputs.py
```

Si un output es parte del material docente, guarda la figura final en `figures/`
o documenta por que debe permanecer dentro del notebook.

## Aleatoriedad

Usa `numpy.random.default_rng(seed)` en codigo nuevo. En notebooks antiguos,
reemplaza gradualmente llamadas globales a `np.random` por un generador local:

```python
rng = np.random.default_rng(42)
samples = rng.random((100, 100))
```
