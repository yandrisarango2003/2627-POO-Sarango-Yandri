from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main():
    # Instancia principal del restaurante
    restaurante = Restaurante("La Mesa del Sur")

    # Productos de ejemplo
    p1 = Producto("P01", "Seco de pollo", "Plato fuerte", 4.50)
    p2 = Producto("P02", "Jugo de mora", "Bebida", 1.75)
    p3 = Producto("P03", "Empanada de viento", "Entrada", 1.25, disponible=False)

    restaurante.agregar_producto(p1)
    restaurante.agregar_producto(p2)
    restaurante.agregar_producto(p3)

    # Clientes de ejemplo
    c1 = Cliente("1723456789", "Carlos Mendoza", mesa=4)
    c2 = Cliente("1798765432", "Sofía Paredes")
    c2.asignar_mesa(7)

    restaurante.registrar_cliente(c1)
    restaurante.registrar_cliente(c2)

    # Pruebas de pedidos y disponibilidad
    print(restaurante.asignar_pedido("1723456789", "P01"))
    print(restaurante.asignar_pedido("1723456789", "P02"))
    print(restaurante.asignar_pedido("1798765432", "P03"))

    p3.cambiar_disponibilidad(True)
    print(restaurante.asignar_pedido("1798765432", "P03"))

    # Salida organizada en consola
    restaurante.mostrar_menu()
    restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()