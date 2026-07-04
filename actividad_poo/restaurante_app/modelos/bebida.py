from restaurante_app.modelos.producto import Producto

class Bebida(Producto):
    def __init__(self, nombre: str, precio: float, volumen_ml: int, es_alcoholica: bool):
        super().__init__(nombre, precio)
        self.volumen_ml = volumen_ml
        self.es_alcoholica = es_alcoholica

    def mostrar_informacion(self):
        super().mostrar_informacion()
        tipo = "Contiene Alcohol" if self.es_alcoholica else "Sin alcohol"
        print(f"   Detalles: {self.volumen_ml} ml | Tipo: {tipo}")
