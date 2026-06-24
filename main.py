# Datos de la Consigna 1

#Usuarios que acceden a traves de API
A = [101, 102, 103, 104, 105, 106]
#Usuarios que acceden a traves de la web
B = [104, 105, 106, 107, 108]
#Usuarios que han generado errores
C = [102, 105, 109]

# Datos de la Consigna 3
Matriz_M = [
    [120, 150, 100],
    [200, 180, 220],
    [90, 110, 95]
]

Matriz_C = [
    [30, 20, 10],
    [15, 25, 20],
    [40, 10, 30]
]

print(Matriz_M, Matriz_C)

print("---Consigna 1---")

#Interseccion AB (de las listas de la consigna 1)
#Elementos de ambos vectores que se repiten
interseccion_AB=[]

#Recorro la lista A
for i in A:
    #Recorro la lista B
    for j in B:
        #Si son iguales agregarlos al vector de intersección
        if i==j:
            interseccion_AB.append(i)
            
print("Usuarios que que utilizan la Web y API:", interseccion_AB)

#Usuarios que usan al menos una pltaforma

union_AB=[]

for i in A:
    #Agregamos todos los elementos de A al vector
    union_AB.append(i)
    
#Recorremos el vector B 
for j in B:
    #Inicializamos diciendo que ningun elemento se repite
    ya_esta=False
    #Recorremos el vector Union
    for k in union_AB: 
        #Si hay elementos repetidos comparando los elementos de B y los que ya estan en el vectori union
        if i==j:
            ya_esta=True
    #Si el elemento no se repite, se agrega al vector    
    if ya_esta==False:
        union_AB.append(j)
            
print("Usuarios que acceden en al menos una plataforma: ", union_AB)

#Usuarios que utilizan la plataforma pero no presentan errores ( (A u B) - C )

plataforma_sin_errores=[]

for i in union_AB:
    error = False
    for j in C:
        if i == j:
            error = True
    if error==False:
        plataforma_sin_errores.append(i)

print("Usuarios en la plataforma sin errores:", plataforma_sin_errores)

#Usuarios que solo usan una plataforma (Diferencia Simétrica A ^ B)

una_sola_plataforma=[]

# Elementos de A que no están en B
for i in A:
    esta_en_b = False
    for j in B:
        if i == j:
            esta_en_b = True
    if not esta_en_b:
        una_sola_plataforma.append(i)
        
# Elementos de B que no están en A
for i in B:
    esta_en_a = False
    for j in A:
        if i == j:
            esta_en_a = True
    if not esta_en_a:
        una_sola_plataforma.append(i)

print("Usuarios exclusivos de una sola plataforma (A ^ B):", una_sola_plataforma)

#Detectar usuarios en C pero no en A u B ( C - (A u B) )

con_errores = []

for i in C:
    esta_en_union = False
    for j in union_AB:
        if i == j:
            esta_en_union = True
            
    if not esta_en_union:
        con_errores.append(i)

print("Usuarios en C que no están en A u B:", con_errores)

# Condición: (p o q) y r  ==> (Pertenece a A o Pertenece a B) y Pertenece a C
usuarios_criticos = []
usuarios_no_criticos = []

# Unificamos todos los IDs únicos del sistema para evaluarlos
todos_los_usuarios = []
for lista in [A, B, C]:
    for usuario in lista:
        existe = False
        
        for u in todos_los_usuarios:
            if usuario == u:
                existe = True
                
        if not existe:
            todos_los_usuarios.append(usuario)
            
# Evaluación lógica manual individual por usuario
for usuario in todos_los_usuarios:
    # Evaluar p (Pertenece a A)
    p = False
    for u_a in A:
        if usuario == u_a:
            p = True
            
    # Evaluar q (Pertenece a B)
    q = False
    for u_b in B:
        if usuario == u_b:
            q = True
            
    # Evaluar r (Pertenece a C)
    r = False
    for u_c in C:
        if usuario == u_c:
            r = True
            
# Evaluar la condición lógica: (p o q) y r
    if (p or q) and r:
        usuarios_criticos.append(usuario)
    else:
        usuarios_no_criticos.append(usuario)

print("Usuarios Críticos:", usuarios_criticos)
print("Usuarios No Críticos:", usuarios_no_criticos)

print("---Consigna3---")

# 3.1. Tiempo promedio de ejecución por función (Promedio por FILA de M)
print("Tiempo promedio de ejecución por función:")
for i in range(len(Matriz_M)):
    suma_fila = 0
    for j in range(len(Matriz_M[i])):
        suma_fila += Matriz_M[i][j]
    promedio_fila = suma_fila / len(Matriz_M[i])
    print(f"  Función {i+1}: {promedio_fila:.2f} ms")

# 3.2. Tiempo promedio de ejecución por servidor (Promedio por COLUMNA de M)
print("Tiempo promedio de ejecución por servidor:")
columnas = len(Matriz_M[0])
filas = len(Matriz_M)
for j in range(columnas):
    suma_columna = 0
    for i in range(filas):
        suma_columna += Matriz_M[i][j]
    promedio_columna = suma_columna / filas
    print(f"  Servidor {j+1}: {promedio_columna:.2f} ms")

# 4. Calcular la matriz transpuesta de M (Intercambiar filas por columnas)
M_transpuesta = []
for j in range(columnas):
    nueva_fila = []
    for i in range(filas):
        nueva_fila.append(Matriz_M[i][j])
    M_transpuesta.append(nueva_fila)

print("Matriz Transpuesta de M:")
for fila in M_transpuesta:
    print(" ", fila)

# 5. Calcular el producto matricial T = M * C
# Inicializamos la matriz T de tamaño 3x3 llena de ceros de manera limpia
T = [
    [0, 0, 0],
    [0, 0, 0],
    [0, 0, 0]
]

for i in range(len(Matriz_M)):          # Recorre filas de M
    for j in range(len(Matriz_C[0])): # Recorre columnas de C
        suma_producto = 0
        for k in range(len(Matriz_C)): # Multiplicación término a término
            suma_producto += Matriz_M[i][k] * Matriz_C[k][j]
        T[i][j] = suma_producto

print("Matriz resultante del producto T = M * C:")
for fila in T:
    print(" ", fila)

# 8. Determinar si la matriz M es simétrica (M == M_transpuesta)
es_simetrica = True
for i in range(filas):
    for j in range(columnas):
        if Matriz_M[i][j] != Matriz_M[j][i]:
            es_simetrica = False

if es_simetrica:
    print("La matriz M es SIMÉTRICA.")
else:
    print("La matriz M NO es simétrica.")

# 9. Calcular el determinante de M (Matriz 3x3 mediante la Regla de Sarrus)
# M = [[a, b, c], [d, e, f], [g, h, i]]
a, b, c = Matriz_M[0][0], Matriz_M[0][1], Matriz_M[0][2]
d, e, f = Matriz_M[1][0], Matriz_M[1][1], Matriz_M[1][2]
g, h, i = Matriz_M[2][0], Matriz_M[2][1], Matriz_M[2][2]

determinante = (a*e*i + b*f*g + c*d*h) - (c*e*g + a*f*h + b*d*i)
print(f"Determinante de la matriz M: {determinante}")

if determinante != 0:
    print("Es posible obtener la inversa (La matriz es invertible).")
else:
    print("No es posible obtener la inversa (La matriz NO es invertible).")