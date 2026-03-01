from modelos.producto import Producto
import os

class Inventario:
    """
    Gestiona una colección de productos con persistencia en archivo de texto.
    """
    def __init__(self, ruta_archivo='inventario.txt'):
        self.productos = []
        self.ruta_archivo = ruta_archivo
        # Cargar datos existentes al instanciar la clase
        self._cargar_desde_archivo()

    def _guardar_en_archivo(self):
        """Escribe la lista de productos actual en el archivo de texto."""
        try:
            with open(self.ruta_archivo, 'w', encoding='utf-8') as f:
                for p in self.productos:
                    # Guardamos los datos separados por comas
                    f.write(f"{p.get_id()},{p.get_nombre()},{p.get_cantidad()},{p.get_precio()}\n")
        except PermissionError:
            print("Error: No se tienen permisos para escribir en el archivo.")
        except Exception as e:
            print(f"Error inesperado al guardar: {e}")

    def _cargar_desde_archivo(self):
        """Lee el archivo y reconstruye la lista de productos."""
        if not os.path.exists(self.ruta_archivo):
            # Si no existe, lo creamos vacío
            open(self.ruta_archivo, 'w').close()
            return

        try:
            with open(self.ruta_archivo, 'r', encoding='utf-8') as f:
                for linea in f:
                    datos = linea.strip().split(',')
                    if len(datos) == 4:
                        id_p, nom, cant, prec = datos
                        nuevo_p = Producto(id_p, nom, int(cant), float(prec))
                        self.productos.append(nuevo_p)
        except FileNotFoundError:
            print("El archivo de inventario no fue encontrado.")
        except ValueError:
            print("Error: El archivo contiene datos corruptos o con formato inválido.")
        except Exception as e:
            print(f"Error al cargar datos: {e}")

    def agregar_producto(self, producto):
        for p in self.productos:
            if p.get_id() == producto.get_id():
                return False, "Error: Ya existe un producto con ese ID."
        
        self.productos.append(producto)
        self._guardar_en_archivo() # Sincronizar
        return True, "Producto añadido con éxito y guardado en archivo."

    def eliminar_producto(self, id_producto):
        for p in self.productos:
            if p.get_id() == id_producto:
                self.productos.remove(p)
                self._guardar_en_archivo() # Sincronizar
                return True, "Producto eliminado con éxito del archivo."
        return False, "Error: Producto no encontrado."

    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        for p in self.productos:
            if p.get_id() == id_producto:
                if nueva_cantidad is not None:
                    p.set_cantidad(nueva_cantidad)
                if nuevo_precio is not None:
                    p.set_precio(nuevo_precio)
                self._guardar_en_archivo() # Sincronizar
                return True, "Producto actualizado con éxito en el archivo."
        return False, "Error: Producto no encontrado."

    def buscar_producto(self, nombre_parcial):
        resultados = []
        termino_busqueda = nombre_parcial.lower()
        for p in self.productos:
            if termino_busqueda in p.get_nombre().lower():
                resultados.append(p)
        return resultados

    def obtener_todos(self):
        return self.productos