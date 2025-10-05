import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

# --- 1. Definición del Sistema de EDOs ---
# SciPy espera que y[0] sea x1 (I) y y[1] sea x2 (Vc)
def rlc_circuit(t, y, R, L, C, Vs):
    """
    Función que define las derivadas d(I)/dt y d(Vc)/dt.
    y[0] = I, y[1] = Vc
    """
    I = y[0]  # Corriente
    Vc = y[1] # Tensión del capacitor
    
    # Ecuación 1: d(I)/dt
    dI_dt = (Vs - R * I - Vc) / L
    
    # Ecuación 2: d(Vc)/dt
    dVc_dt = I / C
    
    return [dI_dt, dVc_dt] # DEBE retornar una lista de derivadas

# --- 2. Parámetros y Condiciones Iniciales ---
R = 10.0
L = 0.01
C = 0.0001
Vs = 100.0

# [I(0), Vc(0)]
y0 = [0.0, 0.0] 
t_span = [0, 0.005] # Intervalo de tiempo para observar el transitorio
t_puntos = np.linspace(t_span[0], t_span[1], 500)

# --- 3. Solución del Sistema con solve_ivp ---
sol = solve_ivp(
    rlc_circuit,
    t_span,
    y0,                 # Vector de condiciones iniciales
    args=(R, L, C, Vs), # Parámetros adicionales
    t_eval=t_puntos
)

# --- 4. Visualización de los Resultados ---
plt.figure(figsize=(10, 6))

# Tensión del Capacitor (Vc): sol.y[1]
plt.subplot(2, 1, 1) # Crea un subplot 2 filas, 1 columna, posición 1
plt.plot(sol.t, sol.y[1], label='$V_c(t)$', color='blue')
plt.axhline(Vs, color='gray', linestyle='--', label='$V_s$ (Estado Estable)')
plt.title('Tensión del Capacitor en Circuito RLC (Respuesta Subamortiguada)', fontsize=14)
plt.ylabel('Tensión (V)', fontsize=12)
plt.grid(True, linestyle=':')
plt.legend()

# Corriente (I): sol.y[0]
plt.subplot(2, 1, 2) # Posición 2
plt.plot(sol.t, sol.y[0], label='$I(t)$', color='red')
plt.axhline(0, color='gray', linestyle='--') # En estado estable, la corriente I es 0
plt.xlabel('Tiempo (s)', fontsize=12)
plt.ylabel('Corriente (A)', fontsize=12)
plt.grid(True, linestyle=':')
plt.legend()

plt.tight_layout() # Ajusta automáticamente el espacio entre subplots
plt.show()