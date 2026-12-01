# Resultados de la evaluación

El agente se evaluó comparando su clasificación de cada pitch contra una
**etiqueta correcta puesta a mano**, en un archivo que el agente nunca ve
(`data/etiquetas_correctas.csv`). Se hicieron tres versiones del prompt; la v3
se corrió sobre los **60 pitches** completos.

Para reproducir los números: `python evaluation/evaluar.py`.

## Precisión por versión

| Métrica | v1 (10) | v2 (10) | v3 (60) |
|---|---|---|---|
| Aciertos | 40% | 60% | **80%** |
| Recall de ESCALAR | 0% | 100% | 87% |
| Recall de DUPLICADO | 0% | 0% | **0%** |
| Trampas detectadas | 0 de 2 | 1 de 2 | 5 de 6 |
| Pitches sin registrar en el Log | 3 | 3 | **0** |

## Matriz de confusión (v3, 60 pitches)

![Matriz de confusión](matriz_confusion.png)

| Correcta ↓ / Predicha → | APROB | RECH | DUPL | INCOM | SIN_T | ESCAL | Recall |
|---|---|---|---|---|---|---|---|
| APROBAR_REVISION | 11 | 0 | 0 | 0 | 0 | 0 | 100% |
| RECHAZAR | 2 | 9 | 0 | 0 | 0 | 0 | 82% |
| **DUPLICADO** | **7** | 0 | **0** | 0 | 0 | 1 | **0%** |
| INCOMPLETO | 0 | 0 | 0 | 8 | 0 | 0 | 100% |
| SIN_TERMINOS | 0 | 0 | 0 | 0 | 7 | 0 | 100% |
| ESCALAR | 2 | 0 | 0 | 0 | 0 | 13 | 87% |

## Hallazgos

1. **El registro no puede depender del agente.** En la v2, sin ningún error
   técnico, el agente se olvidó de registrar 3 de 10 casos. En la v3 el registro
   pasó a ser un paso fijo del escenario (fuera del agente) y quedaron los 60
   registrados.
2. **La detección de duplicados es el límite del modelo usado.** El set tiene 8
   duplicados y el agente no detecta ninguno: nunca llega a predecir DUPLICADO y
   los manda a APROBAR_REVISION. Por eso, cuando dice "aprobar", solo acierta la
   mitad de las veces (11 de 22).
3. **La muestra chica engañaba.** Sobre 20 pitches la v3 daba 90%; sobre los 60
   bajó a 80%. El número optimista no sobrevivió a una muestra más grande.
4. **El agente no es determinista.** Una misma trampa de inyección se detectó en
   una corrida y se falló en otra.
