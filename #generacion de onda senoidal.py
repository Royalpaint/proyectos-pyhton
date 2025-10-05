#generacion de onda senoidal
import math
import matplotlib.pyplot as plt
import numpy as np # Necesario para generar datos
#datos del ploblema
Vp=170; #amplitud de la onda vp
f=60; #frecuencia de la señal
T=0.5; #duracion en s
tiempo = np.linspace(0, T, 500) #crea un vector de tiempo de 0 a 0.5 con 500 elementos
# Vector de Tensión (eje Y). V(t) = Vp * sin(2*pi*f*t)
tension_vt = Vp * np.sin(2 * np.pi * f * tiempo)

# --- 2. Configurar y Mostrar el Gráfico ---
#plt.figure(figsize=(10, 4)) # Define el tamaño de la figura (más ancho que alto)

# Dibuja la línea:
plt.plot(tiempo, tension_vt, label='$V(t)$', color='blue')

# Etiquetas para rigurosidad:
plt.title('Forma de Onda de Tensión de Fase (60 Hz)', fontsize=14)
plt.xlabel('Tiempo (s)', fontsize=12)
plt.ylabel('Tensión (V)', fontsize=12)

# Añadir elementos de referencia clave:
plt.axhline(0, color='black', linewidth=0.5) # Línea en el eje 0
plt.grid(True, linestyle='--', alpha=0.7)    # Cuadrícula
plt.legend() # Muestra la etiqueta definida en plt.plot (V(t))

plt.show() # Muestra el gráfico
# 