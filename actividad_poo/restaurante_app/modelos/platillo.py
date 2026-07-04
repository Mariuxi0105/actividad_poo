from restaurante_app.modelos.producto import Producto

class Platillo(Producto):
    def __init__(self, nombre: str, precio: float, calorias: int, tiempo_preparacion: int):
        super().__init__(nombre, precio)  # Llama al constructor del padre
        self.calorias = calorias
        self.tiempo_preparacion = tiempo_preparacion

    def mostrar_informacion(self):
        super().mostrar_informacion()  # Muestra los datos básicos del padre
        print(f"   Detalles: {self.calorias} kcal | Tiempo: {self.tiempo_preparacion} min")
