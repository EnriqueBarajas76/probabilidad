import numpy as np
import matplotlib.pyplot as plt
import random

def simulacion_camino_aleatorio(num_pasos):
    """
    Simula un camino aleatorio 2D.

    Args:
        num_pasos: El número total de pasos a dar.

    Returns:
        Una tupla de listas (x, y) con las coordenadas de la trayectoria.
    """
    # Inicializar las listas para almacenar las coordenadas X e Y
    x = [0]
    y = [0]
    
    # Empezar desde el origen (0,0)
    posicion_actual_x = 0
    posicion_actual_y = 0

    # Mapeo de direcciones posibles: (dx, dy)
    direcciones = [(0, 1), (0, -1), (1, 0), (-1, 0)] # Arriba, Abajo, Derecha, Izquierda

    for _ in range(num_pasos):
        # Elegir una dirección aleatoria para el próximo paso
        dx, dy = random.choice(direcciones) #
        
        # Actualizar la posición
        posicion_actual_x += dx
        posicion_actual_y += dy
        
        # Almacenar la nueva posición
        x.append(posicion_actual_x)
        y.append(posicion_actual_y)
        
    return x, y

def visualizar_camino(x, y):
    """
    Visualiza el camino aleatorio usando matplotlib.
    """
    plt.figure(figsize=(8, 6))
    plt.plot(x, y, marker='o', markersize=2, linestyle='-', color='b')
    plt.scatter(x[0], y[0], color='green', label='Inicio', zorder=5)
    plt.scatter(x[-1], y[-1], color='red', label='Fin', zorder=5)
    plt.title('Simulación de un Camino Aleatorio 2D')
    plt.xlabel('Coordenada X')
    plt.ylabel('Coordenada Y')
    plt.grid(True)
    plt.legend()
    plt.show()

# --- Uso del programa ---
# Definir el número de pasos para la simulación
NUM_PASOS = 500

# Ejecutar la simulación
coordenadas_x, coordenadas_y = simulacion_camino_aleatorio(NUM_PASOS)

# Visualizar los resultados
visualizar_camino(coordenadas_x, coordenadas_y)
