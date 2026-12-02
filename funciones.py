class Estudiante:
    def __init__(self, nombre, edad, carrera, año_ingreso, promedio):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera
        self.anio_ingreso = año_ingreso
        self.promedio = promedio

    def mostrar_info(self):
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)
        print("Carrera:", self.carrera)
        print("Año de ingreso:", self.año_ingreso)
        print("Promedio general:", self.promedio)

    def getNombre(self):
        return self.nombre


class Registro:
    def __init__(self):
        self.nombre = ""
        self.edad = 0
        self.carrera = ""
        self.año_ingreso = 0
        self.promedio = 0

    def registrar_estudiante(self, estudiante):
        self.nombre = estudiante.nombre
        self.edad = estudiante.edad
        self.carrera = estudiante.carrera
        self.año_ingreso = estudiante.año_ingreso
        self.promedio = estudiante.promedio
        print("Estudiante registrado correctamente")

    def consultar_estudiante(self):
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)
        print("Carrera:", self.carrera)
        print("Año de ingreso:", self.año_ingreso)
        print("Promedio general:", self.promedio)

    def actualizar_promedio(self, nuevo_promedio):
        if 0 <= nuevo_promedio <= 10:
            self.promedio = nuevo_promedio
            print("Promedio actualizado correctamente")
        else:
            print("Error: promedio inválido")

    def cambiar_carrera(self, nueva_carrera):
        self.carrera = nueva_carrera
        print("Carrera cambiada correctamente")


class Universidad:
    def __init__(self, registro):
        self.registro = registro

    def registrar(self, estudiante):
        self.registro.registrar_estudiante(estudiante)

    def consultar(self):
        self.registro.consultar_estudiante()

    def actualizar(self, promedio):
        self.registro.actualizar_promedio(promedio)

    def cambiar(self, carrera):
        self.registro.cambiar_carrera(carrera)
