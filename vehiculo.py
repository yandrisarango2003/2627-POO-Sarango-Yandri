# TAREA SEMANA 2: Mi primer modelo orientado a objetos en Python

class Vehiculo:
    """Representa un automóvil del mundo real con atributos y comportamientos básicos."""

    def __init__(self, marca: str, modelo: str, combustible: int):
        self.marca = marca
        self.modelo = modelo
        self.combustible = combustible

    def conducir(self, distancia_km: int) -> None:
        consumo = max(1, distancia_km // 10)
        self.combustible = max(0, self.combustible - consumo)
        print(
            f"{self.marca} {self.modelo} recorrió {distancia_km} km. "
            f"Combustible restante: {self.combustible}%."
        )

    def cargar_combustible(self, porcentaje: int) -> None:
        self.combustible = min(100, self.combustible + porcentaje)
        print(
            f"{self.marca} {self.modelo} cargó +{porcentaje}% de combustible. "
            f"Combustible actual: {self.combustible}%."
        )


def main() -> None:
    auto_1 = Vehiculo("Toyota", "Corolla", 60)
    auto_2 = Vehiculo("Hyundai", "Tucson", 35)

    print("=== Estado inicial ===")
    print(f"Objeto 1: {auto_1.marca} {auto_1.modelo} ({auto_1.combustible}% combustible)")
    print(f"Objeto 2: {auto_2.marca} {auto_2.modelo} ({auto_2.combustible}% combustible)")

    print("\n=== Pruebas de métodos ===")
    auto_1.conducir(80)
    auto_2.cargar_combustible(40)


if __name__ == "__main__":
    main()
