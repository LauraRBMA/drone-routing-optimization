# Práctica 2: Planificación de Rutas de Drones

## Modelado del Problema

### Definición formal

El problema se modela como un **grafo dirigido ponderado** G = (V, E, W) donde:

- **V** = {v₀, v₁, ..., vₙ} son los vértices:
  - v₀ es el hub (punto de partida y llegada)
  - v₁...vₙ son los puntos de entrega

- **E** son las aristas (conexiones entre puntos)

- **W** son los pesos de cada arista: W(e) = (distancia, riesgo, batería)

### Objetivo

Encontrar un **circuito hamiltoniano** (ruta que visita todos los nodos exactamente una vez y vuelve al origen) que minimice:

1. **Distancia total** recorrida
2. **Riesgo acumulado** 
3. **Consumo de batería**

### Restricción

La ruta NO puede cruzar ninguna **zona no-fly** (polígono prohibido).