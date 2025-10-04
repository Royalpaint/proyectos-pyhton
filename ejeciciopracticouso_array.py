import numpy as np
#ejecicio propuesto 1
#variables 
a=-0.5+0.866j;
matA=np.array([
    [1,1,1],
    [1,a,(a**2)],
    [1,(a**2),a]
              ])
print(matA);
A1=np.transpose(matA)
A=A1*(1/3)
print(f"la matriz a multiplicada por 1/3 es: \n {A}")
matB=np.array([
    [100+0j],
    [10-50j],
    [10+30j]
])
print(matB)
tensiones=A @ matB
print(f"Tensión V1 = {tensiones[0,0]:.4f} V")
print(f"Tensión V2 = {tensiones[1,0]:.4f} V")
print(f"Tensión V3 = {tensiones[2,0]:.4f} V")