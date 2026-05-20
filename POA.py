# ============================================
# Problema 5: Horas trabajadas por semana
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# ============================================

def calcular_total_semanal(horas):
    """
    Función que calcula la suma total de horas trabajadas en la semana.
    Recibe una lista con las horas de lunes a viernes.
    Retorna la suma total.
    """
    return sum(horas)


def clasificar_jornada(total_horas, umbral=40):
    """
    Función que clasifica la jornada según el total de horas.
    Si total > umbral -> "Sobretiempo"
    Sino -> "Horario Estándar"
    """
    if total_horas > umbral:
        return "Sobretiempo"
    else:
        return "Horario Estándar"


def main():
    # Matriz: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    # Cada fila representa un recurso
    matriz_recursos = [
        ["Ana", 8, 8, 8, 8, 8],      # Total: 40h
        ["Luis", 9, 9, 9, 9, 9],     # Total: 45h
        ["Carla", 7, 7, 7, 7, 7],    # Total: 35h
        ["Pedro", 10, 10, 8, 8, 10]  # Total: 46h
    ]
    
    # Umbral para considerar sobretiempo
    UMBRAL_SOBRETIEMPO = 40
    
    print("=" * 50)
    print("INFORME DE HORAS SEMANALES")
    print("=" * 50)
    print(f"{'Nombre':<12} {'Total Horas':<15} {'Clasificación'}")
    print("-" * 50)
    
    # Recorrer cada recurso en la matriz
    for recurso in matriz_recursos:
        nombre = recurso[0]
        horas_semana = recurso[1:6]  # Desde la posición 1 hasta la 5 (lunes a viernes)
        
        # Calcular total de horas usando la función
        total = calcular_total_semanal(horas_semana)
        
        # Clasificar la jornada usando la función
        clasificacion = clasificar_jornada(total, UMBRAL_SOBRETIEMPO)
        
        # Mostrar resultado
        print(f"{nombre:<12} {total:<15} {clasificacion}")
    
    print("=" * 50)


# Punto de entrada del programa
if __name__ == "__main__":
    main()