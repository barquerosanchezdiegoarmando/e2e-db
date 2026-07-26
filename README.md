# Marketing Insight Engine

## Propósito del proyecto

Este repositorio implementa un MVP de ingeniería de ML para marketing con enfoque en reproducibilidad, modularidad y trazabilidad. El objetivo no es maximizar la precisión del modelo, sino demostrar un flujo completo de Machine Learning Engineering usando datos sintéticos, una arquitectura clara tipo bronze/silver/gold, entrenamiento reproducible y generación de insights accionables.

## Problema de negocio

El proyecto simula un entorno de marketing digital donde se quiere identificar clientes con riesgo de desengagement, oportunidades de crecimiento y grupos que requieren mayor atención. La salida no reemplaza sistemas de decisión como PEGA o un CDP, sino que complementa la toma de decisiones de marketing con señales analíticas.

## Arquitectura propuesta

El flujo sigue una estructura sencilla y portable:

1. Generación de datos sintéticos
2. Ingesta en capa bronze
3. Transformación y limpieza en capa silver
4. Feature engineering y dataset gold
5. Entrenamiento de un modelo simple
6. Registro de experimentos con MLflow
7. Generación de insights de negocio

## Estructura del repositorio

- data/: datos generados y resultados del pipeline
- notebooks/: notebooks ligeros para orquestar el flujo
- src/: lógica reutilizable en Python
- tests/: pruebas unitarias para validar el pipeline base
- configs/: configuraciones del proyecto

## Cómo ejecutar el proyecto

### 1. Crear un entorno Python

Se recomienda usar Python 3.11 o 3.12.

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Ejecutar el pipeline completo

```bash
python -c "from src.pipeline import run_pipeline; print(run_pipeline('data'))"
```

### 4. Revisar resultados

Los resultados se escriben en:

- data/raw/: datos crudos generados
- data/bronze/: versión ingerida con metadatos básicos
- data/silver/: datos limpios y normalizados
- data/features/: dataset gold y metadata de features
- data/model/: modelo entrenado y métricas
- mlruns/: experimentos registrados con MLflow

## Modelo y target

El problema se resuelve como una clasificación binaria simple para identificar clientes con mayor riesgo de baja participación. El modelo base usado es regresión logística por su simplicidad, explicabilidad y facilidad de despliegue.

## Notebooks

Los notebooks deben mantenerse ligeros y actuar como orquestadores del flujo. La lógica real vive en los módulos de Python en la carpeta src.

## Pruebas

Se incluyen pruebas básicas para validar:

- generación de datos sintéticos,
- creación del dataset de features,
- entrenamiento del modelo.

Ejecutar:

```bash
pytest -q
```

## Futuras ampliaciones

El proyecto está preparado para evolucionar hacia:

- notebooks más completos,
- una capa de insights de marketing más avanzada,
- visualizaciones de negocio,
- integración con Databricks Workflows,
- despliegue de modelos o inferencia batch.
