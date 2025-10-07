# main.py
# Red Hopfield - Reconocimiento de Dígitos
# Interfaz interactiva

from funciones_hopfield import aplanar_matriz, convertir_a_bipolar, recuperar_patron
from patrones_multitamaño import (
    digitos_5x5, digitos_10x10, digitos_15x15, digitos_20x20,
    letras_inexistentes_5x5, letras_inexistentes_10x10, letras_inexistentes_15x15, letras_inexistentes_20x20
)
import random

# Diccionario para acceso fácil por tamaño
PATRONES_POR_TAMAÑO = {
    '5x5': {'digitos': digitos_5x5, 'letras': letras_inexistentes_5x5, 'dim': 5},
    '10x10': {'digitos': digitos_10x10, 'letras': letras_inexistentes_10x10, 'dim': 10},
    '15x15': {'digitos': digitos_15x15, 'letras': letras_inexistentes_15x15, 'dim': 15},
    '20x20': {'digitos': digitos_20x20, 'letras': letras_inexistentes_20x20, 'dim': 20}
}

def agregar_ruido(vector, porcentaje=10):
    """
    Agrega ruido a un vector bipolar invirtiendo un % de sus elementos.
    
    Args:
        vector: Vector bipolar [-1, 1, -1, ...]
        porcentaje: % de píxeles a cambiar (default: 10%)
    
    Returns:
        Vector con ruido
    """
    vector_ruidoso = vector.copy()
    n = len(vector)
    num_cambios = max(1, int(n * porcentaje / 100))
    
    # Seleccionar índices aleatorios
    indices = random.sample(range(n), num_cambios)
    
    # Invertir valores
    for i in indices:
        vector_ruidoso[i] *= -1
    
    return vector_ruidoso, num_cambios

def visualizar_patron(vector_bipolar, ancho=10):
    """
    Visualiza un vector bipolar como matriz de caracteres.
    
    Args:
        vector_bipolar: Vector de valores -1 y 1
        ancho: Ancho de la matriz (default: 10)
    """
    print()
    for i in range(0, len(vector_bipolar), ancho):
        fila = vector_bipolar[i:i+ancho]
        linea = ""
        for val in fila:
            linea += "██" if val == 1 else "░░"
        print("   " + linea)
    print()

def mostrar_menu_principal():
    """Muestra el menú principal."""
    print("\n" + "="*60)
    print("🧠 RED HOPFIELD - RECONOCIMIENTO DE DÍGITOS")
    print("="*60)
    print("\nOPCIONES:")
    print("  1. Seleccionar tamaño de matriz (5×5, 10×10, 15×15, 20×20)")
    print("  2. Seleccionar patrones a memorizar (ej: 0,1,5)")
    print("  3. Probar con dígito perfecto (0-9)")
    print("  4. Probar con dígito + ruido")
    print("  5. Probar con patrón inexistente (Z, X, T)")
    print("  6. Ver estado de la red")
    print("  7. Salir")
    print("="*60)

def opcion_seleccionar_patrones(todos_digitos):
    """Opción 2: Seleccionar qué dígitos memorizar."""
    print("\n🔢 SELECCIONAR PATRONES A MEMORIZAR")
    print("-" * 60)
    print("Ingresa los dígitos que quieres que la red memorice.")
    print("Ejemplo: 0,1,5  (memorizará los dígitos 0, 1 y 5)")
    print("\n⚠️  Recomendación: Usa máximo 3-4 dígitos para mejor rendimiento")
    
    while True:
        entrada = input("\nDígitos separados por coma (ej: 0,1,5) o 'v' para volver: ")
        
        if entrada.lower() == 'v':
            return None
        
        try:
            # Parsear entrada
            indices = [int(x.strip()) for x in entrada.split(',')]
            
            # Validar
            if not all(0 <= i <= 9 for i in indices):
                print("❌ Error: Solo números del 0 al 9")
                continue
            
            if len(indices) != len(set(indices)):
                print("❌ Error: No repitas dígitos")
                continue
            
            if len(indices) == 0:
                print("❌ Error: Debes seleccionar al menos 1 dígito")
                continue
            
            # Crear lista de patrones seleccionados
            patrones_seleccionados = [todos_digitos[i] for i in indices]
            
            print(f"\n✅ Patrones seleccionados: {indices}")
            print(f"   Total: {len(indices)} dígitos en memoria")
            
            if len(indices) > 4:
                print(f"   ⚠️  ADVERTENCIA: Con {len(indices)} patrones, la red puede tener")
                print(f"      dificultades para converger correctamente.")
            
            return patrones_seleccionados, indices

        except ValueError:
            print("❌ Formato inválido. Usa: 0,1,5")

def opcion_digito_perfecto(patrones, dim):
    """Opción 3: Probar con dígito perfecto."""
    print("\n🔢 PRUEBA CON DÍGITO PERFECTO")
    print("-" * 60)
    
    while True:
        entrada = input("Ingresa un dígito (0-9) o 'v' para volver: ")
        
        if entrada.lower() == 'v':
            return
        
        if not entrada.isdigit() or int(entrada) not in range(10):
            print("❌ Entrada inválida. Debe ser un número del 0 al 9.")
            continue
        
        digito = int(entrada)
        
        print(f"\n✨ Probando con el dígito {digito}...")
        print("Patrón de entrada:")
        
        patron = aplanar_matriz(patrones[digito])
        patron_bipolar = convertir_a_bipolar(patron)
        visualizar_patron(patron_bipolar, dim)
        
        print("Ejecutando red Hopfield...")
        resultado, iteraciones = recuperar_patron(patron_bipolar, patrones)
        
        print(f"\n✅ Resultado: Convergió en {iteraciones} iteración(es)")
        
        continuar = input("\n¿Probar otro dígito? (s/n): ")
        if continuar.lower() != 's':
            return

def opcion_digito_con_ruido(patrones, dim):
    """Opción 3: Probar con dígito + ruido."""
    print("\n🎲 PRUEBA CON DÍGITO + RUIDO")
    print("-" * 60)
    
    while True:
        entrada = input("Ingresa un dígito (0-9) o 'v' para volver: ")
        
        if entrada.lower() == 'v':
            return
        
        if not entrada.isdigit() or int(entrada) not in range(10):
            print("❌ Entrada inválida.")
            continue
        
        digito = int(entrada)
        
        # Pedir nivel de ruido
        while True:
            try:
                ruido = input("Nivel de ruido (5-50%): ")
                ruido = int(ruido)
                if 5 <= ruido <= 50:
                    break
                print("❌ Debe ser entre 5 y 50%")
            except:
                print("❌ Entrada inválida")
        
        print(f"\n✨ Probando dígito {digito} con {ruido}% de ruido...")
        
        patron = aplanar_matriz(patrones[digito])
        patron_bipolar = convertir_a_bipolar(patron)
        patron_ruidoso, num_cambios = agregar_ruido(patron_bipolar, ruido)
        
        print(f"\nPatrón original (dígito {digito}):")
        visualizar_patron(patron_bipolar, dim)
        
        print(f"Patrón con ruido ({num_cambios} píxeles cambiados):")
        visualizar_patron(patron_ruidoso, dim)
        
        print("Ejecutando red Hopfield...")
        resultado, iteraciones = recuperar_patron(patron_ruidoso, patrones)
        
        print(f"\n✅ Resultado: Convergió en {iteraciones} iteración(es)")
        print("Patrón recuperado:")
        visualizar_patron(resultado, dim)
        
        continuar = input("\n¿Probar otro? (s/n): ")
        if continuar.lower() != 's':
            return

def opcion_patron_inexistente(patrones_digitos, letras, dim):
    """Opción 4: Probar con patrón inexistente (Z, X, T)."""
    print("\n❓ PRUEBA CON PATRÓN INEXISTENTE")
    print("-" * 60)
    print("Letras disponibles: Z, X, T")
    
    while True:
        entrada = input("\nSelecciona una letra (Z/X/T) o 'v' para volver: ").upper()
        
        if entrada == 'V':
            return
        
        if entrada not in ['Z', 'X', 'T']:
            print("❌ Letra inválida.")
            continue
        
        indice = {'Z': 0, 'X': 1, 'T': 2}[entrada]
        
        print(f"\n✨ Probando con letra {entrada} (no está en la memoria de la red)...")
        print("Patrón de entrada:")
        
        patron = aplanar_matriz(letras[indice])
        patron_bipolar = convertir_a_bipolar(patron)
        visualizar_patron(patron_bipolar, dim)
        
        print("Ejecutando red Hopfield...")
        print("(La red intentará encontrar el dígito más parecido)\n")
        
        resultado, iteraciones = recuperar_patron(patron_bipolar, patrones_digitos)
        
        print(f"\n✅ Resultado: Convergió en {iteraciones} iteración(es)")
        print("Patrón al que convergió:")
        visualizar_patron(resultado, dim)
        
        continuar = input("\n¿Probar otra letra? (s/n): ")
        if continuar.lower() != 's':
            return

def opcion_ver_capacidad(patrones, patrones_seleccionados):
    """Opción 6: Mostrar info sobre capacidad y estado actual."""
    print("\n📊 ESTADO DE LA RED")
    print("-" * 60)
    
    n_neuronas = len(aplanar_matriz(patrones[0]))
    n_patrones_total = len(patrones)
    n_patrones_memoria = len(patrones_seleccionados)
    
    print(f"   Neuronas: {n_neuronas}")
    print(f"   Patrones disponibles: {n_patrones_total} (0-9)")
    print(f"   Patrones en memoria: {n_patrones_memoria}")
    
    if n_patrones_memoria > 0:
        print(f"   Patrones memorizados: {patrones_seleccionados}")
    else:
        print(f"   ⚠️  No hay patrones en memoria. Usa opción 2 para seleccionar.")
    
    print(f"\n   Capacidad teórica (0.15N): {int(0.15 * n_neuronas)}")
    print(f"   Capacidad práctica estimada: ~{max(2, int(0.03 * n_neuronas))} patrones")
    print(f"\n   💡 Tip: Con {n_neuronas} neuronas, recomendamos memorizar máximo 3-4 dígitos")
    
    input("\nPresiona Enter para continuar...")

def main():
    """Función principal con menú interactivo."""
    tamaño_actual = '10x10'  # Tamaño por defecto
    patrones_memoria = None  # Patrones memorizados
    indices_memoria = []     # Índices de los patrones
    
    while True:
        mostrar_menu_principal()
        print(f"\n📏 Tamaño actual: {tamaño_actual}")
        
        if patrones_memoria:
            print(f"🧠 Patrones en memoria: {indices_memoria} ({len(indices_memoria)} dígitos)")
        else:
            print(f"🧠 Patrones en memoria: Ninguno (usa opción 2)")
        
        opcion = input("\nSelecciona una opción (1-7): ")
        
        if opcion == '1':
            # Seleccionar tamaño
            print("\n📏 SELECCIONAR TAMAÑO DE MATRIZ")
            print("-" * 60)
            print("1. 5×5 (25 neuronas) - Capacidad muy limitada")
            print("2. 10×10 (100 neuronas) - Mejor capacidad")
            print("3. 15×15 (225 neuronas) - Capacidad intermedia")
            print("4. 20×20 (400 neuronas) - Menor capacidad (patrones dispersos)")

            tam = input("\nSelecciona (1-4): ")
            if tam == '1':
                tamaño_actual = '5x5'
            elif tam == '2':
                tamaño_actual = '10x10'
            elif tam == '3':
                tamaño_actual = '15x15'
            elif tam == '4':
                tamaño_actual = '20x20'
            else:
                print("❌ Opción inválida")
                continue
            
            print(f"✅ Tamaño cambiado a {tamaño_actual}")
            # Reset patrones al cambiar tamaño
            patrones_memoria = None
            indices_memoria = []
            print("⚠️  Los patrones en memoria fueron reiniciados. Selecciona nuevos patrones.")
            
        elif opcion == '2':
            # Seleccionar patrones
            config = PATRONES_POR_TAMAÑO[tamaño_actual]
            resultado = opcion_seleccionar_patrones(config['digitos'])
            
            if resultado:
                patrones_memoria, indices_memoria = resultado
            
        elif opcion == '3':
            # Probar dígito perfecto
            if not patrones_memoria:
                print("\n❌ Error: Primero debes seleccionar patrones (opción 2)")
                input("Presiona Enter para continuar...")
                continue
            
            config = PATRONES_POR_TAMAÑO[tamaño_actual]
            opcion_digito_perfecto(patrones_memoria, config['dim'])
            
        elif opcion == '4':
            # Probar con ruido
            if not patrones_memoria:
                print("\n❌ Error: Primero debes seleccionar patrones (opción 2)")
                input("Presiona Enter para continuar...")
                continue
            
            config = PATRONES_POR_TAMAÑO[tamaño_actual]
            opcion_digito_con_ruido(patrones_memoria, config['dim'])
            
        elif opcion == '5':
            # Probar patrón inexistente
            if not patrones_memoria:
                print("\n❌ Error: Primero debes seleccionar patrones (opción 2)")
                input("Presiona Enter para continuar...")
                continue
            
            config = PATRONES_POR_TAMAÑO[tamaño_actual]
            opcion_patron_inexistente(patrones_memoria, config['letras'], config['dim'])
            
        elif opcion == '6':
            # Ver estado
            config = PATRONES_POR_TAMAÑO[tamaño_actual]
            opcion_ver_capacidad(config['digitos'], indices_memoria)
            
        elif opcion == '7':
            print("\n👋 ¡Hasta luego!")
            print("="*60)
            break
        else:
            print("\n❌ Opción inválida. Intenta de nuevo.")

if __name__ == "__main__":
    main()
