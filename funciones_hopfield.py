
def aplanar_matriz(matriz):
    vector = []
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            vector.append(matriz[i][j])
    return vector
        

def convertir_a_bipolar(vector):
    vector_bipolar=[]
    for i in range(len(vector)):
        if vector[i] >= 1:
            vector_bipolar.append(1)
        else:
            vector_bipolar.append(-1)
    return vector_bipolar

def matriz_en_cero(vector):
    n=len(vector)
    matriz=[]
    #matriz vacia nxn
    for i in range(n):
        fila=[]
        for j in range(n):
            fila.append(0)
        
        matriz.append(fila)
    return matriz
       

def matriz_producto_externo(vector):

    n=len(vector)
    matriz=matriz_en_cero(vector)
    #calcular producto externo
    for i in range(n):
        for j in range(n):
            matriz[i][j]=vector[i] * vector[j]

    return matriz
    
def sumar_matrices(lista_matrices):
    m=len(lista_matrices)
    n=len(lista_matrices[0])
    T= matriz_en_cero([0]*n)

    for x in range(m):
        for i in range(n):
            for j in range(n):
                T[i][j]+=lista_matrices[x][i][j]
    return T

def diagonal_cero(matriz):
    n=len(matriz)
    for i in range(n):
        for j in range(n):
            if i == j:
                matriz[i][j]=0
    return matriz

def multiplicar_vector_matriz(vector, matriz):
    patron=vector
    T = matriz

    vector_resultante= []
    n=len(T)
    for i in range(n):
        suma = 0
        for j in range(n):
            suma += patron[j] * T[i][j]

        vector_resultante.append(suma)

    return vector_resultante

def funcion_activacion(vector):
    vector_activado = []
    n=len(vector)
    for i in range(n):
        if vector[i] >0:
            vector_activado.append(1)
        elif vector[i]<0:
            vector_activado.append(-1)
        else:
            vector_activado.append(vector[i-1])
            
    return vector_activado
        
def recuperar_patron(patron,lista_matrices):

    patron_U=patron
    m = len(lista_matrices)
    #paso 2 a 6
    #ciclo for para recibir las variables xn_plano xn_bipolar y matriz_PEn
    matrices_PEn = []
    vectores_bipolares = []
    for i in range(m):
        xn_plano = aplanar_matriz(lista_matrices[i])
        xn_bipolar = convertir_a_bipolar(xn_plano)
        vectores_bipolares.append(xn_bipolar)
        matrices_PEn.append(matriz_producto_externo(xn_bipolar))
        
    #paso 7
    matriz_T = sumar_matrices(matrices_PEn)
    #paso 8 
    matriz_T_con_diagonal=diagonal_cero(matriz_T)

    #paso 12
    iteracion=0
    patron_anterior=None

    while True:
       
        iteracion+=1
        #paso 9
        vector_resultante=multiplicar_vector_matriz(patron_U, matriz_T_con_diagonal)
        #paso 10
        vector_activado = funcion_activacion(vector_resultante)

        # Paso 11 Verificar si coincide con algún patrón
        patron_encontrado= False
        for i in range(m):
            if vector_activado == vectores_bipolares[i]:
                print(f"Patrón {i} encontrado en iteración {iteracion}")
                patron_encontrado=True
                break #Salir del for
        if patron_encontrado:
            break #Salir del while
        
        if patron_anterior is not None and patron_anterior == vector_activado:
            print(f"Convergió en iteración {iteracion} (patrón espurio)")
            patron_encontrado= True
            break

            
        patron_anterior = patron_U.copy()
        patron_U = vector_activado
            

            
    return vector_activado, iteracion






















    
    