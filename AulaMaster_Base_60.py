# ==============================================================================
# FPY1101 - PLANTILLA BASE (60% RESUELTO): SISTEMA ACADÉMICO "AULAMASTER"
# Instrucciones: Completa las secciones marcadas con # TODO (40% restante)
# respetando las reglas del enunciado y sin utilizar variables globales.
# ==============================================================================

# ---------- 1. FUNCIONES DE VALIDACIÓN (RESUELTAS - IE 4.1) ----------
# Regla: Reciben un único parámetro, retornan True/False y NO imprimen mensajes.


def validar_texto_no_vacio(texto):
    """Valida que un texto (código, nombre, semestre) no esté vacío ni tenga solo espacios."""
    return len(texto.strip()) > 0


def validar_promedio(promedio_str):
    """Valida que el promedio ingresado sea un número decimal entre 1.0 y 7.0."""
    try:
        promedio = float(promedio_str)
        return 1.0 <= promedio <= 7.0
    except ValueError:
        return False


def validar_cantidad_evaluaciones(cantidad_str):
    """Valida que la cantidad de evaluaciones sea un número entero mayor que cero."""
    try:
        cantidad = int(cantidad_str)
        return cantidad > 0
    except ValueError:
        return False


# ---------- 2. FUNCIONES DE BÚSQUEDA Y OPERACIONES (BASE + TODO) ----------


def buscar_codigo(codigo, diccionario):
    """Recorre el diccionario y retorna True si el código existe (case-insensitive)."""
    codigo_norm = codigo.strip().upper()
    for clave in diccionario:
        if clave.upper() == codigo_norm:
            return True
    return False


def obtener_clave_real(codigo, diccionario):
    """Retorna la clave exacta almacenada en el diccionario o None si no existe."""
    codigo_norm = codigo.strip().upper()
    for clave in diccionario:
        if clave.upper() == codigo_norm:
            return clave
    return None


def evaluaciones_semestre(semestre, asignaturas, evaluaciones):
    """Calcula y muestra el total de evaluaciones realizadas en un semestre dado."""
    semestre_buscado = semestre.strip().lower()
    total_evaluaciones = 0

    for clave, datos in asignaturas.items():
        if datos[1].lower() == semestre_buscado:
            total_evaluaciones += evaluaciones[clave][1]
    print(f"la cantidad total de evaluaciones es: {total_evaluaciones}")


def busqueda_promedio(p_min, p_max, asignaturas, evaluaciones):
    """Muestra ordenadas alfabéticamente las asignaturas (Nombre--Código) en rango con >= 1 evaluación."""
    encontradas = []
    for clave, datos in evaluaciones.items():
        promedio = datos[0]
        cant_eval = datos[1]

        if p_min <= promedio <= p_max and cant_eval >= 1:
            encontradas.append(f"{asignaturas[clave][0]}--{clave}")

    if len(encontradas) > 0:
        encontradas.sort()
        for item in encontradas:
            print(item)
    else:
        print("no existen asignaturas en ese rango de promedio.")


def actualizar_promedio(codigo, nuevo_promedio, evaluaciones):
    """Actualiza el promedio de una asignatura si el código existe en evaluaciones."""
    if buscar_codigo(codigo, evaluaciones):
        clave_real = obtener_clave_real(codigo, evaluaciones)
        evaluaciones[clave_real][0] = nuevo_promedio
        return True
    return False


def agregar_asignatura(
    codigo, nombre, semestre, promedio, cantidad, asignaturas, evaluaciones
):
    """Agrega una nueva asignatura en ambos diccionarios si el código no existe."""
    if buscar_codigo(codigo, asignaturas):
        return False
    codigo_limpio = codigo.strip().upper()
    asignaturas[codigo_limpio] = [nombre.strip(), semestre.strip()]
    evaluaciones[codigo_limpio] = [promedio, cantidad]
    return True


def eliminar_asignatura(codigo, asignaturas, evaluaciones):
    """Elimina una asignatura de ambos diccionarios si el código existe."""
    if buscar_codigo(codigo, asignaturas):
        clave_real = obtener_clave_real(codigo, asignaturas)
        del asignaturas[clave_real]
        del evaluaciones[clave_real]
        return True
    return False


# ---------- 3. INTERFAZ Y CONTROL DE FLUJO (RESUELTO - IE 2.4, 2.5) ----------


def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Cantidad de evaluaciones por semestre")
    print("2. Búsqueda de asignaturas por rango de promedio")
    print("3. Actualizar promedio")
    print("4. Agregar asignatura")
    print("5. Eliminar asignatura")
    print("6. Salir")
    print("===================================")


def leer_opcion():
    """Solicita y valida que la opción ingresada sea un entero entre 1 y 6."""
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            print("Debe seleccionar una opción válida.")
        except ValueError:
            print("Debe seleccionar una opción válida.")


# ---------- 4. PROGRAMA PRINCIPAL (BASE + TODO - IE 4.2) ----------


def main():
    # Diccionarios iniciales creados en el programa principal (cero variables globales)
    asignaturas = {
        "MAT101": ["Matemática I", "Primer Semestre"],
        "INF102": ["Programación", "Primer Semestre"],
        "QUI201": ["Química", "Segundo Semestre"],
        "ADM205": ["Marketing", "Segundo Semestre"],
        "CON110": ["Contabilidad", "Primer Semestre"],
    }

    evaluaciones = {
        "MAT101": [5.4, 4],
        "INF102": [6.1, 5],
        "QUI201": [4.9, 3],
        "ADM205": [4.8, 3],
        "CON110": [5.9, 2],
    }

    opcion = 0
    while opcion != 6:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            semestre = input("Ingrese semestre a consultar: ")
            evaluaciones_semestre(semestre, asignaturas, evaluaciones)

        elif opcion == 2:
            while True:
                try:
                    p_min = float(input("Ingrese promedio mínimo: "))
                    p_max = float(input("Ingrese promedio máximo: "))
                    if p_min < 1.0 or p_max > 7.0 or p_min > p_max:
                        print(
                            "Error: Los promedios deben estar entre 1.0 y 7.0 y p_min <= p_max."
                        )
                    else:
                        break
                except ValueError:
                    print("Debe ingresar valores numéricos.")
            busqueda_promedio(p_min, p_max, asignaturas, evaluaciones)

        elif opcion == 3:
            continuar = "s"
            while continuar == "s":
                cod = input("Ingrese código de la asignatura: ")
                while True:
                    prom_in = input("Ingrese nuevo promedio: ")
                    if validar_promedio(prom_in):
                        nuevo_prom = float(prom_in)
                        break
                    print(
                        "Error: El promedio debe ser un número decimal entre 1.0 y 7.0."
                    )

                if actualizar_promedio(cod, nuevo_prom, evaluaciones):
                    print("Promedio actualizado")
                else:
                    print("El código no existe")

                while True:
                    resp = (
                        input("¿Desea actualizar otro promedio (s/n)?: ")
                        .strip()
                        .lower()
                    )
                    if resp in ("s", "n"):
                        continuar = resp
                        break
                    print("Debe ingresar 's' o 'n'.")

        elif opcion == 4:
            codigo = input("ingrese codigo de la asignatura: ")
            nombre = input("ingrese nombre de la asignatura: ")
            semestre = input("ingrese semestre: ")
            promedio = input("ingrese promedio: ")
            cant_evaluaciones = input("ingrese cantidad de evaluaciones: ")

            if not validar_texto_no_vacio(codigo) or buscar_codigo(codigo, asignaturas):
                print(
                    "Error, el codigo no puede contener espacios vacios ni existir previamente"
                )
            elif not validar_texto_no_vacio(nombre):
                print("Error: el nombre no puede esta vacio")
            elif not validar_texto_no_vacio(semestre):
                print("Error: el semestre no puede estar vacio")
            elif not validar_promedio(promedio):
                print("Error: el promedio debe ser un numero entre 1.0 y 7.0")
            elif not validar_cantidad_evaluaciones(cant_evaluaciones):
                print(
                    "Error: la cantidad de evaluaciones debe ser un numero entero mayor que cero"
                )
            else:
                prom_decimal = float(promedio)
                cant_eval_entero = int(cant_evaluaciones)

                if agregar_asignatura(
                    codigo,
                    nombre,
                    semestre,
                    prom_decimal,
                    cant_eval_entero,
                    asignaturas,
                    evaluaciones,
                ):
                    print("Asignatura Agregada")
                else:
                    print("El codigo ya existe")

        elif opcion == 5:
            cod = input("Ingrese código de la asignatura a eliminar: ")
            if eliminar_asignatura(cod, asignaturas, evaluaciones):
                print("Asignatura eliminada")
            else:
                print("El código no existe")

        elif opcion == 6:
            print("Programa finalizado.")


if __name__ == "__main__":
    main()
