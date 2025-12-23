"""
Generador de instancias para el problema de rutas de drones.
Crea archivos JSON con grafos y zonas no-fly aleatorias.
"""

import json
import random
import math
from typing import List, Tuple


def generate_instance(num_deliveries: int, num_zones: int, seed: int = None) -> dict:
    """
    Genera una instancia del problema.
    
    Args:
        num_deliveries: Número de puntos de entrega (N)
        num_zones: Número de zonas no-fly
        seed: Semilla para reproducibilidad
    
    Returns:
        Diccionario con la instancia completa
    """
    if seed is not None:
        random.seed(seed)
    
    # Área del mapa: 100 x 100
    MAP_SIZE = 100
    
    # 1. Crear el HUB en el centro
    hub = {
        "id": 0,
        "x": MAP_SIZE / 2,
        "y": MAP_SIZE / 2,
        "type": "hub"
    }
    
    # 2. Crear puntos de entrega aleatorios
    vertices = [hub]
    for i in range(1, num_deliveries + 1):
        vertex = {
            "id": i,
            "x": random.uniform(5, MAP_SIZE - 5),
            "y": random.uniform(5, MAP_SIZE - 5),
            "type": "delivery"
        }
        vertices.append(vertex)
    
    # 3. Crear aristas (conexiones) entre todos los pares
    edges = []
    for i in range(len(vertices)):
        for j in range(len(vertices)):
            if i != j:
                v1, v2 = vertices[i], vertices[j]
                dist = math.sqrt((v2["x"] - v1["x"])**2 + (v2["y"] - v1["y"])**2)
                edge = {
                    "from": i,
                    "to": j,
                    "distance": round(dist, 2),
                    "risk": round(random.uniform(1, 10), 2),
                    "battery": round(dist * 0.5, 2)  # Batería proporcional a distancia
                }
                edges.append(edge)
    
    # 4. Crear zonas no-fly (polígonos rectangulares simples)
    zones = []
    for i in range(num_zones):
        # Rectángulo aleatorio
        x = random.uniform(10, MAP_SIZE - 30)
        y = random.uniform(10, MAP_SIZE - 30)
        w = random.uniform(10, 20)  # Ancho
        h = random.uniform(10, 20)  # Alto
        
        zone = {
            "id": i,
            "vertices": [
                [x, y],
                [x + w, y],
                [x + w, y + h],
                [x, y + h],
                [x, y]  # Cerrar el polígono
            ]
        }
        zones.append(zone)
    
    # 5. Construir instancia completa
    instance = {
        "name": f"instance_n{num_deliveries}",
        "num_vertices": len(vertices),
        "num_zones": num_zones,
        "vertices": vertices,
        "edges": edges,
        "no_fly_zones": zones
    }
    
    return instance


def save_instance(instance: dict, filepath: str):
    """Guarda una instancia en formato JSON."""
    with open(filepath, 'w') as f:
        json.dump(instance, f, indent=2)
    print(f"Instancia guardada: {filepath}")


# Si ejecutamos este archivo directamente, genera las 4 instancias
if __name__ == "__main__":
    configs = [
        (10, 3, 42),   # N=10, 3 zonas, semilla 42
        (15, 4, 123),  # N=15, 4 zonas, semilla 123
        (20, 4, 456),  # N=20, 4 zonas, semilla 456
        (25, 5, 789),  # N=25, 5 zonas, semilla 789
    ]
    
    for num_deliveries, num_zones, seed in configs:
        instance = generate_instance(num_deliveries, num_zones, seed)
        filepath = f"instances/instance_n{num_deliveries}.json"
        save_instance(instance, filepath)
    
    print("\n¡Todas las instancias generadas!")