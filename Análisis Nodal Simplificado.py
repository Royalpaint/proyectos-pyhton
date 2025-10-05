import numpy as np

# 1. Matriz de Coeficientes [A] (Matriz de Admitancias del Sistema)
# [ 4  -2 ]
# [ -2  5 ]
A = np.array([[4, -2],[-2, 5]]) # al separa por una , se crea una nueva fila

# 2. Vector de Resultados [b] (Vector de Corrientes Inyectadas)
# [ 10 ]
# [ 5 ]
b = np.array([10, 5])

# 3. Solución del Sistema (np.linalg.solve)
# Resuelve A * x = b, donde x es el vector de tensiones [V1, V2]
tensiones_V = np.linalg.solve(A, b)

print("Matriz de Coeficientes A:\n", A)
print("\nVector de Corrientes b:", b)
print("\n--- Solución del Sistema ---")
# Imprimimos los resultados con nombres claros
print(f"Tensión V1 = {tensiones_V[0]:.4f} V")
print(f"Tensión V2 = {tensiones_V[1]:.4f} V")