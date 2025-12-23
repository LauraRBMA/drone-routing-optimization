"""
Test del módulo de geometría.
"""

from common.geometry import distance, segments_intersect, segment_intersects_polygon

# Test 1: Distancia entre dos puntos
p1 = (0, 0)
p2 = (3, 4)
d = distance(p1, p2)
print(f"Test 1 - Distancia de {p1} a {p2}: {d}")
print(f"  Esperado: 5.0 → {'✓ OK' if d == 5.0 else '✗ ERROR'}")

# Test 2: Segmentos que SÍ se cruzan
#     
#   A       B        Segmento 1: horizontal
#    \     /
#     \   /
#      \ /
#       X  ← Se cruzan
#      / \
#     /   \
#    C     D         Segmento 2: diagonal
#
seg1 = ((0, 0), (10, 10))   # Diagonal ascendente
seg2 = ((0, 10), (10, 0))   # Diagonal descendente
cruzan = segments_intersect(seg1, seg2)
print(f"\nTest 2 - Segmentos que se cruzan: {cruzan}")
print(f"  Esperado: True → {'✓ OK' if cruzan == True else '✗ ERROR'}")

# Test 3: Segmentos que NO se cruzan
#
#   A───────B
#
#           C───────D
#
seg1 = ((0, 0), (5, 0))   # Horizontal arriba
seg2 = ((6, 2), (10, 2))  # Horizontal abajo, separado
cruzan = segments_intersect(seg1, seg2)
print(f"\nTest 3 - Segmentos que NO se cruzan: {cruzan}")
print(f"  Esperado: False → {'✓ OK' if cruzan == False else '✗ ERROR'}")

# Test 4: Segmento que cruza un polígono (cuadrado)
#
#      A─────────────────B
#            ┌─────┐
#            │     │
#            └─────┘
#
poligono = [(2, 2), (5, 2), (5, 5), (2, 5), (2, 2)]  # Cuadrado
segmento = ((0, 3), (10, 3))  # Línea horizontal que lo atraviesa
cruza = segment_intersects_polygon(segmento, poligono)
print(f"\nTest 4 - Segmento cruza polígono: {cruza}")
print(f"  Esperado: True → {'✓ OK' if cruza == True else '✗ ERROR'}")

# Test 5: Segmento que NO cruza el polígono
#
#      A────B
#            
#            ┌─────┐
#            │     │
#            └─────┘
#
segmento = ((0, 7), (10, 7))  # Línea horizontal por ENCIMA
cruza = segment_intersects_polygon(segmento, poligono)
print(f"\nTest 5 - Segmento NO cruza polígono: {cruza}")
print(f"  Esperado: False → {'✓ OK' if cruza == False else '✗ ERROR'}")

print("\n" + "="*40)
print("Tests completados")