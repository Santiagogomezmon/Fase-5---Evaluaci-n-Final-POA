# Problema 5 - Control de Horas Semanales por Recurso
# Función para calcular horas y clasificar jornada

def analizar_recurso(nombre, horas_por_dia, umbral=40):

    total_horas = sum(horas_por_dia)

    if total_horas > umbral:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total_horas, clasificacion


# Programa principal
UMBRAL_HORAS = 40
cantidad = int(input("Ingrese la cantidad de recursos: "))

print("\n")

print("=" * 60)
print("     REPORTE DE HORAS SEMANALES")
print("=" * 60)

for i in range(cantidad):

    print(f"\nRecurso #{i + 1}")

    nombre = input("Ingrese el nombre del recurso: ")

    lunes = int(input("Horas trabajadas el lunes: "))
    martes = int(input("Horas trabajadas el martes: "))
    miercoles = int(input("Horas trabajadas el miércoles: "))
    jueves = int(input("Horas trabajadas el jueves: "))
    viernes = int(input("Horas trabajadas el viernes: "))

    horas = [lunes, martes, miercoles, jueves, viernes]

    total, clasificacion = analizar_recurso(
        nombre,
        horas,
        UMBRAL_HORAS
    )

    print("\nResultado")
    print("-" * 40)
    print("Nombre:", nombre)
    print("Total de horas:", total)
    print("Clasificación:", clasificacion)

print("\n" + "=" * 60)
print(f"Umbral de horas estándar: {UMBRAL_HORAS} horas semanales")
print("=" * 60)