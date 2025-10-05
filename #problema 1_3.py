#problema 1.3
import math
import matplotlib.pyplot as plt
import numpy as np # Necesario para generar datos
#datos del ploblema
carga_kw = [15, 12, 10, 8, 9, 15, 30, 45, 50, 55, 
            60, 58, 55, 52, 50, 48, 55, 65, 70, 68, 60, 40, 25, 20]
t=len(carga_kw)
horas_dia = np.arange(len(carga_kw)) # Genera [0, 1, 2, ..., 23]
print(t)
plt.plot(horas_dia,carga_kw)
plt.title('Curva de Carga Horaria', fontsize=14)
plt.xlabel('Tiempo (H)', fontsize=12)
plt.ylabel("potencia (KW)",fontsize=12)

plt.grid(True, linestyle='--', alpha=0.7)    # Cuadrícula
plt.legend() # Muestra la etiqueta definida en plt.plot (V(t))

plt.show() # Muestra el gráfico