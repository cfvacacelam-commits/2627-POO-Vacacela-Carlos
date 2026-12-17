from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


# Se crean el restaurante y algunos objetos para demostrar el sistema.
restaurante = Restaurante("Sabores de Casa")

producto_uno = Producto("Locro de papa", "Plato", 4.50)
producto_dos = Producto("Jugo de naranjilla", "Bebida", 1.75)
producto_tres = Producto("Torta de chocolate", "Postre", 2.80)

cliente_uno = Cliente("Carlos Vacacela", "0991234567")
cliente_dos = Cliente("Ana Pérez", "0987654321")

# El servicio administra los productos y clientes registrados.
restaurante.agregar_producto(producto_uno)
restaurante.agregar_producto(producto_dos)
restaurante.agregar_producto(producto_tres)
restaurante.registrar_cliente(cliente_uno)
restaurante.registrar_cliente(cliente_dos)

restaurante.mostrar_productos()
restaurante.mostrar_clientes()
