# ============================================================
#  FlorExpress - Administración de catálogo de arreglos florales
#  Evaluación Final Transversal - Fundamentos de Programación
# ============================================================
#
#  Notas de diseño:
#  - Los diccionarios 'arreglos' y 'bodega' se crean en el programa
#    principal y se pasan como argumento a cada función que los
#    necesite. No se usan como variables globales.
#  - 'while' se usa cuando la condición de parada cambia durante la
#    ejecución (menús, reintentos, respuestas s/n).
#  - 'for' se usa cuando se recorre una colección completa (volumen
#    de iteraciones conocido de antemano).
# ============================================================


# ------------------------------------------------------------
#  LECTURA DE LA OPCIÓN DEL MENÚ
# ------------------------------------------------------------
def leer_opcion():
    """Solicita una opción, valida que sea un entero dentro del rango
    válido del menú (1 a 6) y la retorna. Usa excepciones para el caso
    en que el usuario no ingrese un entero."""
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")


# ------------------------------------------------------------
#  OPCIÓN 1 — UNIDADES POR TIPO DE ARREGLO
# ------------------------------------------------------------
def unidades_tipo(tipo, arreglos, bodega):
    """Recorre 'arreglos', acumula las unidades (segundo campo de
    'bodega') de todos los arreglos cuyo tipo coincida (sin distinguir
    mayúsculas/minúsculas). Muestra el total por pantalla. No retorna."""
    total = 0
    for codigo in arreglos:
        tipo_arreglo = arreglos[codigo][1]          # campo "tipo"
        if tipo_arreglo.lower() == tipo.lower():
            unidades = bodega[codigo][1]            # campo "unidades"
            total += unidades
    print("El total de unidades disponibles es:", total)


# ------------------------------------------------------------
#  OPCIÓN 2 — BÚSQUEDA DE ARREGLOS POR RANGO DE PRECIO
# ------------------------------------------------------------
def busqueda_precio(p_min, p_max, arreglos, bodega):
    """Construye una lista con los arreglos que tengan precio dentro del
    rango [p_min, p_max] y unidades distintas de cero. Cada elemento tiene
    el formato 'Nombre--Código'. Muestra los resultados ordenados
    alfabéticamente por nombre. No retorna."""
    encontrados = []
    for codigo in bodega:
        precio = bodega[codigo][0]                  # campo "precio"
        unidades = bodega[codigo][1]                # campo "unidades"
        if p_min <= precio <= p_max and unidades != 0:
            nombre = arreglos[codigo][0]            # campo "nombre"
            encontrados.append(nombre + "--" + codigo)

    encontrados.sort()  # orden alfabético por nombre (nombre va primero)

    if encontrados:
        print("Los arreglos encontrados son:", encontrados)
    else:
        print("No hay arreglos en ese rango de precios.")


# ------------------------------------------------------------
#  BÚSQUEDA DE CÓDIGO (reutilizada por opciones 3 y 5)
# ------------------------------------------------------------
def buscar_codigo(codigo, arreglos):
    """Recorre el diccionario y retorna True si el código existe
    (sin distinguir mayúsculas/minúsculas) o False si no existe."""
    for clave in arreglos:
        if clave.lower() == codigo.lower():
            return True
    return False


def obtener_clave_real(codigo, arreglos):
    """Devuelve la clave tal como está almacenada, comparando sin
    distinguir mayúsculas/minúsculas. Retorna None si no existe."""
    for clave in arreglos:
        if clave.lower() == codigo.lower():
            return clave
    return None


# ------------------------------------------------------------
#  OPCIÓN 3 — ACTUALIZAR PRECIO DE ARREGLO
# ------------------------------------------------------------
def actualizar_precio(codigo, nuevo_precio, arreglos, bodega):
    """Si el código existe, actualiza el precio en 'bodega' y retorna
    True. Si no existe, retorna False."""
    if buscar_codigo(codigo, arreglos):
        clave = obtener_clave_real(codigo, arreglos)
        bodega[clave][0] = nuevo_precio             # campo "precio"
        return True
    return False


# ------------------------------------------------------------
#  OPCIÓN 4 — FUNCIONES DE VALIDACIÓN INDEPENDIENTES
# ------------------------------------------------------------
def validar_codigo(codigo, arreglos):
    """No vacío ni solo espacios, y que no exista ya."""
    if codigo.strip() == "":
        return False
    if buscar_codigo(codigo, arreglos):
        return False
    return True


def validar_texto(valor):
    """Validación genérica para nombre, tipo, color_principal y
    temporada: no vacío ni solo espacios en blanco."""
    return valor.strip() != ""


def validar_tamano(tamano):
    """Debe ser exactamente 'S', 'M' o 'L'."""
    return tamano in ('S', 'M', 'L')


def validar_incluye_tarjeta(valor):
    """El usuario debe ingresar 's' o 'n'."""
    return valor in ('s', 'n')


def validar_precio(precio_texto):
    """Número entero mayor que cero."""
    try:
        precio = int(precio_texto)
        return precio > 0
    except ValueError:
        return False


def validar_unidades(unidades_texto):
    """Número entero mayor o igual a cero."""
    try:
        unidades = int(unidades_texto)
        return unidades >= 0
    except ValueError:
        return False


# ------------------------------------------------------------
#  OPCIÓN 4 — AGREGAR ARREGLO
# ------------------------------------------------------------
def agregar_arreglo(codigo, nombre, tipo, color_principal, tamano,
                    incluye_tarjeta, temporada, precio, unidades,
                    arreglos, bodega):
    """Agrega el registro en ambos diccionarios y retorna True.
    Si el código ya existía, retorna False."""
    if buscar_codigo(codigo, arreglos):
        return False
    arreglos[codigo] = [nombre, tipo, color_principal, tamano,
                        incluye_tarjeta, temporada]
    bodega[codigo] = [precio, unidades]
    return True


# ------------------------------------------------------------
#  OPCIÓN 5 — ELIMINAR ARREGLO
# ------------------------------------------------------------
def eliminar_arreglo(codigo, arreglos, bodega):
    """Si el código existe, elimina el registro en ambos diccionarios
    y retorna True. Si no existe, retorna False."""
    if buscar_codigo(codigo, arreglos):
        clave = obtener_clave_real(codigo, arreglos)
        del arreglos[clave]
        del bodega[clave]
        return True
    return False


# ------------------------------------------------------------
#  MENÚ
# ------------------------------------------------------------
def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por tipo de arreglo")
    print("2. Búsqueda de arreglos por rango de precio")
    print("3. Actualizar precio de arreglo")
    print("4. Agregar arreglo")
    print("5. Eliminar arreglo")
    print("6. Salir")
    print("=====================================")


# ------------------------------------------------------------
#  PROGRAMA PRINCIPAL
# ------------------------------------------------------------
def main():
    # Los dos diccionarios se crean aquí y se pasan como argumento.
    arreglos = {
        'FLO1': ['Ramo Primavera', 'ramo', 'rosado', 'M', True, 'primavera'],
        'FLO2': ['Caja Elegante', 'caja', 'blanco', 'L', True, 'todo año'],
        'FLO3': ['Ramo Solar', 'ramo', 'amarillo', 'S', False, 'verano'],
        'FLO4': ['Centro Mesa', 'centro', 'rojo', 'M', True, 'todo año'],
        'FLO5': ['Ramo Bosque', 'ramo', 'verde', 'L', False, 'otoño'],
        'FLO6': ['Caja Noche', 'caja', 'morado', 'M', True, 'invierno'],
    }

    bodega = {
        'FLO1': [15990, 8],
        'FLO2': [29990, 3],
        'FLO3': [9990, 12],
        'FLO4': [24990, 5],
        'FLO5': [19990, 0],
        'FLO6': [22990, 6],
    }

    continuar = True
    while continuar:
        mostrar_menu()
        opcion = leer_opcion()

        # ---------- Opción 1 ----------
        if opcion == 1:
            tipo = input("Ingrese tipo de arreglo a consultar: ")
            unidades_tipo(tipo, arreglos, bodega)

        # ---------- Opción 2 ----------
        elif opcion == 2:
            # La validación de enteros ocurre en el programa principal.
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    # Los valores deben ser >= 0 y p_min <= p_max
                    if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                        break
                    else:
                        print("Debe ingresar valores enteros")
                except ValueError:
                    print("Debe ingresar valores enteros")
            busqueda_precio(p_min, p_max, arreglos, bodega)

        # ---------- Opción 3 ----------
        elif opcion == 3:
            seguir = True
            while seguir:
                codigo = input("Ingrese código del arreglo: ")

                # nuevo_precio debe ser entero positivo
                while True:
                    precio_texto = input("Ingrese nuevo precio: ")
                    if validar_precio(precio_texto):
                        nuevo_precio = int(precio_texto)
                        break
                    else:
                        print("Debe ingresar un precio entero mayor que cero")

                if actualizar_precio(codigo, nuevo_precio, arreglos, bodega):
                    print("Precio actualizado")
                else:
                    print("El código no existe")

                respuesta = input("¿Desea actualizar otro precio (s/n)?: ")
                if respuesta.lower() != "s":
                    seguir = False

        # ---------- Opción 4 ----------
        elif opcion == 4:
            codigo = input("Ingrese código del arreglo: ")
            nombre = input("Ingrese nombre: ")
            tipo = input("Ingrese tipo: ")
            color_principal = input("Ingrese color principal: ")
            tamano = input("Ingrese tamaño (S/M/L): ")
            incluye_tarjeta_texto = input("¿Incluye tarjeta? (s/n): ")
            temporada = input("Ingrese temporada: ")
            precio_texto = input("Ingrese precio: ")
            unidades_texto = input("Ingrese unidades: ")

            # Se valida cada dato de forma independiente.
            if not validar_codigo(codigo, arreglos):
                print("El código no es válido o ya existe")
            elif not validar_texto(nombre):
                print("El nombre no es válido")
            elif not validar_texto(tipo):
                print("El tipo no es válido")
            elif not validar_texto(color_principal):
                print("El color principal no es válido")
            elif not validar_tamano(tamano):
                print("El tamaño debe ser 'S', 'M' o 'L'")
            elif not validar_incluye_tarjeta(incluye_tarjeta_texto):
                print("Debe indicar 's' o 'n' en incluye tarjeta")
            elif not validar_texto(temporada):
                print("La temporada no es válida")
            elif not validar_precio(precio_texto):
                print("El precio debe ser un entero mayor que cero")
            elif not validar_unidades(unidades_texto):
                print("Las unidades deben ser un entero mayor o igual a cero")
            else:
                # Todas las validaciones fueron correctas: se preparan
                # los valores finales y se agrega el arreglo.
                incluye_tarjeta = (incluye_tarjeta_texto == "s")
                precio = int(precio_texto)
                unidades = int(unidades_texto)
                if agregar_arreglo(codigo, nombre, tipo, color_principal,
                                   tamano, incluye_tarjeta, temporada,
                                   precio, unidades, arreglos, bodega):
                    print("Arreglo agregado")
                else:
                    print("El código ya existe")

        # ---------- Opción 5 ----------
        elif opcion == 5:
            codigo = input("Ingrese código del arreglo: ")
            if eliminar_arreglo(codigo, arreglos, bodega):
                print("Arreglo eliminado")
            else:
                print("El código no existe")

        # ---------- Opción 6 ----------
        elif opcion == 6:
            continuar = False
            print("Programa finalizado.")


# Punto de entrada
if __name__ == "__main__":
    main()
