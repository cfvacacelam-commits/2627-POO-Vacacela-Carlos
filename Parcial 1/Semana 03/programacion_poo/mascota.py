class Mascota:
    """Representa una mascota con sus datos y comportamientos."""

    def __init__(self, nombre, especie, edad):
        # Los atributos guardan la información propia de cada mascota.
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los datos de esta mascota."""
        unidad_edad = "año" if self.edad == 1 else "años"
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} {unidad_edad}")

    def hacer_sonido(self):
        """Representa el comportamiento de emitir un sonido."""
        print(f"{self.nombre}, la mascota, hace un sonido.")
