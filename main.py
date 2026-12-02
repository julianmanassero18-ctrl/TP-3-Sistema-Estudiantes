
from funciones import *

lista_bd = []
materias = []

while True:
    def menu():
        print("1. Crear estudiante")
        print("2. Listar estudiante")
        print("3. Ingresar una nota")
        print("4. Calcular el promedio individual")
        print("5. Agregar una materia a estudiante")
        print("6. Mostrar las materias cursadas de estudiante")

    op = int(input("Ingrese una opción: "))

    if op == 1:
        legajo = len(lista_bd) + 10000
        nombre = input("Ingrese el nombre del estudiante: ")
        curso = input("Ingrese el curso del estudiante: ")

        estudiante = crear_estudiante(legajo, nombre, curso)

        lista_bd.append(estudiante.copy())

    elif op == 2:
        listar_estudiantes(lista_bd)

    elif op == 3:
        listar_nombres(lista_bd)

        id = int(input("Ingrese el ID correspondiente: "))
        nota = int(input("Ingrese la nota: "))

        lista_bd[id]["notas"].append(nota)

    elif op == 4:
        listar_nombres(lista_bd)

        id = int(input("Ingrese el ID correspondiente: "))

        promedio = Caalcular_Promedio(lista_bd[id]["notas"])

        print("El promedio es:", promedio)

    elif op == 5:
        listar_nombres(lista_bd)

        id = int(input("Ingrese el ID correspondiente: "))
        mat = input("Ingrese la materia: ")

        lista_bd[id]["materias"].append(mat)

    elif op == 6:
        listar_nombres(lista_bd)

        id = int(input("Ingrese el ID correspondiente: "))

        materias(lista_bd[id]["materias"])
