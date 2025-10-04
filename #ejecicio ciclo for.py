#ejecicio ciclo for
#Tienes un alimentador de distribución que consta de 
# varios tramos. Cada tramo tiene una longitud diferente 
# y transporta una corriente distinta. Queremos calcular 
# la pérdida de potencia activa 
# (P total del alimentador, 
# sabiendo que la pérdida en cada tramo se calcula con la fórmula:
#P=I^2*R*L
#donde I es la corriente(Amper)
#R es la resistencia del conductor en(ohm)
#L es su longitud (M)
#datos del problema
# Lista de corrientes (en Amperios) para los Tramos 1, 2, 3 y 4
corrientes_tramos = [150.0, 120.0, 85.0, 50.0] 

# Lista de longitudes (en kilómetros) para los Tramos 1, 2, 3 y 4
longitudes_tramos = [2.5, 1.8, 3.0, 1.0]

# Resistencia del conductor por km (constante para todos los tramos)
resistencia_por_km = 0.15  # Ohmios/km
#calcular e imprimir los resultados
P=[0,0,0,0 ];
Ptotales=0
for i in range(4):
    I=corrientes_tramos[i];
    L=longitudes_tramos[i];
    P[i]=(I**2)*L*resistencia_por_km;
    print(f"la potencia perdida en el tramo {i} es de {P[i]} W ")        
    Ptotales=Ptotales+P[i];
print(f"las perdidas totales son iguales a {Ptotales} W")