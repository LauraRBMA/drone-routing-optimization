"""
Heurística del Vecino Más Cercano para el problema de rutas de drones.
Es rápida pero no garantiza la solución óptima.

Tema 5-6: Algoritmos geométricos y heurísticas
"""

import json
import math
from typing import List, Tuple


def load_instance(filepath: str) -> dict:
    """Carga una instancia desde un archivo JSON."""
    with open(filepath, 'r') as f:
        return json.load(f)


def get_distance(instance: dict, from_id: int, to_id: int) -> float:
    """Obtiene la distancia entre dos nodos."""
    for edge in instance["edges"]:
        if edge["from"] == from_id and edge["to"] == to_id:
            return edge["distance"]
    return float('inf')


def get_edge_cost(instance: dict, from_id: int, to_id: int, weights: Tuple[float, float, float]) -> float:
    """Obtiene el coste ponderado de una arista."""
    w_dist, w_risk, w_battery = weights
    
    for edge in instance["edges"]:
        if edge["from"] == from_id and edge["to"] == to_id:
            return (w_dist * edge["distance"] + 
                    w_risk * edge["risk"] + 
                    w_battery * edge["battery"])
    
    return float('inf')


def nearest_neighbor(instance: dict, weights: Tuple[float, float, float] = (0.5, 0.3, 0.2)) -> Tuple[List[int], float]:
    """
    Algoritmo del Vecino Más Cercano.
    
    Estrategia: siempre ir al nodo no visitado más cercano.
    
    Args:
        instance: Instancia del problema
        weights: Pesos para (distancia, riesgo, batería)
    
    Returns:
        (ruta, coste_total)
    """
    num_vertices = instance["num_vertices"]
    
    # Empezar en el hub (id=0)
    current = 0
    path = [0]
    visited = {0}
    total_cost = 0.0
    
    # Visitar todos los nodos
    while len(visited) < num_vertices:
        # Buscar el vecino más cercano no visitado
        best_next = None
        best_cost = float('inf')
        
        for candidate in range(num_vertices):
            if candidate not in visited:
                cost = get_edge_cost(instance, current, candidate, weights)
                if cost < best_cost:
                    best_cost = cost
                    best_next = candidate
        
        # Ir al mejor vecino
        if best_next is not None:
            path.append(best_next)
            visited.add(best_next)
            total_cost += best_cost
            current = best_next
    
    # Volver al hub
    return_cost = get_edge_cost(instance, current, 0, weights)
    total_cost += return_cost
    path.append(0)
    
    return path, total_cost


# Para ejecutar directamente
if __name__ == "__main__":
    import time
    
    # Cargar instancia
    instance = load_instance("instances/instance_n10.json")
    
    print(f"Resolviendo instancia: {instance['name']}")
    print(f"Vértices: {instance['num_vertices']}")
    print()
    
    # Medir tiempo
    start = time.time()
    path, cost = nearest_neighbor(instance)
    elapsed = time.time() - start
    
    print(f"Ruta encontrada: {path}")
    print(f"Coste total: {cost:.2f}")
    print(f"Tiempo: {elapsed*1000:.2f} ms")