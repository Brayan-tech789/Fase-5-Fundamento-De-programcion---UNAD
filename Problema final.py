# Fase 5 - Evaluación Final POA
# Problema 5: Horas trabajadas por semana

# Matriz: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
matriz_horas = [
    ["Ana",    8, 8, 8, 8, 8],
    ["Carlos", 9, 10, 9, 8, 9],
    ["Marta",  7, 8, 6, 8, 7],
    ["Luis",   10, 9, 10, 9, 8]
]

UMBRAL_HORAS = 40


def calcular_total_y_clasificar(horas_dias):
    """Recibe la lista de horas de lunes a viernes.
    Retorna el total semanal y la clasificación de la jornada."""
    total = 0
    for horas in horas_dias:
        total = total + horas

    if total > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


def mostrar_informe(matriz):
    print("=" * 55)
    print("INFORME DE HORAS SEMANALES")
    print("=" * 55)
    print(f"{'Recurso':<12}{'Total horas':<15}{'Clasificación'}")
    print("-" * 55)

    for fila in matriz:
        nombre = fila[0]
        horas_dias = fila[1:]
        total, clasificacion = calcular_total_y_clasificar(horas_dias)
        print(f"{nombre:<12}{total:<15}{clasificacion}")


mostrar_informe(matriz_horas)

