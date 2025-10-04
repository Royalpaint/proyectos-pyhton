#ejercicio 1 listas
#por Correa Guerra Eduardo
#una lista es una valiable que almacena un conjunto ordenado de datos ya se reales o complejos
#ejemplo de una lista se busca almacenar las mediciones de corriente en una lista las mediciones fueron las siguientes
#10,12,12,8,5,0;
medC=[10,12,12,8,5,0];
#con lo anterior almacenamos el contenido de la lista ne la variable medC
print(f"la corriente 1 es igual a {medC[0]}");
#ciclo for
caidas_tension = [0.5, 1.2, 0.8, 1.5, 0.9]

for caida in caidas_tension:
    print(f"La caída actual es: {caida} V")
    
    # Condición de verificación (ejemplo de lógica de ingeniería)
    if caida > 1.0:
        print("  ¡Alerta! Desviación excesiva.")