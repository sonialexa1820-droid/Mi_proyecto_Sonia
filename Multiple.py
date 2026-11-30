# Primera clase padre
class Madre:
    def __init__(self, apellido_materno):
        self.apellido_materno = apellido_materno

    def mostrar_madre(self):
        print(f"Apellido materno: {self.apellido_materno}")


# Segunda clase padre
class Padre:
    def __init__(self, apellido_paterno):
        self.apellido_paterno = apellido_paterno

    def mostrar_padre(self):
        print(f"Apellido paterno: {self.apellido_paterno}")


# Clase hija
class Hijo(Madre, Padre):
    def __init__(self, nombre, apellido_paterno, apellido_materno):
        Madre.__init__(self, apellido_materno)
        Padre.__init__(self, apellido_paterno)
        self.nombre = nombre

    def mostrar_info(self):
        print("=== INFORMACIÓN DEL HIJO ===")
        print(f"Nombre: {self.nombre}")
        print(f"Apellido paterno: {self.apellido_paterno}")
        print(f"Apellido materno: {self.apellido_materno}")


# Crear objeto
hijo1 = Hijo("Carlos", "Pérez", "Gómez")

# Usar métodos
hijo1.mostrar_info()