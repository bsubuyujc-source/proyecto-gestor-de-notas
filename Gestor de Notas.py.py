
cursos = [] 
historial = []  
cola_revision = []  

def registrar_curso():
    """Permite registrar un nuevo curso con su nota"""
    nombre = input("Ingrese el nombre del curso: ").strip()
    if not nombre:
        print("El nombre del curso no puede estar vacío.")
        return
    try:
        nota = float(input("Ingrese la nota obtenida (0-100): "))
        if 0 <= nota <= 100:
            cursos.append({"nombre": nombre.title(), "nota": nota})
            print("Curso registrado con éxito.")
        else:
            print("La nota debe estar entre 0 y 100.")
    except ValueError:
        print("Ingrese un valor numérico válido.")

def mostrar_cursos():
    """Muestra todos los cursos registrados"""
    if not cursos:
        print("No hay cursos registrados.")
        return

    print("\nCursos registrados:")
    for i, curso in enumerate(cursos, 1):
        print(f"{i}. {curso['nombre']} - Nota: {curso['nota']}")
    print()

def calcular_promedio():
    """Calcula el promedio general de las notas"""
    if not cursos:
        print("No hay cursos registrados.")
        return

    promedio = sum(c["nota"] for c in cursos) / len(cursos)
    print(f"Promedio general: {promedio:.2f}")

def contar_aprobados_reprobados():
    """Cuenta cuántos cursos están aprobados y reprobados"""
    aprobados = sum(1 for c in cursos if c["nota"] >= 60)
    reprobados = len(cursos) - aprobados
    print(f"Cursos aprobados: {aprobados}")
    print(f"Cursos reprobados: {reprobados}")

def buscar_curso_lineal():
    """Búsqueda lineal por nombre"""
    nombre = input("Ingrese el nombre del curso a buscar: ").strip().lower()
    for curso in cursos:
        if nombre in curso["nombre"].lower():
            print(f"Curso encontrado: {curso['nombre']} - Nota: {curso['nota']}")
            return
    print("Curso no encontrado.")

def actualizar_nota():
    """Permite actualizar la nota de un curso"""
    nombre = input("Ingrese el nombre del curso a actualizar: ").strip().lower()
    for curso in cursos:
        if curso["nombre"].lower() == nombre:
            try:
                nueva_nota = float(input("Ingrese la nueva nota (0-100): "))
                if 0 <= nueva_nota <= 100:
                    historial.append(
                        f"Se actualizó: {curso['nombre']} - Nota anterior: {curso['nota']} → Nueva nota: {nueva_nota}"
                    )
                    curso["nota"] = nueva_nota
                    print("Nota actualizada correctamente.")
                    return
                else:
                    print("La nota debe estar entre 0 y 100.")
                    return
            except ValueError:
                print("Ingrese un valor numérico válido.")
                return
    print("Curso no encontrado.")

def eliminar_curso():
    """Elimina un curso con confirmación"""
    nombre = input("Ingrese el curso a eliminar: ").strip().lower()
    for curso in cursos:
        if curso["nombre"].lower() == nombre:
            confirmar = input("¿Está seguro que desea eliminarlo? (s/n): ").lower()
            if confirmar == "s":
                historial.append(f"Se eliminó: {curso['nombre']} - Nota: {curso['nota']}")
                cursos.remove(curso)
                print("Curso eliminado correctamente.")
            else:
                print("Operación cancelada.")
            return
    print("Curso no encontrado.")

def ordenar_por_nota():
    """Ordena los cursos por nota (burbuja, descendente)"""
    n = len(cursos)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if cursos[j]["nota"] < cursos[j + 1]["nota"]:
                cursos[j], cursos[j + 1] = cursos[j + 1], cursos[j]
    print("Cursos ordenados por nota (de mayor a menor).")
    mostrar_cursos()

def ordenar_por_nombre():
    """Ordena los cursos alfabéticamente (inserción)"""
    for i in range(1, len(cursos)):
        clave = cursos[i]
        j = i - 1
        while j >= 0 and cursos[j]["nombre"].lower() > clave["nombre"].lower():
            cursos[j + 1] = cursos[j]
            j -= 1
        cursos[j + 1] = clave
    print("Cursos ordenados alfabéticamente.")
    mostrar_cursos()

def busqueda_binaria():
    """Búsqueda binaria por nombre (requiere lista ordenada por nombre)"""
    if not cursos:
        print("No hay cursos registrados.")
        return

    nombre = input("Ingrese el nombre del curso a buscar: ").strip().title()
    izquierda, derecha = 0, len(cursos) - 1

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if cursos[medio]["nombre"] == nombre:
            print(f"Curso encontrado: {cursos[medio]['nombre']} - Nota: {cursos[medio]['nota']}")
            return
        elif cursos[medio]["nombre"] < nombre:
            izquierda = medio + 1
        else:
            derecha = medio - 1

    print("Curso no encontrado. Asegúrese de haber ordenado por nombre antes.")

def simular_cola_revision():
    """Simula una cola de revisión de cursos"""
    print("Ingrese cursos para revisión (escriba 'fin' para terminar):")
    while True:
        curso = input("> ").strip()
        if curso.lower() == "fin":
            break
        cola_revision.append(curso.title())

    print("\nProcesando solicitudes:")
    while cola_revision:
        actual = cola_revision.pop(0)
        print(f"Revisando: {actual}")
    print("Todas las solicitudes fueron procesadas.")

def mostrar_historial():
    """Muestra los últimos cambios (pila)"""
    if not historial:
        print("No hay cambios registrados.")
        return
    print("Historial de cambios recientes:")
    for i, cambio in enumerate(reversed(historial), 1):
        print(f"{i}. {cambio}")

# MENÚ PRINCIPAL
def menu():
    while True:
        print("\n====== GESTOR DE NOTAS ACADÉMICAS ======")
        print("1. Registrar nuevo curso")
        print("2. Mostrar todos los cursos y notas")
        print("3. Calcular promedio general")
        print("4. Contar cursos aprobados y reprobados")
        print("5. Buscar curso por nombre (búsqueda lineal)")
        print("6. Actualizar nota de un curso")
        print("7. Eliminar un curso")
        print("8. Ordenar cursos por nota (burbuja)")
        print("9. Ordenar cursos por nombre (inserción)")
        print("10. Buscar curso por nombre (búsqueda binaria)")
        print("11. Simular cola de solicitudes de revisión")
        print("12. Mostrar historial de cambios (pila)")
        print("13. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_curso()
        elif opcion == "2":
            mostrar_cursos()
        elif opcion == "3":
            calcular_promedio()
        elif opcion == "4":
            contar_aprobados_reprobados()
        elif opcion == "5":
            buscar_curso_lineal()
        elif opcion == "6":
            actualizar_nota()
        elif opcion == "7":
            eliminar_curso()
        elif opcion == "8":
            ordenar_por_nota()
        elif opcion == "9":
            ordenar_por_nombre()
        elif opcion == "10":
            busqueda_binaria()
        elif opcion == "11":
            simular_cola_revision()
        elif opcion == "12":
            mostrar_historial()
        elif opcion == "13":
            print("Gracias por usar el Gestor de Notas Académicas. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida, intente de nuevo.")

if __name__ == "__main__":
    menu()
