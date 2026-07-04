class Producto:
    def __init__(self, nombre: str, precio: float):
        self.nombre = nombre
        self.__precio = precio  # Este atributo es privado (encapsulado)
        self.disponible = True

    def obtener_precio(self) -> float:
        return self.__precio

    def cambiar_precio(self, nuevo_precio: float):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print(f"❌ Error: El precio de '{self.nombre}' debe ser mayor a 0.")

    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "Agotado"
        print(f"🔹 {self.nombre} | Precio: ${self.__precio:.2f} | Estado: {estado}")
