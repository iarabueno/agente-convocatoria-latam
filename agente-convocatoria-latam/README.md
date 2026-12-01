# Agente de IA para el primer filtro de una convocatoria de contenidos

Agente de IA construido en **Make** que hace de primer filtro de una
convocatoria abierta para productoras audiovisuales independientes de América
Latina. Lee cada propuesta ("pitch"), la clasifica siguiendo un procedimiento de
seis pasos, le responde a la productora y escala a una persona lo que no le
corresponde decidir. **La decisión final siempre es humana.**

> Proyecto académico (Big Data & IA, Universidad de Palermo). Los datos, los
> documentos de la convocatoria y el catálogo son **ficticios** y no representan
> a ninguna empresa real.

---

## El problema

Las plataformas de streaming casi no leen propuestas de productoras que no tienen
representación (un agente o un distribuidor), por el riesgo legal de leer ideas
no solicitadas y por el volumen de envíos. El talento independiente de la región
queda afuera. Este proyecto propone un canal donde un agente de IA absorbe ese
primer filtro y una persona toma la decisión final.

## Cómo funciona

![Arquitectura](docs/arquitectura.png)

Un escenario de Make con tres piezas: un disparador lee los pitches pendientes de
una planilla, el **agente de IA** los clasifica, y un **paso fijo** registra cada
decisión en una hoja de Log. El agente tiene tres herramientas: consultar el
catálogo (Google Sheets) y mandar correos (Gmail) a la productora o al equipo.

### Cómo decide

![Proceso de decisión](docs/proceso_decision.png)

Seis pasos en orden; el primero que se cumple define la clasificación. El criterio
de diseño: **lo que requiere interpretar texto lo decide la IA; lo que es un
umbral o un campo del formulario es una regla fija; lo delicado lo decide una
persona.**

## Resultados (lo más interesante)

Se compararon las decisiones del agente contra una clasificación de referencia
hecha a mano, en tres versiones del prompt. La v3 se corrió sobre los 60 pitches.

| Métrica | v1 | v2 | v3 (60 pitches) |
|---|---|---|---|
| Aciertos | 40% | 60% | **80%** |
| Recall de ESCALAR | 0% | 100% | 87% |
| Recall de DUPLICADO | 0% | 0% | **0%** |
| Pitches sin registrar | 3 | 3 | **0** |

Dos conclusiones honestas que valen más que el número:

- **Lo que siempre tiene que pasar no se le deja a la IA.** El agente se olvidaba
  de registrar algunos casos aunque la instrucción lo pedía; mover el registro a
  un paso fijo del escenario lo resolvió al 100%.
- **El modelo no detecta duplicados semánticos.** Sobre 20 pitches la v3 daba
  90%, pero sobre los 60 bajó a 80%: la muestra chica inflaba el resultado. El set
  tiene 8 duplicados y el agente no detecta ninguno. Es una limitación real del
  modelo gratuito usado, documentada en vez de escondida.

Detalle completo y matriz de confusión en [`evaluation/resultados.md`](evaluation/resultados.md).

## Qué hay en este repo

```
blueprint/    El escenario de Make exportado (importable en Make)
prompts/      Las instrucciones del agente (system prompt)
data/         Los 60 pitches, el catálogo y las etiquetas correctas (CSV)
evaluation/   Resultados, matriz de confusión y el script que puntúa
docs/         Diagramas y el informe completo en PDF
```

## Cómo reproducirlo

1. **Importar el agente:** en Make, crear un escenario nuevo → importar
   `blueprint/Agente_Convocatoria_LATAM.blueprint.json`.
2. **Conectar tus cuentas:** el blueprint referencia conexiones de Google Sheets
   y Gmail; hay que reconectarlas con tu propia cuenta. (El mail del equipo está
   puesto como `tu-email@ejemplo.com`: reemplazalo por el tuyo.)
3. **Cargar los datos:** subir `data/pitches.csv` y `data/catalogo.csv` a una
   planilla de Google Sheets, con una pestaña `Pitches`, una `Catalogo` y una
   `Log` vacía.
4. **Evaluar:** `python evaluation/evaluar.py` compara las respuestas del agente
   con las etiquetas correctas.

## Limitaciones y próximos pasos

- Muestra de 60 casos sintéticos, etiquetados por una sola persona, y una corrida
  por versión (el agente varía entre corridas).
- Para mejorar los duplicados: un paso previo de similitud (keywords o embeddings)
  que le acerque al agente solo los títulos más parecidos, o un modelo más grande.
- Para la seguridad: un filtro fijo de patrones de manipulación antes del agente,
  para que no dependa del modelo.
