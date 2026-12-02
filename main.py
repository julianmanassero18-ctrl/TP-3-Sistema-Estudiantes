from funciones import *


nombre = input("Ingrese el nombre: ")

edad = int(input("Ingrese la edad: "))

while edad < 17:
    print("Error: la edad debe ser mayor o igual a 17")
    edad = int(input("Ingrese la edad nuevamente: "))

carrera = input("Ingrese la carrera: ")
anio_ingreso = int(input("Ingrese el año de ingreso: "))
promedio = float(input("Ingrese el promedio general: "))

estudiante = Estudiante(nombre, edad, carrera, promedio)

registro = Registro()
universidad = Universidad(registro)

universidad.registrar(estudiante)

while True:
    print("1. Registrar estudiante")
    print("2. Consultar información")
    print("3. Actualizar promedio")
    print("4. Cambiar carrera")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        nombre = input("Ingrese el nombre: ")

        edad = int(input("Ingrese la edad: "))

        while edad < 17:
            print("Edad inválida")
            edad = int(input("Ingrese la edad nuevamente: "))

        carrera = input("Ingrese la carrera: ")
        anio_ingreso = int(input("Ingrese el año de ingreso: "))
        promedio = float(input("Ingrese el promedio: "))

        estudiante = Estudiante(
            nombre, edad, carrera, promedio
        )

        universidad.registrar(estudiante)

    elif opcion == "2":
        universidad.consultar()

    elif opcion == "3":
        promedio = float(input("Ingrese el nuevo promedio: "))
        universidad.actualizar(promedio)

    elif opcion == "4":
        carrera = input("Ingrese la nueva carrera: ")
        universidad.cambiar(carrera)

    elif opcion == "5":
        print("Gracias por utilizar el sistema")
        break

    else:
        print("Opción inválida")
