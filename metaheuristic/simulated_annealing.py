"""
Algoritmo Simulated Annealing para el problema de rutas de drones.
Metaheurística que usa aleatoriedad para escapar de óptimos locales.

Tema 8: Algoritmos aleatorios
"""

import json
import random
import math
from typing import List, Tuple


def load_instance(filepath: str) -> dict:
    """Carga una instancia desde un archivo JSON."""
    with open(filepath, 'r') as f:
        return json.load(f)


def get_edge_cost(instance: dict, from_id: int, to_id: int, weights: Tuple[float, float, float]) -> float:
    """Obtiene el coste ponderado de una arista."""
    w_dist, w_risk, w_battery = weights
    
    for edge in instance["edges"]:
        if edge["from"] == from_id and edge["to"] == to_id:
            return (w_dist * edge["distance"] + 
                    w_risk * edge["risk"] + 
                    w_battery * edge["battery"])
    
    return float('inf')


def calculate_route_cost(route: List[int], instance: dict, weights: Tuple[float, float, float]) -> float:
    """Calcula el coste total de una ruta."""
    total = 0.0
    for i in range(len(route) - 1):
        total += get_edge_cost(instance, route[i], route[i+1], weights)
    return total


def generate_initial_solution(instance: dict) -> List[int]:
    """Genera una solución inicial aleatoria."""
    num_vertices = instance["num_vertices"]
    
    # Lista de nodos a visitar (todos menos el hub)
    nodes = list(range(1, num_vertices))
    random.shuffle(nodes)
    
    # Ruta: hub -> nodos aleatorios -> hub
    return [0] + nodes + [0]


def get_neighbor(route: List[int]) -> List[int]:
    """
    Genera una solución vecina intercambiando dos nodos.
    
    Esto es el operador "swap": intercambiar posiciones de dos ciudades.
    """
    new_route = route.copy()
    
    # Elegir dos posiciones aleatorias (no el hub)
    n = len(route)
    i = random.randint(1, n - 2)
    j = random.randint(1, n - 2)
    
    # Asegurar que son diferentes
    while i == j:
        j = random.randint(1, n - 2)
    
    # Intercambiar
    new_route[i], new_route[j] = new_route[j], new_route[i]
    
    return new_route


def simulated_annealing(instance: dict, 
                        weights: Tuple[float, float, float] = (0.5, 0.3, 0.2),
                        initial_temp: float = 1000.0,
                        cooling_rate: float = 0.995,
                        max_iterations: int = 10000) -> Tuple[List[int], float]:
    """
    Algoritmo Simulated Annealing.
    
    Args:
        instance: Instancia del problema
        weights: Pesos para (distancia, riesgo, batería)
        initial_temp: Temperatura inicial (alta = más exploración)
        cooling_rate: Factor de enfriamiento (0.99 = enfría lento)
        max_iterations: Máximo de iteraciones
    
    Returns:
        (mejor_ruta, mejor_coste)
    """
    # Solución inicial aleatoria
    current = generate_initial_solution(instance)
    current_cost = calculate_route_cost(current, instance, weights)
    
    # Mejor solución encontrada
    best = current.copy()
    best_cost = current_cost
    
    # Temperatura
    temp = initial_temp
    
    # Estadísticas
    improvements = 0
    worse_accepted = 0
    
    for iteration in range(max_iterations):
        # Generar vecino
        neighbor = get_neighbor(current)
        neighbor_cost = calculate_route_cost(neighbor, instance, weights)
        
        # Diferencia de coste
        delta = neighbor_cost - current_cost
        
        # ¿Aceptamos el vecino?
        if delta < 0:
            # Mejor solución: aceptar siempre
            current = neighbor
            current_cost = neighbor_cost
            improvements += 1
            
            # ¿Es la mejor global?
            if current_cost < best_cost:
                best = current.copy()
                best_cost = current_cost
        else:
            # Peor solución: aceptar con probabilidad e^(-delta/temp)
            probability = math.exp(-delta / temp)
            if random.random() < probability:
                current = neighbor
                current_cost = neighbor_cost
                worse_accepted += 1
        
        # Enfriar
        temp *= cooling_rate
    
    print(f"Mejoras encontradas: {improvements}")
    print(f"Empeoramientos aceptados: {worse_accepted}")
    
    return best, best_cost


# Para ejecutar directamente
if __name__ == "__main__":
    import time
    
    # Semilla para reproducibilidad
    random.seed(42)
    
    # Cargar instancia
    instance = load_instance("instances/instance_n10.json")
    
    print(f"Resolviendo instancia: {instance['name']}")
    print(f"Vértices: {instance['num_vertices']}")
    print()
    
    # Medir tiempo
    start = time.time()
    path, cost = simulated_annealing(instance)
    elapsed = time.time() - start
    
    print(f"\nRuta encontrada: {path}")
    print(f"Coste total: {cost:.2f}")
    print(f"Tiempo: {elapsed*1000:.2f} ms")
