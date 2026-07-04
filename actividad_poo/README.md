# Sistema de Gestión de Restaurante Ecuatoriano

**Estudiante:** Mariuxi Jessenia Tejada Mayorga 
**Materia:** Programación Orientada a Objetos  

## 📝 Descripción del Sistema
Este sistema simula la gestión de un menú digital para un restaurante con enfoque modular. Permite administrar de forma dinámica diferentes tipos de productos gastronómicos típicos de Ecuador, controlando su disponibilidad y validando la integridad de sus costos comerciales mediante reglas de negocio automatizadas.

## 📁 Estructura del Proyecto
El proyecto se organiza bajo una arquitectura modular para facilitar el mantenimiento y la escalabilidad del código fuente:

*   **`restaurante_app/`**: Directorio principal de la aplicación.
    *   **`modelos/`**: Módulo contenedor de las entidades de datos (`Producto`, `Platillo`, `Bebida`).
    *   **`servicios/`**: Módulo encargado de la lógica operativa y almacenamiento temporal (`Restaurante`).
    *   **`main.py`**: Orquestador principal y punto de entrada para la ejecución del programa.

## 🧬 Principios de POO Aplicados

### 1. Herencia
Se implementa una relación jerárquica de herencia donde **`Producto`** actúa como la clase padre (clase base). Las clases **`Platillo`** y **`Bebida`** actúan como clases hijas (subclases), heredando los atributos generales (`nombre`, `precio`, `disponible`) y extendiendo funcionalidades específicas mediante el uso del método `super().__init__()`.

### 2. Encapsulación
El atributo **`precio`** ha sido encapsulado de forma estricta en la clase base utilizando la convención de doble guion bajo (`self.__precio`). De este modo, se restringe el acceso directo desde el exterior de la clase, forzando el uso de métodos seguros de lectura (`obtener_precio()`) y de modificación (`cambiar_precio()`), el cual valida que los costos ingresados sean estrictamente mayores a cero.

### 3. Polimorfismo
El polimorfismo se demuestra activamente a través del método **`mostrar_informacion()`**. La clase padre define la estructura básica de impresión, mientras que las subclases sobrescriben el método para incorporar sus detalles particulares (calorías/tiempo de preparación en platillos y volumen/tipo en bebidas). Al recorrer el inventario en la clase de servicio, Python ejecuta la versión del método correspondiente al tipo de objeto en tiempo de ejecución de manera transparente.

## 💡 Reflexión sobre la Modularidad en POO
La aplicación de los principios de la Programación Orientada a Objetos en conjunto con una arquitectura modular en Python es fundamental para el desarrollo de software profesional. Permite fragmentar problemas complejos en componentes pequeños, independientes y con responsabilidades únicas. Esto simplifica drásticamente el proceso de depuración, evita la duplicación de código redundante gracias a la reutilización arquitectónica, y garantiza que el sistema pueda escalar o recibir nuevas características en el futuro sin alterar la estabilidad del núcleo operativo existente.
