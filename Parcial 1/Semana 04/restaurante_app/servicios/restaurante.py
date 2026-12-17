class Restaurante:
    """Administra los productos y clientes registrados."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    def mostrar_productos(self):
        print(f"\nProductos disponibles en {self.nombre}:")
        if not self.productos:
            print("No hay productos registrados.")
            return

        for producto in self.productos:
            print(f"- {producto}")

    def mostrar_clientes(self):
        print(f"\nClientes registrados en {self.nombre}:")
        if not self.clientes:
            print("No hay clientes registrados.")
            return

        for cliente in self.clientes:
            print(f"- {cliente}")
