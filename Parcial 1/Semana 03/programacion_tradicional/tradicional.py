def registrar_mascota():
    """Solicita por teclado los datos de una mascota."""
    print("Registro de mascota")
    nombre = input("Ingrese el nombre: ")
    especie = input("Ingrese la especie: ")

    while True:
        try:
            edad = int(input("Ingrese la edad en años: "))
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Ingrese una edad válida usando números enteros.")

    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """Muestra organizadamente los datos registrados."""
    unidad_edad = "año" if edad == 1 else "años"
    print("\n--- Información de la mascota ---")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} {unidad_edad}")


# El programa tradicional organiza la solución mediante funciones y variables.
nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()
mostrar_informacion(nombre_mascota, especie_mascota, edad_mascota)
