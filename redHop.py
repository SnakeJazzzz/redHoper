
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
    

def sumar_matrices(matriz1, matriz2):
    n=len(matriz1)
    #T=matriz_en_cero(vector)
    T= matriz_en_cero(range(n))
    for i in range(n):
        for j in range(n):
            T[i][j] = matriz1[i][j]+matriz2[i][j]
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
        
def recuperar_patron(patron,x1,x2):
    #paso2 - 3
    x1_plano = aplanar_matriz(x1)
    x2_plano = aplanar_matriz(x2)
    patron_U=patron
    #paso 4
    x1_bipolar=convertir_a_bipolar(x1_plano)
    x2_bipolar=convertir_a_bipolar(x2_plano)
    # paso 5 - 6 (mariz producto exerno)
    matriz_PE1 = matriz_producto_externo(x1_bipolar)
    matriz_PE2 = matriz_producto_externo(x2_bipolar)

    #paso 7
    matriz_T=sumar_matrices(matriz_PE1,matriz_PE2)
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
        if vector_activado == x1_bipolar or vector_activado==x2_bipolar:
            print(f"Patrón encontrado en iteración {iteracion}")
            break
        elif patron_anterior is not None and patron_anterior == vector_activado:
             print(f"Convergió en iteración {iteracion} (patrón espurio)")
             break

        else: 
            patron_anterior = patron_U.copy()
            patron_U = vector_activado
            
    return vector_activado, iteracion















# ========== MAIN ==========
if __name__ == "__main__":
    #paso 1: definir patrones
    x1= [[1,1],[1,0]]
    x2= [[0,0],[0,1]]
    
    #Patron 
    U=[0,0,0,0]
    patron_recuperado=recuperar_patron(U,x1,x2)
    print(patron_recuperado)



    
    