import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp

# --- FUNCIÓN EDO (Correcta) ---
def lotka_volterra(t, z):
    x = z[0]
    y = z[1]
    dx_dt = (2 * x) - x * y
    dy_dt = x * y - 3 * y
    return [dx_dt, dy_dt]

# --- SIMULACIÓN (Correcta) ---
z0 = [15, 8]
tspan = [0, 20]
ts = np.linspace(0, 20, 500) 

sol = solve_ivp(
    lotka_volterra,
    tspan,
    z0,
    t_eval=ts
)

# --- VISUALIZACIÓN (Optimización y Rigor) ---
plt.figure(figsize=(10, 6))

# 1. Graficar ambas poblaciones
plt.plot(sol.t, sol.y[0], label='Presas (x)', color='blue', linewidth=2)
plt.plot(sol.t, sol.y[1], label='Depredadores (y)', color='red', linewidth=2)

# 2. Definir Título y Etiquetas UNA SOLA VEZ
plt.title('Dinámica del Sistema Presa-Depredador (Lotka-Volterra)', fontsize=14)
plt.xlabel('Tiempo (Unidades Arbitrarias)', fontsize=12)
plt.ylabel('Población', fontsize=12) # Etiqueta general, precisa para ambas curvas

# 3. Mostrar elementos finales
plt.grid(True, linestyle='--')
plt.legend(loc='upper right') # Ubicación clara para la leyenda
plt.show()