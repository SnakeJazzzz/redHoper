# experimento_capacidad.py
# Experimento científico: Capacidad de Red Hopfield vs Tamaño de Matriz

from funciones_hopfield import aplanar_matriz, convertir_a_bipolar, recuperar_patron
from patrones_multitamaño import digitos_5x5, digitos_10x10, digitos_15x15, digitos_20x20

def probar_capacidad(digitos, nombre_tamaño):
    """
    Encuentra el máximo número de patrones que la red puede manejar.
    Criterio: Todos convergen en ≤2 iteraciones
    """
    neuronas = len(aplanar_matriz(digitos[0]))
    
    print(f"\n{'='*60}")
    print(f" EXPERIMENTO: {nombre_tamaño}")
    print(f"   Neuronas: {neuronas}")
    print(f"   Capacidad teórica (0.15N): {int(0.15 * neuronas)}")
    print(f"{'='*60}\n")
    
    max_patrones = 0
    detalles = []
    
    # Probar incrementalmente: 2, 3, 4, 5, ..., 10
    for n in range(2, min(len(digitos) + 1, 11)):  # Máximo 10 patrones
        patrones_test = digitos[:n]
        
        # Probar todos los patrones
        todos_ok = True
        resultados = []
        
        for i in range(n):
            try:
                patron = aplanar_matriz(digitos[i])
                patron_bipolar = convertir_a_bipolar(patron)
                resultado, iteraciones = recuperar_patron(patron_bipolar, patrones_test)
                resultados.append(iteraciones)
                
                if iteraciones > 2:
                    todos_ok = False
            except Exception as e:
                print(f"     Error en patrón {i}: {e}")
                todos_ok = False
                resultados.append('E')
        
        # Mostrar resultados
        estado = ' OK' if todos_ok else ' FALLA'
        print(f"   {n} patrones: {resultados} → {estado}")
        detalles.append((n, resultados, todos_ok))
        
        if todos_ok:
            max_patrones = n
        else:
            break  # Ya no tiene sentido probar más
    
    print(f"\nRESULTADOS:")
    print(f"   Capacidad máxima: {max_patrones} patrones")
    print(f"   Ratio capacidad/neuronas: {max_patrones / neuronas:.4f}")
    print(f"   Diferencia vs teoría: {max_patrones - int(0.15 * neuronas)} patrones")
    
    return {
        'neuronas': neuronas,
        'capacidad': max_patrones,
        'ratio': max_patrones / neuronas,
        'detalles': detalles
    }

def main():
    print("\n" + "="*60)
    print(" EXPERIMENTO CIENTÍFICO")
    print(" CAPACIDAD DE RED HOPFIELD vs TAMAÑO DE MATRIZ")
    print("="*60)
    
    resultados = {}
    
    # Probar con diferentes tamaños
    print("\n Ejecutando experimentos...")

    resultados["5×5"] = probar_capacidad(digitos_5x5, "5×5 (25 neuronas)")
    resultados["10×10"] = probar_capacidad(digitos_10x10, "10×10 (100 neuronas)")
    resultados["15×15"] = probar_capacidad(digitos_15x15, "15×15 (225 neuronas)")
    resultados["20×20"] = probar_capacidad(digitos_20x20, "20×20 (400 neuronas)")
    
    # Resumen final
    print("\n" + "="*60)
    print(" RESUMEN COMPARATIVO")
    print("="*60)
    print(f"{'Tamaño':<12} {'Neuronas':<12} {'Capacidad':<12} {'Ratio':<12} {'Teoría'}")
    print("-" * 60)
    
    for tamaño, datos in resultados.items():
        teoria = int(0.15 * datos['neuronas'])
        print(f"{tamaño:<12} {datos['neuronas']:<12} {datos['capacidad']:<12} "
              f"{datos['ratio']:<12.4f} {teoria}")
    
    # Análisis
    print("\n" + "="*60)
    print(" ANÁLISIS:")
    print("="*60)
    
    if len(resultados) >= 2:
        # Calcular fórmula empírica
        ratios = [datos['ratio'] for datos in resultados.values()]
        ratio_promedio = sum(ratios) / len(ratios)
        
        print(f"   Ratio promedio: {ratio_promedio:.4f}")
        print(f"   Fórmula empírica: Capacidad ≈ {ratio_promedio:.4f} × N")
        print(f"   vs Teoría: Capacidad ≈ 0.15 × N")
        print(f"\n    Conclusión: Los patrones con estructura geométrica")
        print(f"      tienen ~{(1 - ratio_promedio/0.15)*100:.1f}% menos capacidad que patrones aleatorios")
    
    # Guardar resultados
    print("\n Guardando resultados...")
    with open("resultados_experimento.txt", "w", encoding='utf-8') as f:
        f.write("RESULTADOS DEL EXPERIMENTO\n")
        f.write("="*60 + "\n\n")
        f.write("Capacidad de Red Hopfield vs Tamaño de Matriz\n\n")
        for tamaño, datos in resultados.items():
            f.write(f"{tamaño}: {datos['capacidad']} patrones ")
            f.write(f"(Ratio: {datos['ratio']:.4f}, Neuronas: {datos['neuronas']})\n")
        
        f.write(f"\nRatio promedio: {ratio_promedio:.4f}\n")
        f.write(f"Fórmula empírica: Capacidad ≈ {ratio_promedio:.4f} × N\n")
    
    print("Resultados guardados en 'resultados_experimento.txt'")

if __name__ == "__main__":
    main()