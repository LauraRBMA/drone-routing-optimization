"""
Script de experimentación.
Ejecuta los 3 algoritmos en todas las instancias y genera resultados.
"""

import time
import random
from typing import List, Tuple

# Importar nuestros algoritmos
from exact_bb.branch_and_bound import branch_and_bound, load_instance
from geo_heuristic.nearest_neighbor import nearest_neighbor
from metaheuristic.simulated_annealing import simulated_annealing


def run_experiment(instance_path: str, num_replicas: int = 5):
    """
    Ejecuta todos los algoritmos en una instancia.
    """
    instance = load_instance(instance_path)
    name = instance["name"]
    n = instance["num_vertices"]
    
    print(f"\n{'='*60}")
    print(f"INSTANCIA: {name} (N={n-1} destinos)")
    print(f"{'='*60}")
    
    results = {
        "instance": name,
        "num_vertices": n,
        "branch_and_bound": None,
        "heuristic": None,
        "simulated_annealing": None
    }
    
    # ===== BRANCH & BOUND =====
    # Solo para instancias pequeñas (N <= 12)
    if n <= 12:
        print(f"\n[Branch & Bound]")
        start = time.time()
        path, cost = branch_and_bound(instance)
        elapsed = time.time() - start
        
        results["branch_and_bound"] = {
            "cost": cost,
            "time": elapsed,
            "path": path
        }
        print(f"  Coste: {cost:.2f}")
        print(f"  Tiempo: {elapsed:.3f} s")
    else:
        print(f"\n[Branch & Bound] Omitido (instancia muy grande)")
    
    # ===== HEURÍSTICA =====
    print(f"\n[Heurística Vecino Más Cercano]")
    times = []
    costs = []
    best_path = None
    best_cost = float('inf')
    
    for i in range(num_replicas):
        start = time.time()
        path, cost = nearest_neighbor(instance)
        elapsed = time.time() - start
        
        times.append(elapsed)
        costs.append(cost)
        
        if cost < best_cost:
            best_cost = cost
            best_path = path
    
    avg_time = sum(times) / len(times)
    avg_cost = sum(costs) / len(costs)
    
    results["heuristic"] = {
        "avg_cost": avg_cost,
        "best_cost": best_cost,
        "avg_time": avg_time,
        "path": best_path
    }
    print(f"  Coste medio: {avg_cost:.2f}")
    print(f"  Mejor coste: {best_cost:.2f}")
    print(f"  Tiempo medio: {avg_time*1000:.2f} ms")
    
    # ===== SIMULATED ANNEALING =====
    print(f"\n[Simulated Annealing]")
    times = []
    costs = []
    best_path = None
    best_cost = float('inf')
    
    for i in range(num_replicas):
        random.seed(42 + i)  # Semilla diferente cada réplica
        
        start = time.time()
        path, cost = simulated_annealing(instance, max_iterations=5000)
        elapsed = time.time() - start
        
        times.append(elapsed)
        costs.append(cost)
        
        if cost < best_cost:
            best_cost = cost
            best_path = path
    
    avg_time = sum(times) / len(times)
    avg_cost = sum(costs) / len(costs)
    
    results["simulated_annealing"] = {
        "avg_cost": avg_cost,
        "best_cost": best_cost,
        "avg_time": avg_time,
        "path": best_path
    }
    print(f"  Coste medio: {avg_cost:.2f}")
    print(f"  Mejor coste: {best_cost:.2f}")
    print(f"  Tiempo medio: {avg_time*1000:.2f} ms")
    
    return results


def print_summary(all_results: List[dict]):
    """Imprime tabla resumen."""
    print(f"\n{'='*60}")
    print("RESUMEN DE RESULTADOS")
    print(f"{'='*60}")
    
    print(f"\n{'Instancia':<15} {'B&B':<12} {'Heurística':<12} {'SA':<12}")
    print("-" * 51)
    
    for r in all_results:
        name = r["instance"]
        
        bb = r["branch_and_bound"]
        bb_str = f"{bb['cost']:.2f}" if bb else "N/A"
        
        heur = r["heuristic"]
        heur_str = f"{heur['best_cost']:.2f}"
        
        sa = r["simulated_annealing"]
        sa_str = f"{sa['best_cost']:.2f}"
        
        print(f"{name:<15} {bb_str:<12} {heur_str:<12} {sa_str:<12}")


# Ejecutar experimentos
if __name__ == "__main__":
    print("="*60)
    print("EXPERIMENTACIÓN - RUTAS DE DRONES")
    print("="*60)
    
    instances = [
        "instances/instance_n10.json",
        "instances/instance_n15.json",
        "instances/instance_n20.json",
        "instances/instance_n25.json"
    ]
    
    all_results = []
    
    for instance_path in instances:
        results = run_experiment(instance_path, num_replicas=5)
        all_results.append(results)
    
    print_summary(all_results)
    
    print("\n¡Experimentación completada!")