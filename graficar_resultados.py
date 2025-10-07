# graficar_resultados.py
# Visualización gráfica de los resultados del experimento
# NOTA: Requiere matplotlib - instalar con: pip install matplotlib

try:
    import matplotlib.pyplot as plt
except ImportError:
    print(" Error: matplotlib no está instalado")
    print("   Instala con: pip install matplotlib")
    exit(1)

def leer_resultados_experimento():
    """
    Lee los resultados del archivo generado por experimento_capacidad.py
    """
    try:
        with open("resultados_experimento.txt", "r", encoding='utf-8') as f:
            contenido = f.read()

        # Parsear resultados
        neuronas = []
        capacidad = []

        for linea in contenido.split('\n'):
            if '×' in linea and 'patrones' in linea:
                # Extraer neuronas y capacidad
                if '5×5' in linea:
                    n = 25
                elif '10×10' in linea:
                    n = 100
                elif '15×15' in linea:
                    n = 225
                elif '20×20' in linea:
                    n = 400
                else:
                    continue

                # Extraer capacidad (número antes de "patrones")
                partes = linea.split(':')[1].strip().split()
                cap = int(partes[0])

                neuronas.append(n)
                capacidad.append(cap)

        return neuronas, capacidad

    except FileNotFoundError:
        print(" Error: No se encontró 'resultados_experimento.txt'")
        print("   Ejecuta primero: python experimento_capacidad.py")
        return None, None
    except Exception as e:
        print(f" Error al leer resultados: {e}")
        return None, None

def graficar_capacidad():
    """
    Genera gráfica de Capacidad vs Neuronas.
    Compara teoría (0.15N) con resultados prácticos.
    """

    # Leer datos del experimento
    neuronas, capacidad_practica = leer_resultados_experimento()

    if neuronas is None:
        print("\n  Usando datos de ejemplo...")
        neuronas = [25, 100, 225, 400]
        capacidad_practica = [2, 4, 7, 10]  # Datos de ejemplo

    capacidad_teorica = [int(0.15 * n) for n in neuronas]

    # Crear la gráfica
    plt.figure(figsize=(10, 6))

    # Línea teórica
    plt.plot(neuronas, capacidad_teorica, 'b--',
             label='Capacidad Teórica (0.15N)', linewidth=2)

    # Línea práctica
    plt.plot(neuronas, capacidad_practica, 'r-o',
             label='Capacidad Práctica (Experimental)', linewidth=2, markersize=8)

    # Área de diferencia
    plt.fill_between(neuronas, capacidad_teorica, capacidad_practica,
                     alpha=0.2, color='gray',
                     label='Diferencia')

    # Configuración
    plt.xlabel('Número de Neuronas (N)', fontsize=12)
    plt.ylabel('Número Máximo de Patrones', fontsize=12)
    plt.title('Capacidad de Red Hopfield:\nTeoría vs Práctica (Patrones con Estructura)',
              fontsize=14, fontweight='bold')
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3)

    # Anotaciones
    for i, (n, c) in enumerate(zip(neuronas, capacidad_practica)):
        plt.annotate(f'{c} patrones',
                    xy=(n, c), xytext=(n, c+2),
                    ha='center', fontsize=9)

    plt.tight_layout()
    plt.savefig('capacidad_hopfield.png', dpi=300)
    print("Gráfica guardada en 'capacidad_hopfield.png'")
    plt.show()

def graficar_comparacion():
    """
    Gráfica de barras comparando capacidad por tamaño.
    """

    tamaños = ['5×5\n(25N)', '10×10\n(100N)', '15×15\n(225N)', '20×20\n(400N)']
    practica = [2, 4, 8, 12]  # Ajusta con tus resultados
    teorica = [3, 15, 33, 60]

    x = range(len(tamaños))
    width = 0.35

    fig, ax = plt.subplots(figsize=(10, 6))

    bars1 = ax.bar([i - width/2 for i in x], teorica, width,
                   label='Teórica (0.15N)', color='skyblue')
    bars2 = ax.bar([i + width/2 for i in x], practica, width,
                   label='Práctica', color='salmon')

    ax.set_xlabel('Tamaño de Matriz (Neuronas)', fontsize=12)
    ax.set_ylabel('Número de Patrones', fontsize=12)
    ax.set_title('Comparación: Capacidad Teórica vs Práctica',
                fontsize=14, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(tamaños)
    ax.legend()
    ax.grid(True, axis='y', alpha=0.3)

    # Añadir valores sobre las barras
    for bars in [bars1, bars2]:
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{int(height)}',
                   ha='center', va='bottom', fontsize=10)

    plt.tight_layout()
    plt.savefig('comparacion_hopfield.png', dpi=300)
    print(" Gráfica guardada en 'comparacion_hopfield.png'")
    plt.show()

def main():
    print("\n GRAFICADOR DE RESULTADOS - Red Hopfield")
    print("="*60)
    print("\n IMPORTANTE: Actualiza los datos en este archivo")
    print("   con tus resultados reales del experimento.\n")

    print("Generando gráficas...\n")

    try:
        graficar_capacidad()
        graficar_comparacion()
        print("\n ¡Gráficas generadas exitosamente!")
    except Exception as e:
        print(f"\n Error: {e}")

if __name__ == "__main__":
    main()
