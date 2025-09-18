class Producto:
    def __init__(self, nombre, cantidad, precio):
        self.nombre = datos.get("nombre")
        self.cantidad = datos.get("cantidad")
        self.precio = datos.get("precio")

    def datos_producto(self):
        print(f"Nombre: {self.nombre}")
        print(f"Cantidad: {self.cantidad}")
        print(f"Precio: ${self.precio:.2f}")

#Fin de la clase Producto
# Crear un diccionario con los datos del producto
datos = {
    "nombre": "Laptop",
    "cantidad": 10,
    "precio": 1200.50
}

# Crear el objeto producto1 utilizando el diccionario
producto1 = Producto(datos["nombre"],datos["cantidad"],datos["precio"])

# Mostrar la información del producto1
producto1.datos_producto()