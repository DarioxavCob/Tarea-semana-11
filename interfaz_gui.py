import tkinter as tk
from tkinter import messagebox, ttk
from modelos.producto import Producto
from servicios.inventario import Inventario

class InventarioGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Gestión de Inventarios")
        self.root.geometry("700x500")
        
        # Inicializar la lógica del inventario
        self.inventario = Inventario()
        
        # --- Formulario de Entrada ---
        frame_form = tk.Frame(self.root, pady=10)
        frame_form.pack(side=tk.TOP, fill=tk.X)
        
        tk.Label(frame_form, text="ID:").grid(row=0, column=0, padx=5)
        self.entry_id = tk.Entry(frame_form)
        self.entry_id.grid(row=0, column=1, padx=5)
        
        tk.Label(frame_form, text="Nombre:").grid(row=0, column=2, padx=5)
        self.entry_nombre = tk.Entry(frame_form)
        self.entry_nombre.grid(row=0, column=3, padx=5)
        
        tk.Label(frame_form, text="Cant:").grid(row=1, column=0, padx=5)
        self.entry_cantidad = tk.Entry(frame_form)
        self.entry_cantidad.grid(row=1, column=1, padx=5)
        
        tk.Label(frame_form, text="Precio:").grid(row=1, column=2, padx=5)
        self.entry_precio = tk.Entry(frame_form)
        self.entry_precio.grid(row=1, column=3, padx=5)
        
        # --- Botones ---
        frame_btn = tk.Frame(self.root, pady=10)
        frame_btn.pack(side=tk.TOP)
        
        tk.Button(frame_btn, text="Añadir", command=self.agregar, bg="green", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btn, text="Eliminar", command=self.eliminar, bg="red", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(frame_btn, text="Actualizar", command=self.actualizar).pack(side=tk.LEFT, padx=5)
        
        # --- Tabla de Datos (Treeview) ---
        self.tree = ttk.Treeview(self.root, columns=("ID", "Nombre", "Cantidad", "Precio"), show='headings')
        self.tree.heading("ID", text="ID")
        self.tree.heading("Nombre", text="Nombre")
        self.tree.heading("Cantidad", text="Cantidad")
        self.tree.heading("Precio", text="Precio")
        self.tree.pack(side=tk.BOTTOM, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.actualizar_tabla()

    def actualizar_tabla(self):
        """Refresca la tabla con los datos del inventario."""
        for i in self.tree.get_children():
            self.tree.delete(i)
        
        for p in self.inventario.obtener_todos():
            self.tree.insert("", tk.END, values=(p.get_id(), p.get_nombre(), p.get_cantidad(), f"${p.get_precio():.2f}"))

    def agregar(self):
        try:
            id_p = self.entry_id.get()
            nombre = self.entry_nombre.get()
            cant = int(self.entry_cantidad.get())
            prec = float(self.entry_precio.get())
            
            nuevo = Producto(id_p, nombre, cant, prec)
            exito, msg = self.inventario.agregar_producto(nuevo)
            
            if exito:
                messagebox.showinfo("Éxito", msg)
                self.actualizar_tabla()
            else:
                messagebox.showwarning("Atención", msg)
        except ValueError:
            messagebox.showerror("Error", "Cantidad y Precio deben ser números.")

    def eliminar(self):
        id_p = self.entry_id.get()
        if not id_p:
            messagebox.showwarning("Atención", "Ingrese el ID del producto a eliminar.")
            return
            
        exito, msg = self.inventario.eliminar_producto(id_p)
        if exito:
            messagebox.showinfo("Éxito", msg)
            self.actualizar_tabla()
        else:
            messagebox.showerror("Error", msg)

    def actualizar(self):
        id_p = self.entry_id.get()
        try:
            cant = int(self.entry_cantidad.get()) if self.entry_cantidad.get() else None
            prec = float(self.entry_precio.get()) if self.entry_precio.get() else None
            
            exito, msg = self.inventario.actualizar_producto(id_p, cant, prec)
            if exito:
                messagebox.showinfo("Éxito", msg)
                self.actualizar_tabla()
            else:
                messagebox.showerror("Error", msg)
        except ValueError:
            messagebox.showerror("Error", "Los datos numéricos no son válidos.")

if __name__ == "__main__":
    root = tk.Tk()
    app = InventarioGUI(root)
    root.mainloop()