from mascota import Mascota


def solicitar_mascota(numero):
    """Solicita los datos necesarios para crear una mascota."""
    print(f"\nRegistro de la mascota {numero}")
    nombre = input("Ingrese el nombre: ")
    especie = input("Ingrese la especie: ")

    while True:
        try:
            edad = int(input("Ingrese la edad en años: "))
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            return Mascota(nombre, especie, edad)
        except ValueError:
            print("Ingrese una edad válida usando números enteros.")


# Se crean dos objetos independientes de la clase Mascota.
mascota_uno = solicitar_mascota(1)
mascota_dos = solicitar_mascota(2)

# Cada objeto utiliza sus métodos para mostrar información y hacer un sonido.
for mascota in (mascota_uno, mascota_dos):
    print("\n--- Información de la mascota ---")
    mascota.mostrar_informacion()
    mascota.hacer_sonido()
