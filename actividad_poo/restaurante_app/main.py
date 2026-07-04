from restaurante_app.servicios.restaurante import Restaurante
from restaurante_app.modelos.platillo import Platillo
from restaurante_app.modelos.bebida import Bebida

def arrancar_programa():
    # Creamos el gestor del restaurante
    restaurante_app = Restaurante()

    # Registramos productos de prueba
    plato_uno = Platillo("Pizza Pepperoni", 14.99, 950, 20)
    plato_dos = Platillo("Ensalada Griega", 7.50, 280, 5)
    bebida_uno = Bebida("Refresco Cola", 2.50, 500, False)
    bebida_dos = Bebida("Mojito", 6.00, 350, True)

    # Los añadimos al sistema
    restaurante_app.agregar_producto(plato_uno)
    restaurante_app.agregar_producto(plato_dos)
    restaurante_app.agregar_producto(bebida_uno)
    restaurante_app.agregar_producto(bebida_dos)

    # Probamos el encapsulamiento seguro del precio
    print("\n[Sistema]: Verificando reglas de seguridad de precios...")
    plato_uno.cambiar_precio(15.50)  # Esto sí se permite porque es positivo
    plato_uno.cambiar_precio(-2.00)  # Esto mostrará un mensaje de error controlado

    # Mostramos el resultado en pantalla
    restaurante_app.mostrar_menu()

if __name__ == "__main__":
    arrancar_programa()
