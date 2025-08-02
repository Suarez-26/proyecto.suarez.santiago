📚 Administrador de Colección
📄 Descripción
- Este es un programa de consola desarrollado en Python para administrar una colección multimedia que
- incluye libros, películas y música. Permite al usuario añadir, buscar, editar, eliminar, listar y guardar
- elementos de forma sencilla mediante una interfaz basada en menús

🎯 Objetivos del Proyecto
- Desarrollar una aplicación modular en Python con buenas prácticas.
- Implementar persistencia de datos usando archivos JSON.
- Facilitar la administración de una colección personal desde la terminal.

✨ Características
- Añadir elementos según su tipo (Libro, Película, Música).
- Buscar por título, autor/director/artista o género.
- Editar campos individuales de un elemento.
- Eliminar elementos por título o identificador único.
- Guardar y cargar la colección desde un archivo JSON.
- Visualización clara en consola mediante tablas.
- Organización modular del código para fácil mantenimiento.

🧱 Estructura del Proyecto
coleccion/
├── data/
│   └── coleccion.json — Archivo de almacenamiento persistente
├── models/
│   └── item.py — Definición de estructura o lógica de los elementos
├── services/
│   └── coleccion_service.py — Lógica para agregar, editar, buscar y eliminar
├── utils/
│   └── json_handler.py — Funciones para guardar y cargar archivos JSON
└── main.py — Programa principal con los menús e interacción con el usuario

🛠️ Tecnologías Utilizadas
- Lenguaje: Python 3
- Almacenamiento: Archivos JSON
- Librerías estándar: os, json
- Librería externa: tabulate (para mostrar los datos en tablas)
