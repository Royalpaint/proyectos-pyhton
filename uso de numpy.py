import numpy as np

tensiones_base = np.array([220.0, 220.0, 220.0]) # 3 fases

# Multiplicar por una constante (Escalar)
tensiones_fase_neutro = tensiones_base / np.sqrt(3) 

print(tensiones_fase_neutro) 
# Resultado: [69.2820323, 69.2820323, 69.2820323]