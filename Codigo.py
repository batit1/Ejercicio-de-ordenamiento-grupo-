import random
import time
import sys

# Aumentar el límite de recursión para Merge Sort en listas muy grandes
# Esto es necesario para manejar listas de 100,000 elementos
sys.setrecursionlimit(200000)

#IMPLEMENTACIÓN DE ALGORITMOS

# 1. Insertion Sort (Adriana - Comparativos Básicos)
def insertion_sort(arr):
    """Inserta cada elemento en su posición correcta dentro de una lista ordenada parcial."""
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        # Mueve los elementos de arr[0..i-1] que son mayores que key, una posición adelante
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

# 2. Merge Sort (Claudia - Divide y Vencerás)
def merge_sort(arr):
    """Divide la lista en mitades, las ordena y las combina."""
    if len(arr) <= 1:
        return arr

    # Dividir
    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]

    # Conquistar (Llamadas recursivas)
    left = merge_sort(left)
    right = merge_sort(right)

    # Combinar
    return merge(left, right)

def merge(left, right):
    """Función auxiliar para combinar dos sublistas ordenadas."""
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    # Añadir los elementos restantes
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# 3. Counting Sort (Tú - No Comparativos)
def counting_sort(arr):
    """Cuenta ocurrencias de cada valor (solo para enteros pequeños no negativos)."""
    if not arr:
        return arr
    
    # Encontrar el valor máximo (k)
    k = max(arr) 
    
    # 1. Inicializar el array de conteo
    count = [0] * (k + 1)
    
    # 2. Contar ocurrencias
    for num in arr:
        count[num] += 1
        
    # 3. Calcular sumas acumuladas (opcional, pero útil para ordenación estable)
    # for i in range(1, k + 1):
    #     count[i] += count[i - 1]
        
    # 4. Construir la lista ordenada (simplemente reconstruyendo a partir de count)
    sorted_arr = []
    for i in range(k + 1):
        # Añadir el número 'i' tantas veces como se haya contado
        sorted_arr.extend([i] * count[i])
        
    return sorted_arr

# 4. Tim Sort (Usamos la función nativa de Python como el 4º algoritmo)
def tim_sort(arr):
    """Usa el algoritmo híbrido nativo de Python (Merge + Insertion)."""
    # Creamos una copia y usamos la función nativa de Python para simular la prueba
    arr.sort() 
    return arr

#FUNCIONES DE PRUEBA Y MEDICIÓN

def generar_datos(n, tipo):
    """Genera listas de datos según el tamaño (n) y el tipo."""
    
    # Generar lista base aleatoria
    if tipo == 'aleatorios' or tipo == 'ordenados' or tipo == 'inversos':
        # Limitamos el rango máximo de los valores al tamaño de la lista (n) 
        # para que Counting Sort y Tim Sort tengan una ejecución comparable.
        datos = [random.randint(0, n) for _ in range(n)]

    if tipo == 'aleatorios':
        return datos
    elif tipo == 'ordenados':
        # La lista ya ordenada
        return sorted(datos)
    elif tipo == 'inversos':
        # La lista ordenada en orden inverso
        return sorted(datos, reverse=True)
    return []

def medir_tiempo(algoritmo, datos):
    """Mide el tiempo de ejecución de un algoritmo en una lista de datos."""
    # Usamos .copy() para que el algoritmo trabaje en una nueva instancia de la lista
    # y no altere los datos para el siguiente algoritmo
    datos_copia = datos.copy() 
    
    inicio = time.time()
    algoritmo(datos_copia)
    tiempo = time.time() - inicio
    return tiempo

#EJECUCIÓN DEL PROGRAMA PRINCIPAL

ALGORITMOS = {
    "Insertion Sort ($O(n^2)$)": insertion_sort,
    "Merge Sort ($O(n \log n)$)": merge_sort,
    "Counting Sort ($O(n+k)$)": counting_sort,
    "Tim Sort (Python Nativo)": tim_sort
}

TAMANOS = [1000, 10000, 100000]
TIPOS_DATOS = ['aleatorios', 'ordenados', 'inversos']

resultados_tabla = []

print("🚀 Iniciando pruebas de ordenación...")
print("-" * 50)

for tipo in TIPOS_DATOS:
    print(f"\n--- TIPO: {tipo.upper()} ---")
    for n in TAMANOS:
        if n == 100000 and tipo != 'aleatorios':
             # En el análisis solo se piden 10k para ordenados e inversos, 
             # pero lo dejamos hasta 100k para ver el comportamiento
             pass 

        datos_prueba = generar_datos(n, tipo)
        fila_resultado = {"Tipo": tipo, "N": n}
        
        print(f"  N={n}: ", end="")
        
        tiempos = {}
        for nombre, func in ALGORITMOS.items():
            
            # Nota: Counting Sort con 100,000 elementos donde k (max_val) es 100,000
            # puede ser lento debido al gran array de conteo, pero se incluye.
            
            t = medir_tiempo(func, datos_prueba)
            tiempos[nombre] = t
            print(f"{nombre.split(' ')[0]}={t:.4f}s", end=" | ")

        print() # Nueva línea

        # Guardar para la tabla
        fila_resultado.update(tiempos)
        resultados_tabla.append(fila_resultado)

print("\n\n PRUEBAS COMPLETADAS.")
print("-" * 50)

#RESUMEN DE LA TABLA DE RESULTADOS

print("RESUMEN PARA LA TABLA DE ANÁLISIS GRUPAL (TIEMPOS EN SEGUNDOS)")

# Encontrar la longitud máxima del nombre del algoritmo para una buena presentación
max_len = max(len(nombre) for nombre in ALGORITMOS) + 2
header = f"| {'Tipo de datos':<12} | {'N':<6} | " + " | ".join([f'{n:<{max_len}}' for n in ALGORITMOS.keys()]) + " |"
print("-" * len(header))
print(header)
print("-" * len(header))

for r in resultados_tabla:
    line = f"| {r['Tipo']:<12} | {r['N']:<6} | "
    for nombre in ALGORITMOS.keys():
        line += f'{r[nombre]:<{max_len}.4f}' + " | "
    print(line[:-2] + " |")

print("-" * len(header))