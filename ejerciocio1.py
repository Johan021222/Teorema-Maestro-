def quicksort(arreglo, inicio, fin):
    """
    Función principal recursiva que divide el arreglo y lo ordena.
    """
    # Condición de parada: si el inicio cruza el fin, esa parte ya está ordenada
    if inicio < fin:
        # PARTICIÓN: Colocamos el pivote en su lugar final y obtenemos su índice
        indice_pivote = particion(arreglo, inicio, fin)
        
        # Llamadas recursivas para ordenar la mitad izquierda y la mitad derecha
        quicksort(arreglo, inicio, indice_pivote - 1) # Izquierda del pivote
        quicksort(arreglo, indice_pivote + 1, fin)    # Derecha del pivote


def particion(arreglo, inicio, fin):
    """
    Esta función elige el pivote y organiza los elementos:
    Menores al pivote van a la izquierda, mayores a la derecha.
    """
    # 1. EL PIVOTE: 
    # Elegimos el último elemento del sub-arreglo como nuestro pivote de comparación.
    pivote = arreglo[fin]
    
    # 'i' llevará el registro de dónde debe ir el próximo elemento menor al pivote
    i = inicio - 1 
    
    # 2. LA PARTICIÓN:
    # Recorremos el arreglo comparando cada elemento con el pivote
    for j in range(inicio, fin):
        # Si el peso actual es menor o igual al pivote...
        if arreglo[j] <= pivote:
            i += 1 # Movemos nuestro marcador un espacio a la derecha
            # Intercambiamos el elemento menor para enviarlo a la sección izquierda
            arreglo[i], arreglo[j] = arreglo[j], arreglo[i]
            
    # Al terminar el ciclo, colocamos el pivote justo en medio de las dos secciones.
    # (A la derecha del último número menor encontrado)
    arreglo[i + 1], arreglo[fin] = arreglo[fin], arreglo[i + 1]
    
    # Retornamos la posición exacta donde quedó el pivote
    return i + 1

# ==========================================
# PRUEBA DEL ALGORITMO SEGÚN EL EJERCICIO
# ==========================================
if __name__ == "__main__":
    # Entrada proporcionada por el problema
    pesos = [45, 12, 89, 33, 21, 56, 78, 90, 10, 5]
    
    print("Entrada:", pesos)
    
    # Ejecutamos el algoritmo (desde el índice 0 hasta el último)
    quicksort(pesos, 0, len(pesos) - 1)
    
    print("Salida: ", pesos)