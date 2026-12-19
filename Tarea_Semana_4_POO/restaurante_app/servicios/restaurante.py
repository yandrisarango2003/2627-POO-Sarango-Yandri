from modelos.cliente import Cliente
from modelos.producto import Producto


class Restaurante:
    # Gestiona el menú, los clientes y los pedidos del restaurante
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = {}
        self.clientes = {}

    def agregar_producto(self, producto):
        # Registra un producto usando su código como clave
        self.productos[producto.codigo] = producto

    def registrar_cliente(self, cliente):
        # Registra un cliente usando su cédula como clave
        self.clientes[cliente.cedula] = cliente

    def asignar_pedido(self, cedula_cliente, codigo_producto):
        # Verifica existencia y disponibilidad antes de asignar el pedido
        cliente = self.clientes.get(cedula_cliente)
        producto = self.productos.get(codigo_producto)

        if cliente is None:
            return f"Error: cliente con cédula {cedula_cliente} no encontrado."
        if producto is None:
            return f"Error: producto {codigo_producto} no encontrado."
        if not producto.disponible:
            return f"Aviso: {producto.nombre} está agotado."

        cliente.registrar_pedido(producto.codigo)
        return f"Pedido registrado: {cliente.nombre} -> {producto.nombre}"

    def mostrar_menu(self):
        # Imprime todos los productos registrados
        print(f"\n=== Menú de {self.nombre} ===")
        if not self.productos:
            print("No hay productos registrados.")
            return
        for producto in self.productos.values():
            print(producto)

    def mostrar_clientes(self):
        # Imprime todos los clientes registrados
        print(f"\n=== Clientes registrados en {self.nombre} ===")
        if not self.clientes:
            print("No hay clientes registrados.")
            return
        for cliente in self.clientes.values():
            print(cliente)