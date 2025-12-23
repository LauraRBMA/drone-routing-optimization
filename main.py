"""
Punto de entrada principal.
Uso: python main.py <instancia.json>
"""

import sys
from exact_bb.branch_and_bound import branch_and_bound, load_instance
from geo_heuristic.nearest_neighbor import nearest_neighbor
from metaheuristic.simulated_annealing import simulated_annealing


def main():
    # Verificar argumentos
    if len(sys.argv) < 2:
        print("Uso: python main.py <archivo_instancia.json>")
        print("Ejemplo: python main.py instances/instance_n10.json")
        sys.exit(1)
    
    filepath = sys.argv[1]
    
    # Cargar instancia
    print(f"Cargando instancia: {filepath}")
    instance = load_instance(filepath)
    
    n = instance["num_vertices"]
    print(f"Vértices: {n}")
    print(f"Zonas no-fly: {instance['num_zones']}")
    
    # Ejecutar algoritmos
    print("\n" + "="*50)
    print("RESULTADOS")
    print("="*50)
    
    # Heurística (siempre)
    path, cost = nearest_neighbor(instance)
    print(f"\n[Heurística] Coste: {cost:.2f}")
    print(f"  Ruta: {path}")
    
    # SA (siempre)
    path, cost = simulated_annealing(instance, max_iterations=5000)
    print(f"\n[Simulated Annealing] Coste: {cost:.2f}")
    print(f"  Ruta: {path}")
    
    # B&B (solo si es pequeño)
    if n <= 12:
        path, cost = branch_and_bound(instance)
        print(f"\n[Branch & Bound] Coste: {cost:.2f}")
        print(f"  Ruta: {path}")
    else:
        print(f"\n[Branch & Bound] Omitido (N > 12)")


if __name__ == "__main__":
    main()