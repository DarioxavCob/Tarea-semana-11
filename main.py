
import sys
import os
from modelos.producto import Producto
from servicios.inventario import Inventario

def leer_entero(mensaje):
    """Función auxiliar para validar entradas de números enteros."""
    while True:
        try:
            valor = int(input(mensaje))
            return valor
        except ValueError:
            print("Error: Por favor, ingrese un número entero válido.")

def leer_flotante(mensaje):
    """Función auxiliar para validar entradas de números decimales."""
    while True:
        try:
            valor = float(input(mensaje))
            return valor
        except ValueError:
            print("Error: Por favor, ingrese un número decimal válido.")

def mostrar_menu():
    print("\n--- SISTEMA DE GESTIÓN DE INVENTARIOS ---")
    print("1. Añadir nuevo producto")
    print("2. Eliminar producto")
    print("3. Actualizar producto")
    print("4. Buscar producto por nombre")
    print("5. Mostrar todos los productos")
    print("6. Salir del sistema")

def main():
    # Inicialización del inventario (esto cargará el archivo automáticamente)
    try:
        inventario = Inventario()
        print("Sistema inicializado. Datos cargados correctamente.")
    except Exception as e:
        print(f"Error fatal al inicializar el sistema: {e}")
        return

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            print("\n--- AÑADIR PRODUCTO ---")
            id_prod = input("Ingrese el ID del producto: ")
            nombre = input("Ingrese el nombre del producto: ")
            cantidad = leer_entero("Ingrese la cantidad: ")
            precio = leer_flotante("Ingrese el precio: ")
            
            nuevo = Producto(id_prod, nombre, cantidad, precio)
            exito, mensaje = inventario.agregar_producto(nuevo)
            print(f"\nREPORTE: {mensaje}")

        elif opcion == '2':
            print("\n--- ELIMINAR PRODUCTO ---")
            id_prod = input("Ingrese el ID del producto a eliminar: ")
            exito, mensaje = inventario.eliminar_producto(id_prod)
            print(f"\nREPORTE: {mensaje}")

        elif opcion == '3':
            print("\n--- ACTUALIZAR PRODUCTO ---")
            id_prod = input("Ingrese el ID del producto a modificar: ")
            print("Deje en blanco si no desea cambiar el valor.")
            
            str_cantidad = input("Nueva cantidad: ")
            str_precio = input("Nuevo precio: ")
            
            # Validar entradas opcionales
            nueva_cant = int(str_cantidad) if str_cantidad.strip().isdigit() else None
            try:
                nuevo_prec = float(str_precio) if str_precio.strip() else None
            except ValueError:
                nuevo_prec = None
                print("Precio no válido, no se actualizará este campo.")
            
            if nueva_cant is None and nuevo_prec is None:
                print("No se realizaron cambios.")
            else:
                exito, mensaje = inventario.actualizar_producto(id_prod, nueva_cant, nuevo_prec)
                print(f"\nREPORTE: {mensaje}")

        elif opcion == '4':
            print("\n--- BUSCAR PRODUCTO ---")
            nombre_buscar = input("Ingrese el nombre a buscar: ")
            resultados = inventario.buscar_producto(nombre_buscar)
            
            if resultados:
                print(f"\nSe encontraron {len(resultados)} coincidencia(s):")
                for p in resultados:
                    print(p)
            else:
                print("No se encontraron productos con ese nombre.")

        elif opcion == '5':
            print("\n--- LISTA DE INVENTARIO ACTUAL ---")
            productos = inventario.obtener_todos()
            if not productos:
                print("El inventario está vacío (archivo sin datos).")
            else:
                for p in productos:
                    print(p)

        elif opcion == '6':
            print("\nSaliendo del sistema y guardando cambios... ¡Hasta luego!")
            break # Rompe el bucle de forma limpia

        else:
            print("\nError: Opción no válida. Intente de nuevo.")

if __name__ == "__main__":
    main()