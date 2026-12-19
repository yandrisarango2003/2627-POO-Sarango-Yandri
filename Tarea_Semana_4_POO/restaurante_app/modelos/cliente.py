class Cliente:
    """Representa a un cliente del restaurante."""

    def __init__(self, cedula, nombre, mesa=None):
        self.cedula = cedula
        self.nombre = nombre
        self.mesa = mesa
        self.pedidos = []

    def asignar_mesa(self, numero_mesa):
        """Asigna o actualiza la mesa del cliente."""
        self.mesa = numero_mesa

    def registrar_pedido(self, codigo_producto):
        """Guarda un código de producto en los pedidos del cliente."""
        self.pedidos.append(codigo_producto)

    def __str__(self):
        mesa_txt = f"Mesa {self.mesa}" if self.mesa is not None else "Sin mesa"
        return f"{self.nombre} (ID: {self.cedula}) - {mesa_txt} | Pedidos: {len(self.pedidos)}"