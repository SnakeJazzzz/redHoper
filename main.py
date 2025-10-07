# main.py
from patrones import digitos  
from funciones_hopfield import aplanar_matriz, convertir_a_bipolar, recuperar_patron

def main():
    print("=== RED HOPFIELD - RECONOCIMIENTO DE DÍGITOS ===\n")
    
    # TODOS los 10 dígitos
    patrones = [digitos[0], digitos[6], digitos[8] ]
    
    # PRUEBA 1: Patrón num0 perfecto
    print("PRUEBA 1: Patrón num0 perfecto")
    patron_test = aplanar_matriz(digitos[0])  
    patron_bipolar = convertir_a_bipolar(patron_test)
    resultado, iteraciones = recuperar_patron(patron_bipolar, patrones)
    print(f"Iteraciones: {iteraciones}\n")
    
    # PRUEBA 2: Patrón num5 perfecto
    print("PRUEBA 2: Patrón num5 perfecto")
    patron_test = aplanar_matriz(digitos[6])  # num5
    patron_bipolar = convertir_a_bipolar(patron_test)
    resultado, iteraciones = recuperar_patron(patron_bipolar, patrones)
    print(f"Iteraciones: {iteraciones}\n")
    


if __name__ == "__main__":
    main()
