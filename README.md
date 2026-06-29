# Simulacion Computacional en Python

Material docente y base de trabajo para explorar sistemas complejos mediante
Python: sistemas dinamicos, redes complejas, automatas celulares, fractales y
sistemas de N cuerpos.

El repositorio mantiene los notebooks como espacio principal de aprendizaje,
pero ahora incorpora una estructura reproducible y testeable para que el codigo
pueda crecer como proyecto academico de alto nivel.

## Temas cubiertos

| Area | Notebooks principales |
| --- | --- |
| Sistemas dinamicos | Lorenz, mapa logistico, pendulo simple, Kuramoto, SIR, memristor |
| Sistemas de N cuerpos | Problema de dos cuerpos y animaciones |
| Fractales | Mandelbrot, curva de Koch, recurrencias |
| Redes complejas | Erdos-Renyi, redes libres de escala, metricas de red |
| Automatas celulares | Reglas elementales de Wolfram, Game of Life, Schelling |

Consulta el indice completo en [docs/notebook-index.md](docs/notebook-index.md).

## Inicio rapido

### Opcion 1: entorno con `venv`

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -e ".[dev]"
jupyter lab
```

### Opcion 2: entorno con Conda

```powershell
conda env create -f environment.yml
conda activate simcompy
jupyter lab
```

## Estructura del repositorio

```text
Codigos/                  Notebooks originales del curso
docs/                     Indices, guias docentes y notas de reproducibilidad
scripts/                  Automatizaciones para notebooks y documentacion
src/simcompy/             Utilidades reutilizables de simulacion
tests/                    Pruebas unitarias de los kernels numericos
.github/workflows/        Validacion continua del proyecto
```

## Calidad y reproducibilidad

El repositorio incluye:

- Dependencias declaradas en `pyproject.toml`, `requirements.txt` y
  `environment.yml`.
- Un paquete importable, `simcompy`, para extraer algoritmos centrales desde los
  notebooks hacia codigo reutilizable.
- Pruebas unitarias con `pytest`.
- Reglas de estilo con `ruff`.
- Scripts para validar y limpiar notebooks.
- Flujo de CI en GitHub Actions.

Comandos recomendados antes de publicar cambios:

```powershell
ruff check src tests scripts
pytest
python scripts/check_notebooks.py
```

Para reducir el peso de los notebooks antes de un commit:

```powershell
python scripts/strip_notebook_outputs.py
```

## Ruta de modernizacion sugerida

1. Mantener los notebooks como narrativas didacticas.
2. Mover funciones reutilizables a `src/simcompy/`.
3. Agregar una prueba por cada modelo o algoritmo nuevo.
4. Limpiar outputs pesados antes de versionar notebooks.
5. Documentar supuestos numericos: unidades, parametros, condiciones iniciales,
   criterio de convergencia y sensibilidad.

## Contribuciones y citacion

Las pautas para extender el material estan en [CONTRIBUTING.md](CONTRIBUTING.md).
Si usas el repositorio como material academico, revisa [CITATION.cff](CITATION.cff).

Este repositorio no declara una licencia explicita en su estado original. Antes
de redistribuir o reutilizar el material fuera del curso, conviene definir una
licencia abierta compatible con los objetivos docentes.

## Creditos

Repositorio del curso **Simulacion Computacional en Python**, mantenido por
Ariel Norambuena. Esta modernizacion organiza el material para facilitar
ejecucion reproducible, extension del curso y evaluacion automatizada.
