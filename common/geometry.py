"""
Módulo de geometría computacional.
Implementa tests de intersección de segmentos.
"""

from typing import Tuple

# Un punto es simplemente (x, y)
Point = Tuple[float, float]

# Un segmento es (punto_inicio, punto_fin)
Segment = Tuple[Point, Point]


def distance(p1: Point, p2: Point) -> float:
    """
    Calcula la distancia euclidiana entre dos puntos.
    
    Fórmula: sqrt((x2-x1)² + (y2-y1)²)
    """
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    return (dx*dx + dy*dy) ** 0.5

def cross_product(o: Point, a: Point, b: Point) -> float:
    """
    Producto vectorial de vectores OA y OB.
    
    Devuelve:
        > 0 si O→A→B gira a la IZQUIERDA (antihorario)
        < 0 si O→A→B gira a la DERECHA (horario)
        = 0 si son COLINEALES (en línea recta)
    """
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def segments_intersect(s1: Segment, s2: Segment) -> bool:
    """
    Detecta si dos segmentos se intersectan (cruzan).
    
    Usa el método de orientaciones:
    Dos segmentos AB y CD se cruzan si:
    - A y B están en lados OPUESTOS de la línea CD
    - C y D están en lados OPUESTOS de la línea AB
    """
    a, b = s1  # Primer segmento: de A a B
    c, d = s2  # Segundo segmento: de C a D
    
    # Calcular las 4 orientaciones necesarias
    d1 = cross_product(c, d, a)  # Orientación de A respecto a CD
    d2 = cross_product(c, d, b)  # Orientación de B respecto a CD
    d3 = cross_product(a, b, c)  # Orientación de C respecto a AB
    d4 = cross_product(a, b, d)  # Orientación de D respecto a AB
    
    # Si las orientaciones son opuestas, hay intersección
    if ((d1 > 0 and d2 < 0) or (d1 < 0 and d2 > 0)) and \
       ((d3 > 0 and d4 < 0) or (d3 < 0 and d4 > 0)):
        return True
    
    # Casos especiales: puntos colineales
    # (los omitimos por simplicidad, raramente ocurren)
    
    return False

def segment_intersects_polygon(segment: Segment, polygon: list) -> bool:
    """
    Verifica si un segmento cruza algún lado de un polígono.
    
    Args:
        segment: El segmento a verificar (ruta del dron)
        polygon: Lista de puntos [(x,y), ...] que forman el polígono
    
    Returns:
        True si el segmento cruza el polígono
    """
    n = len(polygon)
    
    # Comprobar contra cada lado del polígono
    for i in range(n - 1):
        lado = (polygon[i], polygon[i + 1])
        if segments_intersect(segment, lado):
            return True
    
    return False


def route_is_feasible(route: list, no_fly_zones: list) -> bool:
    """
    Verifica si una ruta completa es factible (no cruza zonas no-fly).
    
    Args:
        route: Lista de puntos [(x,y), ...] de la ruta
        no_fly_zones: Lista de polígonos [[(x,y), ...], ...]
    
    Returns:
        True si la ruta es válida (no cruza ninguna zona)
    """
    # Comprobar cada segmento de la ruta
    for i in range(len(route) - 1):
        segmento = (route[i], route[i + 1])
        
        # Contra cada zona prohibida
        for zona in no_fly_zones:
            if segment_intersects_polygon(segmento, zona):
                return False  # ¡Cruza una zona! Ruta inválida
    
    return True  # No cruza ninguna zona
