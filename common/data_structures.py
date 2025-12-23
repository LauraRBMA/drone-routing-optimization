"""
Estructuras de datos para el problema de rutas de drones.
"""

from dataclasses import dataclass
from typing import List, Tuple
from enum import Enum


class VertexType(Enum):
    """Tipo de vértice en el grafo."""
    HUB = "hub"              # Punto de partida/llegada
    DELIVERY = "delivery"    # Punto de entrega
    RECHARGE = "recharge"    # Estación de recarga


@dataclass
class Vertex:
    """Un vértice (punto) en el grafo."""
    id: int                  # Identificador único
    x: float                 # Coordenada X
    y: float                 # Coordenada Y
    vertex_type: VertexType  # Tipo de punto
    
    @property
    def position(self) -> Tuple[float, float]:
        """Devuelve la posición como tupla (x, y)."""
        return (self.x, self.y)


@dataclass 
class EdgeWeight:
    """
    Peso de una arista (conexión entre dos puntos).
    Multiobjetivo: 3 componentes.
    """
    distance: float   # Distancia en metros
    risk: float       # Nivel de riesgo
    battery: float    # Consumo de batería

@dataclass
class NoFlyZone:
    """
    Zona prohibida representada como polígono.
    El dron no puede cruzar estas zonas.
    """
    id: int
    vertices: List[Tuple[float, float]]  # Lista de puntos (x,y) del polígono
    
    def __post_init__(self):
        # Asegurar que el polígono está cerrado
        if self.vertices[0] != self.vertices[-1]:
            self.vertices.append(self.vertices[0])


@dataclass
class Graph:
    """
    Grafo dirigido ponderado que representa el mapa.
    """
    vertices: List[Vertex]
    edges: dict  # {(id_origen, id_destino): EdgeWeight}
    
    def get_hub(self) -> Vertex:
        """Devuelve el vértice hub."""
        for v in self.vertices:
            if v.vertex_type == VertexType.HUB:
                return v
        return None
    
    def get_delivery_points(self) -> List[Vertex]:
        """Devuelve todos los puntos de entrega."""
        return [v for v in self.vertices if v.vertex_type == VertexType.DELIVERY]
    
    def get_edge_weight(self, from_id: int, to_id: int) -> EdgeWeight:
        """Devuelve el peso de una arista."""
        return self.edges.get((from_id, to_id))


@dataclass
class Instance:
    """
    Una instancia completa del problema.
    Contiene el grafo y las zonas no-fly.
    """
    name: str
    graph: Graph
    no_fly_zones: List[NoFlyZone]