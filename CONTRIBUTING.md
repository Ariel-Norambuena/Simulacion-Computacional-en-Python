# Contribuir al repositorio

Gracias por mejorar el material del curso. La prioridad es mantener el balance
entre claridad pedagogica y calidad computacional.

## Flujo recomendado

1. Crea o edita el notebook de manera narrativa.
2. Extrae funciones reutilizables a `src/simcompy`.
3. Agrega o actualiza pruebas en `tests/`.
4. Ejecuta la revision local:

```powershell
ruff check src tests scripts
pytest
python scripts/check_notebooks.py
```

5. Limpia outputs grandes si no son parte esencial del material:

```powershell
python scripts/strip_notebook_outputs.py
```

## Estilo de notebooks

- Un fenomeno o pregunta por notebook.
- Parametros nombrados y comentados.
- Semilla aleatoria explicita si el resultado depende de azar.
- Graficos con titulos, ejes, unidades y leyendas.
- Evitar bucles infinitos en notebooks; preferir controles claros o limites de
  iteracion.

## Estilo de codigo

- Funciones pequenas con nombres descriptivos.
- Evitar estado global cuando se pueda pasar un parametro.
- Usar `numpy.random.default_rng(seed)` en codigo nuevo.
- Preferir funciones puras para los nucleos numericos.
- Agregar tests para conservacion, simetria, forma de arreglos o valores
  conocidos.
