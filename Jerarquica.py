# Clase padre
class Vehiculo:
    def __init__(self, marca, color):
        self.marca = marca
        self.color = color

    def mostrar_vehiculo(self):
        print(f"Marca: {self.marca}")
        print(f"Color: {self.color}")


# Primera clase hija
class Carro(Vehiculo):
    def __init__(self, marca, color, puertas):
        super().__init__(marca, color)
        self.puertas = puertas

    def mostrar_info(self):
        print("=== INFORMACIÓN DEL CARRO ===")
        self.mostrar_vehiculo()
        print(f"Puertas: {self.puertas}")


# Segunda clase hija
class Moto(Vehiculo):
    def __init__(self, marca, color, cilindrada):
        super().__init__(marca, color)
        self.cilindrada = cilindrada

    def mostrar_info(self):
        print("=== INFORMACIÓN DE LA MOTO ===")
        self.mostrar_vehiculo()
        print(f"Cilindrada: {self.cilindrada}")


# Crear objetos
carro1 = Carro("Toyota", "Rojo", 4)
moto1 = Moto("Yamaha", "Azul", "600cc")

# Usar métodos
carro1.mostrar_info()
print()
moto1.mostrar_info()