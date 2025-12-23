"""
Genera las gráficas para la memoria.
Requiere: pip install matplotlib
"""

import matplotlib.pyplot as plt
import numpy as np

# ============================================
# DATOS DE LOS EXPERIMENTOS
# ============================================

# Tamaños de instancia
N = [10, 15, 20, 25]

# Tiempos (en segundos)
tiempo_bb = [2.604, None, None, None]  # None = no ejecutado
tiempo_heuristic = [0.001, 0.001, 0.005, 0.008]
tiempo_sa = [0.381, 0.592, 1.176, 2.075]

# Costes (mejor solución encontrada)
coste_bb = [162.31, None, None, None]
coste_heuristic = [196.14, 260.11, 267.90, 261.55]
coste_sa = [162.31, 250.12, 258.45, 240.72]

# ============================================
# GRÁFICA 1: Tiempo vs N (escala log)
# ============================================

plt.figure(figsize=(10, 6))

# Heurística
plt.semilogy(N, tiempo_heuristic, 'go-', label='Heurística', linewidth=2, markersize=10)

# Simulated Annealing
plt.semilogy(N, tiempo_sa, 'bs-', label='Simulated Annealing', linewidth=2, markersize=10)

# Branch & Bound (solo N=10)
plt.semilogy([10], [2.604], 'r^', label='Branch & Bound', markersize=12)

plt.xlabel('Número de destinos (N)', fontsize=12)
plt.ylabel('Tiempo (segundos) - escala logarítmica', fontsize=12)
plt.title('Tiempo de Ejecución vs Tamaño del Problema', fontsize=14)
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3)
plt.xticks(N)

plt.tight_layout()
plt.savefig('results/grafica_tiempo.png', dpi=150)
plt.show()
print("Guardada: results/grafica_tiempo.png")

# ============================================
# GRÁFICA 2: Comparación de Costes
# ============================================

plt.figure(figsize=(10, 6))

x = np.arange(len(N))
width = 0.25

# Barras
bars1 = plt.bar(x - width, coste_heuristic, width, label='Heurística', color='green', alpha=0.8)
bars2 = plt.bar(x, coste_sa, width, label='Simulated Annealing', color='blue', alpha=0.8)

# B&B solo tiene valor para N=10
bb_values = [162.31, 0, 0, 0]
bars3 = plt.bar(x + width, bb_values, width, label='Branch & Bound', color='red', alpha=0.8)

plt.xlabel('Número de destinos (N)', fontsize=12)
plt.ylabel('Coste de la solución', fontsize=12)
plt.title('Comparación de Calidad de Soluciones', fontsize=14)
plt.xticks(x, N)
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3, axis='y')

# Añadir valores encima de las barras
for bar, val in zip(bars1, coste_heuristic):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2, 
             f'{val:.0f}', ha='center', va='bottom', fontsize=9)

for bar, val in zip(bars2, coste_sa):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2, 
             f'{val:.0f}', ha='center', va='bottom', fontsize=9)

plt.tight_layout()
plt.savefig('results/grafica_costes.png', dpi=150)
plt.show()
print("Guardada: results/grafica_costes.png")

# ============================================
# GRÁFICA 3: Eficiencia (Calidad/Tiempo)
# ============================================

plt.figure(figsize=(10, 6))

# Eficiencia = 1000 / (coste * tiempo) - mayor es mejor
eficiencia_heuristic = [1000 / (c * t) for c, t in zip(coste_heuristic, tiempo_heuristic)]
eficiencia_sa = [1000 / (c * t) for c, t in zip(coste_sa, tiempo_sa)]

x = np.arange(len(N))
width = 0.35

bars1 = plt.bar(x - width/2, eficiencia_heuristic, width, label='Heurística', color='green', alpha=0.8)
bars2 = plt.bar(x + width/2, eficiencia_sa, width, label='Simulated Annealing', color='blue', alpha=0.8)

plt.xlabel('Número de destinos (N)', fontsize=12)
plt.ylabel('Eficiencia (mayor = mejor)', fontsize=12)
plt.title('Eficiencia: Relación Calidad/Tiempo', fontsize=14)
plt.xticks(x, N)
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('results/grafica_eficiencia.png', dpi=150)
plt.show()
print("Guardada: results/grafica_eficiencia.png")

print("\n¡Todas las gráficas generadas!")