# Guia docente

## Objetivo del repositorio

El objetivo es que cada tema tenga dos capas:

1. Un notebook narrativo con contexto, visualizaciones y experimentacion.
2. Un modulo testeable en `src/simcompy` con el algoritmo central.

Esta separacion permite que el curso conserve su fluidez pedagogica sin perder
reproducibilidad ni rigor de ingenieria.

## Plantilla recomendada para notebooks

Cada notebook nuevo deberia incluir:

- Pregunta o fenomeno a estudiar.
- Modelo matematico y supuestos.
- Parametros, unidades y condiciones iniciales.
- Implementacion minima.
- Experimentos guiados.
- Preguntas de interpretacion.
- Referencias o lecturas sugeridas.

## Criterios de calidad

- Semillas aleatorias explicitas cuando se comparen resultados.
- Funciones pequenas y reutilizables.
- Visualizaciones con ejes, unidades y leyendas.
- Outputs pesados fuera del historial de Git cuando no sean esenciales.
- Una prueba unitaria para cada algoritmo central.
