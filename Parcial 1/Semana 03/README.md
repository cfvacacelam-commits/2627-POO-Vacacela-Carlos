# Tarea Semana 3: Programación Tradicional y POO

**Estudiante:** Carlos Vacacela

## Descripción

Este proyecto resuelve el registro y la presentación de los datos de una mascota (nombre, especie y edad) mediante dos enfoques:

- `programacion_tradicional/tradicional.py`: utiliza variables y funciones para solicitar y mostrar la información de una mascota.
- `programacion_poo/mascota.py` y `programacion_poo/main.py`: define la clase `Mascota`, sus atributos y métodos, y crea dos objetos para presentar su información y un sonido.

## Ejecución

Desde esta carpeta, ejecute cada programa con Python:

```text
python programacion_tradicional/tradicional.py
python programacion_poo/main.py
```

Ambos programas solicitan los datos por teclado. La edad debe ingresarse como un número entero no negativo.

## Reflexión

En la Programación Tradicional, la información se maneja mediante variables y se procesa con funciones. Este enfoque resulta directo para una tarea pequeña, aunque al registrar varias mascotas se deben pasar y organizar los datos por separado.

En la Programación Orientada a Objetos, la clase `Mascota` agrupa los datos (atributos) y las acciones (métodos) que corresponden a cada mascota. Cada objeto mantiene su propia información, lo que facilita trabajar con varias mascotas y extender el programa. La solución tradicional separa los datos de las funciones que los usan, mientras que la POO los organiza en una misma abstracción.
