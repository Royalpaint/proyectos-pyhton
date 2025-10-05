# Ejemplo de Aplicación: Respuesta Transitoria de un Circuito RC
#Módulo 2: Lección 2.1 - SciPy Avanzado (Solución de Ecuaciones Diferenciales)
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

# --- 1. Definición de la EDO como una función Python ---
def rc_circuit(t, Vc, R, C, Vs):
    """
    Función que define la derivada d(Vc)/dt para el circuito RC.
    Argumentos: t (tiempo), Vc (tensión del capacitor), R, C, Vs (parámetros).
    """
    # d(Vc)/dt = (Vs - Vc) / (R * C)
    dVc_dt = (Vs - Vc) / (R * C)
    return dVc_dt

# --- 2. Parámetros y Condiciones Iniciales ---
R = 100.0   #resistencia del circuito
C = 0.0001  #capacitancia del circuito
Vs = 100.0  #voltaje de salida
Vc0 = 0.0  # Condición inicial: El capacitor está descargado en t=0

# Vector de tiempo para la simulación
t_span = [0, 0.06] # Intervalo de simulación (de 0 a 5 constantes de tiempo)
t_puntos = np.linspace(t_span[0], t_span[1], 500) # 500 puntos para graficar

# --- 3. Solución de la EDO con solve_ivp ---
# args=(R, C, Vs) pasa los parámetros adicionales a la función rc_circuit
sol = solve_ivp(
    rc_circuit, 
    t_span,          # [t_inicio, t_fin]
    [Vc0],           # [Condición inicial]
    args=(R, C, Vs), 
    t_eval=t_puntos  # Puntos de tiempo exactos donde queremos la solución
)

# --- 4. Visualización de la Respuesta Transitoria ---
plt.figure(figsize=(9, 5))
# sol.y[0] contiene la tensión Vc
plt.plot(sol.t, sol.y[0], label='$V_c(t)$', color='darkorange', linewidth=2)
plt.axhline(Vs, color='blue', linestyle='--', label='$V_s$ (Estado Estable)') # Voltaje final

plt.title('Respuesta Transitoria de un Circuito RC (SciPy)', fontsize=14)
plt.xlabel('Tiempo (s)', fontsize=12)
plt.ylabel('Tensión del Capacitor (V)', fontsize=12)
plt.grid(True, linestyle=':')
plt.legend()
plt.show()