import os
import sys 
from tabulate import tabulate
from services.coleccion_service import (
    agregar_elemento, listar_elementos, buscar_elemento,
    editar_elemento, eliminar_elemento, listar_por_categoria,
    guardar_coleccion, cargar_coleccion
)

def limpiar_pantalla():
    if sys.platform=="linux" or sys.platform=="darwin":
        os.system('clear')
    else:
        os.system('cls')


DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "coleccion.json")

def mostrar_menu_principal():
    print("""
===========================================
         Administrador de Colección
===========================================
1. Añadir un Nuevo Elemento
2. Ver Todos los Elementos
3. Buscar un Elemento
4. Editar un Elemento
5. Eliminar un Elemento
6. Ver Elementos por Categoría
7. Guardar y Cargar Colección
8. Salir
===========================================
Selecciona una opción valida : """)

def menu_añadir():
    limpiar_pantalla()
    while True:
        print("""
===========================================
          Añadir un Nuevo Elemento
===========================================
¿Qué tipo de elemento deseas añadir?
1. Libro
2. Película
3. Música
4. Regresar al Menú Principal
===========================================
Selecciona una opción valida : """, end='')
        op = input().strip()
        limpiar_pantalla()
        if op == '4':
            break
        tipos = {'1': 'Libro', '2': 'Película', '3': 'Música'}
        if op in tipos:
            agregar_elemento(tipos[op])
        else:
            print("Opción inválida, intenta de nuevo.")

def menu_listar():
    limpiar_pantalla()
    while True:
        print("""
===========================================
           Ver Todos los Elementos
===========================================
¿Qué categoría deseas ver?
1. Ver Todos los Libros
2. Ver Todas las Películas
3. Ver Toda la Música
4. Regresar al Menú Principal
===========================================
Selecciona una opción valida : """, end='')
        op = input().strip()
        categorias = {'1': 'Libro', '2': 'Película', '3': 'Música'}
        if op == '4':
            break
        elif op in categorias:
            listar_elementos(categorias[op])
        else:
            print("Opción inválida, intenta de nuevo.")

def menu_buscar():
    limpiar_pantalla()
    while True:
        print("""
===========================================
             Buscar un Elemento
===========================================
¿Cómo deseas buscar?
1. Buscar por Título
2. Buscar por Autor/Director/Artista
3. Buscar por Género
4. Regresar al Menú Principal
===========================================
Selecciona una opción valida : """, end='')
        op = input().strip()
        if op == '4':
            break
        criterios = {'1': 'titulo', '2': 'autor', '3': 'genero'}
        if op in criterios:
            buscar_elemento(criterios[op])
        else:
            print("Opción inválida, intenta de nuevo.")

def menu_editar():
    limpiar_pantalla()
    while True:
        print("""
===========================================
            Editar un Elemento
===========================================
¿Qué tipo de cambio deseas realizar?
1. Editar Título
2. Editar Autor/Director/Artista
3. Editar Género
4. Editar Valoración
5. Regresar al Menú Principal
===========================================
Selecciona una opción valida : """, end='')
        op = input().strip()
        if op == '5':
            break
        campos = {'1': 'titulo', '2': 'autor', '3': 'genero', '4': 'valoracion'}
        if op in campos:
            editar_elemento(campos[op])
        else:
            print("Opción inválida, intenta de nuevo.")

def menu_eliminar():
    limpiar_pantalla()
    while True:
        print("""
===========================================
          Eliminar un Elemento
===========================================
¿Cómo deseas eliminar?
1. Eliminar por Título
2. Eliminar por Identificador Único
3. Regresar al Menú Principal
===========================================
Selecciona una opción valida : """, end='')
        op = input().strip()
        if op == '3':
            break
        if op in ['1', '2']:
            eliminar_elemento(op)
        else:
            print("Opción inválida, intenta de nuevo.")

def menu_por_categoria():
    limpiar_pantalla()
    while True:
        print("""
===========================================
       Ver Elementos por Categoría
===========================================
¿Qué categoría deseas ver?
1. Ver Libros
2. Ver Películas
3. Ver Música
4. Regresar al Menú Principal
===========================================
Selecciona una opción valida : """, end='')
        op = input().strip()
        categorias = {'1': 'Libro', '2': 'Película', '3': 'Música'}
        if op == '4':
            break
        elif op in categorias:
            listar_por_categoria(categorias[op])
        else:
            print("Opción inválida, intenta de nuevo.")

def menu_guardar_cargar():
    limpiar_pantalla()
    while True:
        print("""
===========================================
        Guardar y Cargar Colección
===========================================
¿Qué deseas hacer?
1. Guardar la Colección Actual
2. Cargar una Colección Guardada
3. Regresar al Menú Principal
===========================================
Selecciona una opción valida : """, end='')
        op = input().strip()
        if op == '3':
            break
        if op == '1':
            guardar_coleccion()
        elif op == '2':
            cargar_coleccion()
        else:
            print("Opción inválida, intenta de nuevo.")

def main():
    limpiar_pantalla()
    cargar_coleccion()  # Cargar al inicio
    while True:
        mostrar_menu_principal()
        opcion = input().strip()
        if opcion == '1':
            menu_añadir()
        elif opcion == '2':
            menu_listar()
        elif opcion == '3':
            menu_buscar()
        elif opcion == '4':
            menu_editar()
        elif opcion == '5':
            menu_eliminar()
        elif opcion == '6':
            menu_por_categoria()
        elif opcion == '7':
            menu_guardar_cargar()
        elif opcion == '8':
            print("Saliendo... Guardando colección.")
            guardar_coleccion()
            break
        else:
            print("Opción inválida, intenta de nuevo.")

if __name__ == "__main__":
    main()
