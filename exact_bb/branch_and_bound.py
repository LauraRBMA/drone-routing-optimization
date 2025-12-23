"""
Algoritmo Branch & Bound para el problema de rutas de drones.
Encuentra la solución ÓPTIMA explorando el espacio de búsqueda
con poda inteligente.

Tema 4: Backtracking y Branch & Bound
"""

import json
import heapq
from typing import List, Tuple, Dict
from dataclasses import dataclass, field


@dataclass
class Node:
    """
    Un nodo del árbol de búsqueda.
    Representa una solución PARCIAL (ruta incompleta).
    """
    path: List[int]           # Camino recorrido hasta ahora [0, 3, 1, ...]
    visited: set              # Conjunto de nodos visitados
    cost: float               # Coste acumulado hasta ahora
    bound: float              # Cota inferior (estimación optimista)
    
    def __lt__(self, other):
        """Para que heapq ordene por bound (menor primero)."""
        return self.bound < other.bound


def load_instance(filepath: str) -> dict:
    """Carga una instancia desde un archivo JSON."""
    with open(filepath, 'r') as f:
        return json.load(f)


def get_edge_cost(instance: dict, from_id: int, to_id: int, weights: Tuple[float, float, float]) -> float:
    """
    Obtiene el coste ponderado de una arista.
    
    weights = (w_dist, w_risk, w_battery)
    coste = w_dist * distancia + w_risk * riesgo + w_battery * batería
    """
    w_dist, w_risk, w_battery = weights
    
    for edge in instance["edges"]:
        if edge["from"] == from_id and edge["to"] == to_id:
            return (w_dist * edge["distance"] + 
                    w_risk * edge["risk"] + 
                    w_battery * edge["battery"])
    
    return float('inf')  # Arista no existe

def calculate_bound(node: Node, instance: dict, weights: Tuple[float, float, float]) -> float:
    """
    Calcula la cota inferior para un nodo.
    
    Cota = coste_actual + suma de aristas mínimas salientes de nodos no visitados
    
    Esta cota es OPTIMISTA: el coste real será >= cota
    """
    bound = node.cost
    
    # Para cada nodo no visitado, sumar la arista más barata que sale de él
    num_vertices = instance["num_vertices"]
    
    for i in range(num_vertices):
        if i not in node.visited:
            # Encontrar la arista más barata desde i
            min_edge = float('inf')
            for j in range(num_vertices):
                if i != j and (j not in node.visited or j == 0):  # Puede volver al hub
                    cost = get_edge_cost(instance, i, j, weights)
                    min_edge = min(min_edge, cost)
            
            if min_edge != float('inf'):
                bound += min_edge
    
    # También necesitamos volver al hub desde el último nodo
    if len(node.path) > 0:
        last = node.path[-1]
        if last != 0:  # Si no estamos ya en el hub
            min_return = float('inf')
            for edge in instance["edges"]:
                if edge["from"] == last and edge["to"] == 0:
                    cost = get_edge_cost(instance, last, 0, weights)
                    min_return = min(min_return, cost)
            # No sumamos aquí porque ya está considerado arriba
    
    return bound

def branch_and_bound(instance: dict, weights: Tuple[float, float, float] = (0.5, 0.3, 0.2)) -> Tuple[List[int], float]:
    """
    Algoritmo Branch & Bound para encontrar la ruta óptima.
    
    Args:
        instance: Instancia del problema (diccionario)
        weights: Pesos para (distancia, riesgo, batería)
    
    Returns:
        (mejor_ruta, mejor_coste)
    """
    num_vertices = instance["num_vertices"]
    
    # Nodo inicial: empezamos en el hub (id=0)
    start_node = Node(
        path=[0],
        visited={0},
        cost=0.0,
        bound=0.0
    )
    start_node.bound = calculate_bound(start_node, instance, weights)
    
    # Cola de prioridad (min-heap): siempre exploramos el nodo más prometedor
    heap = [start_node]
    
    # Mejor solución encontrada hasta ahora
    best_path = None
    best_cost = float('inf')
    
    # Estadísticas
    nodes_explored = 0
    nodes_pruned = 0
    
    while heap:
        # Sacar el nodo con menor cota
        node = heapq.heappop(heap)
        nodes_explored += 1
        
        # PODA: si la cota es peor que la mejor solución, descartar
        if node.bound >= best_cost:
            nodes_pruned += 1
            continue
        
        # ¿Es una solución completa? (visitamos todos los nodos)
        if len(node.visited) == num_vertices:
            # Añadir el regreso al hub
            return_cost = get_edge_cost(instance, node.path[-1], 0, weights)
            total_cost = node.cost + return_cost
            
            # ¿Es mejor que la mejor encontrada?
            if total_cost < best_cost:
                best_cost = total_cost
                best_path = node.path + [0]  # Añadir hub al final
            continue
        
        # BRANCH: expandir - probar ir a cada nodo no visitado
        current = node.path[-1]  # Nodo actual
        
        for next_node in range(num_vertices):
            if next_node not in node.visited:
                # Calcular coste de ir al siguiente nodo
                edge_cost = get_edge_cost(instance, current, next_node, weights)
                
                if edge_cost == float('inf'):
                    continue  # No hay arista
                
                # Crear nuevo nodo
                new_node = Node(
                    path=node.path + [next_node],
                    visited=node.visited | {next_node},
                    cost=node.cost + edge_cost,
                    bound=0.0
                )
                new_node.bound = calculate_bound(new_node, instance, weights)
                
                # Solo añadir si tiene potencial de ser mejor
                if new_node.bound < best_cost:
                    heapq.heappush(heap, new_node)
                else:
                    nodes_pruned += 1
    
    print(f"Nodos explorados: {nodes_explored}")
    print(f"Nodos podados: {nodes_pruned}")
    
    return best_path, best_cost


# Para ejecutar directamente
if __name__ == "__main__":
    # Cargar instancia pequeña
    instance = load_instance("instances/instance_n10.json")
    
    print(f"Resolviendo instancia: {instance['name']}")
    print(f"Vértices: {instance['num_vertices']}")
    print(f"Zonas no-fly: {instance['num_zones']}")
    print()
    
    # Ejecutar Branch & Bound
    path, cost = branch_and_bound(instance)
    
    print(f"\nMejor ruta encontrada: {path}")
    print(f"Coste total: {cost:.2f}")