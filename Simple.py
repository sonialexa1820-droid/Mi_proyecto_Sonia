# Clase padre
class Animal:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def mostrar_info(self):
        print("=== INFORMACIÓN DEL ANIMAL ===")
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")


# Clase hija
class Perro(Animal):
    def __init__(self, nombre, edad, raza):
        super().__init__(nombre, edad)
        self.raza = raza

    def ladrar(self):
        print(f"{self.nombre} está ladrando: ¡Guau Guau!")

    def mostrar_info(self):
        super().mostrar_info()
        print(f"Raza: {self.raza}")


# Crear objeto
perro1 = Perro("Max", 3, "Labrador")

# Usar métodos
perro1.mostrar_info()
perro1.ladrar()