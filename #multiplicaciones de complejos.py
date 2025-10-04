import numpy as np
# Fasores de Corriente para una carga desbalanceada
I_fase_A = 10.0 + 5.0j
I_fase_B = 8.0 - 2.0j

I_abc = np.array([I_fase_A, I_fase_B]) 
desviacion = np.array([0.5 + 0.1j, -0.3 - 0.2j]) # Desviación esperada

# Suma elemento por elemento:
I_corregida = I_abc + desviacion
print(I_corregida)
# Resultado: [10.5+5.1j, 7.7-2.2j]