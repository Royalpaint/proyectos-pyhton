# Ejemplo de Aplicación: Respuesta Transitoria de un Circuito RC
#Módulo 2: Lección 2.1 - SciPy Avanzado (Solución de Ecuaciones Diferenciales)
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt
# --- 1. Definición de la EDO como una función Python ---
def rL_circuit(t, I, R, L, Vs):
    """
    Función que define la derivada d(Vc)/dt para el circuito RC.
    Argumentos: t (tiempo), Vc (tensión del capacitor), R, C, Vs (parámetros).
    """
    # d(Vc)/dt = (Vs - Vc) / (R * C)
    dI_dt = (Vs-R*I)/L
    return dI_dt

# --- 2. Parámetros y Condiciones Iniciales ---
R = 5   #resistencia del circuito
L = 0.05  #capacitancia del circuito
Vs = 24  #voltaje de salida
I = 0.0  # Condición inicial: El capacitor está descargado en t=0
Tspan=[0,0.03] #tiempo de simulacion
Tp=np.linspace(Tspan[0],Tspan[1],500)#500 puntos para simular
sol=solve_ivp(
    rL_circuit,
    Tspan,  #T inicio a fin
    [I],    #condicion inicial corriente
    args=(R,L,Vs),  #argumentos de la funcion
    t_eval=Tp   #numero de puntos a simular
)
plt.figure(figsize=(9, 5))
# sol.y[0] contiene la tensión Vc
plt.plot(sol.t, sol.y[0], label='$I(t)$', color='darkorange', linewidth=2)

plt.title('línea del estado estable', fontsize=14)
plt.xlabel('Tiempo (s)', fontsize=12)
plt.ylabel('corriente (I(t))', fontsize=12)
plt.grid(True, linestyle=':')
plt.legend()
plt.show()