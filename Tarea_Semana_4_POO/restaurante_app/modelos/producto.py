class Producto:
    # Constructor del producto del restaurante
    def __init__(self, codigo, nombre, categoria, precio, disponible=True):
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    def cambiar_disponibilidad(self, estado):
        # Actualiza si el producto está disponible o agotado
        self.disponible = estado

    def __str__(self):
        estado = "Disponible" if self.disponible else "Agotado"
        return f"[{self.codigo}] {self.nombre} ({self.categoria}) - ${self.precio:.2f} | {estado}"