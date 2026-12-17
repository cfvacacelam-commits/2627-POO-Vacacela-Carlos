class Producto:
    """Representa un plato o una bebida disponible en el restaurante."""

    def __init__(self, nombre, categoria, precio):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def __str__(self):
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f}"
