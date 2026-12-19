# Práctico Experimental: Agenda Telefónica

**Universidad:** Universidad Estatal Amazónica (UEA)  
**Carrera:** Tecnologías de la Información  
**Asignatura:** Estructura de Datos  
**Estudiante:** Hugo Castillo Calva  
**Modalidad:** Trabajo individual  

## 1. Descripción del proyecto

Este proyecto consiste en desarrollar una agenda telefónica utilizando Python. La aplicación permite registrar, visualizar, consultar y organizar contactos personales mediante una interfaz gráfica.

La información se almacena en un archivo JSON, lo que permite conservar los contactos aunque se cierre la aplicación.

## 2. Objetivo

Aplicar los conocimientos de estructuras de datos, programación orientada a objetos y tipos de datos mediante el desarrollo de una agenda telefónica que facilite el registro y consulta de información.

## 3. Tecnologías utilizadas

- Python.
- Tkinter para la interfaz gráfica.
- JSON para almacenar los contactos.
- Visual Studio Code como entorno de desarrollo.
- Git y GitHub para el control de versiones y publicación del proyecto.

## 4. Funcionalidades

- Registrar nuevos contactos.
- Visualizar los contactos registrados.
- Consultar contactos.
- Organizar contactos por categorías: Familia, Trabajo y Otros.
- Identificar contactos favoritos y no favoritos.
- Generar un reporte de contactos.
- Validar los datos ingresados.
- Guardar y recuperar información mediante JSON.
- Limpiar los campos del formulario.
- Salir de la aplicación.

## 5. Estructura del proyecto

```text
practico_agenda_telefonica/
│
├── datos/
│   └── contactos.json
│
├── modelos/
│   ├── __init__.py
│   └── contacto.py
│
├── servicios/
│   ├── __init__.py
│   └── agenda.py
│
├── ui/
│   ├── __init__.py
│   └── ventana.py
│
├── main.py
└── README.md
```

## 6. Requisitos para ejecutar

- Tener Python instalado.
- Contar con Visual Studio Code o una terminal.
- Disponer de Tkinter, incluido normalmente en las instalaciones de Python para Windows.

## 7. Ejecución del programa

1. Descargar o clonar el repositorio.
2. Abrir la carpeta del proyecto en Visual Studio Code.
3. Abrir una terminal.
4. Ejecutar el siguiente comando:

```bash
python main.py
```

## 8. Almacenamiento de información

Los contactos se guardan en el archivo `datos/contactos.json`. La aplicación carga los registros al iniciar y actualiza el archivo cuando se registra un nuevo contacto.

## 9. Conclusión

El desarrollo de esta agenda telefónica permitió aplicar estructuras de datos y programación orientada a objetos en una situación práctica. Además, se implementó el almacenamiento en JSON y una interfaz gráfica que facilita el manejo de la información.