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