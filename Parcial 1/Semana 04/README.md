# Tarea Semana 4: Organización modular de un proyecto Python

**Estudiante:** Carlos Vacacela

## Descripción

El proyecto representa un sistema básico de gestión de restaurante. Registra productos (platos, bebidas y postres) y clientes, y muestra la información organizada en consola. `Producto` y `Cliente` incluyen `__str__()` para presentar sus objetos como texto; `Restaurante` administra sus listas y muestra los registros.

## Estructura

```text
restaurante_app/
├── modelos/
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   └── restaurante.py
└── main.py
```

- `modelos/producto.py`: define la clase `Producto` y sus datos.
- `modelos/cliente.py`: define la clase `Cliente` y sus datos.
- `servicios/restaurante.py`: define la clase `Restaurante`, que agrega y muestra productos y clientes.
- `main.py`: importa las clases, crea los objetos, los registra y ejecuta los métodos de presentación.

## Ejecución

Desde esta carpeta, ejecute:

```text
python restaurante_app/main.py
```

## Reflexión

La modularización permite separar cada responsabilidad y ubicar las clases donde corresponde. Así, el modelo de productos y clientes no se mezcla con la lógica que administra el restaurante ni con el punto de entrada. Esta organización facilita leer, mantener y ampliar el programa.
