from restaurante_app.modelos.producto import Producto

class Restaurante:
    def __init__(self):
        self.inventario = []  # Lista para almacenar los platos y bebidas

    def agregar_producto(self, producto: Producto):
        self.inventario.append(producto)

    def mostrar_menu(self):
        print("\n=== 📝 MENÚ DIGITAL DEL RESTAURANTE ===")
        if not self.inventario:
            print("El menú no tiene productos registrados.")
            return
        for item in self.inventario:
            item.mostrar_informacion()  # Aquí actúa el polimorfismo de forma automática
        print("=======================================\n")
