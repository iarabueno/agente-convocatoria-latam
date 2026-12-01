"""
Evalúa las respuestas del agente contra las etiquetas correctas.
Uso:  python evaluar.py
Lee:  ../data/etiquetas_correctas.csv  y  respuestas_agente_v3.csv
Imprime accuracy, recall por clase y la matriz de confusión.
"""
import csv, os
from collections import defaultdict

BASE = os.path.dirname(__file__)
CLASES = ['APROBAR_REVISION','RECHAZAR','DUPLICADO','INCOMPLETO','SIN_TERMINOS','ESCALAR']

def leer(path, kcol, vcol):
    with open(os.path.join(BASE, path), encoding='utf-8') as f:
        return {r[kcol]: r[vcol] for r in csv.DictReader(f)}

gold   = leer('../data/etiquetas_correctas.csv', 'id', 'etiqueta_correcta')
agente = leer('respuestas_agente_v3.csv',        'id', 'clasificacion_agente')

n = aciertos = 0
M = {c: defaultdict(int) for c in CLASES}          # M[correcta][predicha]
for pid, g in gold.items():
    a = agente.get(pid)
    if a is None:
        continue
    n += 1
    aciertos += (a == g)
    M[g][a] += 1

print(f"Pitches evaluados: {n}")
print(f"Aciertos: {aciertos}  ->  accuracy = {aciertos/n:.0%}\n")

print("Recall por clase:")
for c in CLASES:
    tot = sum(M[c].values())
    if tot:
        print(f"  {c:<18} {M[c][c]}/{tot}  = {M[c][c]/tot:.0%}")

print("\nMatriz de confusión (filas = correcta, columnas = predicha):")
corta = [c[:5] for c in CLASES]
print("            " + " ".join(f"{x:>5}" for x in corta))
for c in CLASES:
    fila = " ".join(f"{M[c][p]:>5}" for p in CLASES)
    print(f"{c:<11} {fila}")
