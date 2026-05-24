# ==============================================================================
# UNAD - ECBTI - INGENIERÍA DE SISTEMAS
# CURSO: FUNDAMENTOS DE PROGRAMACIÓN (213022)
# FASE 5 - EVALUACIÓN FINAL POA
# PROBLEMA 4: AUDITORÍA DE VIDEOTECA DIGITAL (SISTEMA COMPLETO CON MENÚ)
# ESTUDIANTE: Miguel Antonio Castro Camacho
# ==============================================================================

def mostrar_videoteca(matriz_peliculas):
    """
    MÓDULO (FUNCIÓN): Encargado de imprimir la matriz completa de datos 
    de forma organizada en formato de tabla limpia por consola.
    """
    print("\n==============================================================================")
    print(f"{'N°':<4} | {'TÍTULO':<35} | {'AÑO':<5} | {'CALIF.':<6} | {'GÉNERO'}")
    print("------------------------------------------------------------------------------")
    for i, pelicula in enumerate(matriz_peliculas, start=1):
        titulo = pelicula[0]
        if len(titulo) > 35:
            titulo_formateado = titulo[:32] + "..."
        else:
            titulo_formateado = titulo
            
        print(f"{i:<4} | {titulo_formateado:<35} | {pelicula[1]:<5} | {pelicula[2]:<6} | {pelicula[3]}")
    print("==============================================================================\n")


def procesar_y_verificar_auditoria(matriz_peliculas, umbral_calificacion, anio_limite):
    """
    MÓDULO (FUNCIÓN): Evalúa los criterios, muestra VISUALMENTE cuáles títulos 
    cumplieron las condiciones y retorna el conteo final.
    """
    conteo = 0
    titulos_filtrados = []  # Lista temporal para guardar los que sí cumplen
    
    for pelicula in matriz_peliculas:
        anio = pelicula[1]          
        calificacion = pelicula[2]  
        
        # LÓGICA DE NEGOCIO (Ambas condiciones obligatorias - Conjunción)
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            conteo += 1  
            titulos_filtrados.append(pelicula)  # Guardamos la película aprobada
            
    # Muestra visual de las coincidencias encontradas
    print("\n==============================================================================")
    print("        VERIFICACIÓN VISUAL: MATERIAL QUE CUMPLE LOS CRITERIOS                ")
    print("==============================================================================")
    if len(titulos_filtrados) == 0:
        print(" [!] Ningún título de la videoteca cumple con los criterios ingresados.")
    else:
        print(f"{'N°':<4} | {'TÍTULO':<35} | {'AÑO':<5} | {'CALIF.':<6} | {'GÉNERO'}")
        print("------------------------------------------------------------------------------")
        for i, pelicula in enumerate(titulos_filtrados, start=1):
            titulo = pelicula[0]
            if len(titulo) > 35:
                titulo_formateado = titulo[:32] + "..."
            else:
                titulo_formateado = titulo
            print(f"{i:<4} | {titulo_formateado:<35} | {pelicula[1]:<5} | {pelicula[2]:<6} | {pelicula[3]}")
            
    print("==============================================================================\n")
    return conteo


def main():
    """
    Función principal encargada de coordinar los datos iniciales,
    gestionar el menú interactivo, capturar datos y permitir el cierre del programa.
    """
    # Matriz con los datos audiovisuales ordenados (8 títulos fijados en código)
    videoteca = [
        ["Batman: El caballero de la noche", 2008, 9.0, "Acción/Crimen"],
        ["Duna: Parte Dos", 2024, 8.8, "Ciencia Ficción"],
        ["Stars Wars: Episodio V - El imperio contraataca", 1980, 8.7, "Sci-Fi/Aventura"],
        ["Gladiador", 2000, 8.5, "Acción/Drama"],
        ["Titanic", 1997, 7.9, "Romance/Drama"],
        ["Oppenheimer", 2023, 8.5, "Drama/Biografía"],
        ["La red Social", 2010, 7.8, "Biografía/Drama"],
        ["Avatar", 2009, 7.9, "Acción/Sci-Fi"]
    ]
    
    # CICLO PRINCIPAL DEL PROGRAMA (Mantiene el sistema activo hasta que se decida salir)
    ejecutando = True
    while ejecutando:
        print("======================================================================")
        print("                 SISTEMA DE AUDITORÍA - VIDEOTECA                     ")
        print("======================================================================")
        print(" 1. Realizar Auditoría de Material Audiovisual")
        print(" 2. Salir y Cerrar Programa")
        print("======================================================================")
        
        opcion_menu = input("Seleccione una opción (1-2): ").strip()
        
        if opcion_menu == '1':
            # Submenú opcional para ver el catálogo completo
            while True:
                opcion_visualizar = input("\n¿Desea visualizar la información completa de la videoteca? (S/N): ").strip().upper()
                if opcion_visualizar == 'S':
                    mostrar_videoteca(videoteca)
                    break
                elif opcion_visualizar == 'N':
                    print("\nContinuando con la auditoría sin mostrar el catálogo completo...\n")
                    break
                else:
                    print("Error: Opción inválida. Ingrese 'S' o 'N'.")

            # Captura interactiva y validada de criterios por teclado
            print("Por favor, ingrese los criterios de evaluación para la auditoría:\n")
            
            while True:
                try:
                    calificacion_minima = float(input("1. Ingrese el umbral de Calificación mínima (1.0 - 10.0): "))
                    if 1.0 <= calificacion_minima <= 10.0:
                        break
                    else:
                        print("Error: La calificación debe estar entre 1.0 y 10.0.\n")
                except ValueError:
                    print("Error: Entrada inválida. Ingrese un número decimal.\n")
                    
            while True:
                try:
                    anio_corte = int(input("2. Ingrese el año límite de lanzamiento: "))
                    if anio_corte > 0:
                        break
                    else:
                        print("Error: El año debe ser un número positivo.\n")
                except ValueError:
                    print("Error: Entrada inválida. Ingrese un número entero.\n")
                    
            print("\n----------------------------------------------------------------------")
            print(f"-> Criterios Aplicados: Calificación >= {calificacion_minima} y Año >= {anio_corte}")
            print("----------------------------------------------------------------------")
            
            # Invocación de la función modular de procesamiento y filtrado
            total_titulos_validos = procesar_y_verificar_auditoria(
                videoteca, 
                calificacion_minima, 
                anio_corte
            )
            
            # Despliegue cuantitativo del resultado actual
            print(f" RESULTADO FINAL DE LA BÚSQUEDA:")
            print(f" Se encontraron {total_titulos_validos} títulos populares y recientes en la matriz.")
            print("======================================================================\n")
            
            # Pausa estética para que el usuario lea el resultado antes de volver al menú
            input("Presione ENTER para regresar al menú principal...")
            print("\n" * 2) # Limpia un poco el espacio visual de la consola

        elif opcion_menu == '2':
            # CIERRE FORMAL DEL PROGRAMA
            print("\n======================================================================")
            print("   Finalizando el sistema de auditoría... ¡Gracias por usar el software!")
            print("======================================================================")
            ejecutando = False # Rompe la condición del ciclo principal
            
        else:
            print("\n[!] Error: Opción de menú inválida. Por favor, digite 1 o 2.\n")


if __name__ == "__main__":
    main()