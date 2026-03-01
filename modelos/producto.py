class Producto:
    """
    Clase que representa un producto dentro del inventario.
    """
    def __init__(self, id_producto, nombre, cantidad, precio):
        # Atributos encapsulados
        self._id_producto = id_producto
        self._nombre = nombre
        self._cantidad = cantidad
        self._precio = precio

    # --- Getters ---
    def get_id(self):
        return self._id_producto

    def get_nombre(self):
        return self._nombre

    def get_cantidad(self):
        return self._cantidad

    def get_precio(self):
        return self._precio

    # --- Setters ---
    def set_id(self, id_producto):
        self._id_producto = id_producto

    def set_nombre(self, nombre):
        self._nombre = nombre

    def set_cantidad(self, cantidad):
        self._cantidad = cantidad

    def set_precio(self, precio):
        self._precio = precio

    # Método especial para representar el objeto como texto fácilmente
    def __str__(self):
        return f"ID: {self._id_producto} | Nombre: {self._nombre} | Cant: {self._cantidad} | Precio: ${self._precio:.2f}"