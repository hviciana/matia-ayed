# Informe de fallos y propuestas de mejora · Grupo 4

## 1. Qué hemos analizado

- Carpeta de imágenes:
- Excel (versión del campus virtual): matIA-Data Set.xlsx, hoja «Materiales»
- Fecha y comando ejecutado: [1/12/2026] · `py -3 retos/reto1_contar.py` con config_local.py

## 2. Resultados principales

Resumid los resultados de cada reto con los datos reales: solo cifras y tablas resumen (no copiéis filas del Excel del hospital).

# Reto 1 · Recuento de la hoja Materiales (sin depurar)

Registros: 208

| Columna | Valores distintos | Vacíos | Repetidos | Comparaciones (ingenuo) | Pasos (diccionario) |
|---|---|---|---|---|---|
| id_material | 208 | 0 | 0 | 64792 | 208 |
| codigo_material | 206 | 2 | 0 | 64558 | 208 |
| Descripcion_material_hqsmlg | 79 | 26 | 29 | 26168 | 208 |

## 3. Fallos encontrados

Un fallo por fila. **Gravedad:** alta (rompe la traza o puede hacer que no se cuente una pieza), media (obliga a corregir a mano), baja (de forma).

| N.º | Fallo | Evidencia (archivo, código o cifra concreta) | Elementos afectados | Gravedad |
|---|---|---|---|---|
| 1 | codigo_material Vacíos | reto1, columna de vacíos | 2 | media |

## 4. Propuestas de mejora

| N.º de fallo | Propuesta | Quién la haría (hospital, etiquetado, equipo técnico) | Cómo comprobaríamos que funciona |
|---|---|---|---|
| 1 | | | |

## 5. Cómo lo hemos comprobado

- assert que pasan:
- Cifras comprobadas a mano y con qué comando:

## 6. Límites de la herramienta

¿Qué no puede detectar analizando solo nombres de archivo?

## 7. Uso de IA

«Sin IA», o qué preguntamos, qué nos explicó y cómo lo comprobamos.
