def crear_estudiante(legajo, nombre, curso):
    estudiante = {
        "legajo": legajo,
        "nombre": nombre,
        "curso": curso,
        "notas": [],
        "materias": []
    }

    mostra_diccionario(estudiante)
    return estudiante


def mostra_diccionario(estudiante: dict):
    print("Legajo:", estudiante["legajo"])
    print("Nombre:", estudiante["nombre"])
    print("Curso:", estudiante["curso"])

    if len(estudiante["notas"]) == 0:
        print("No hay notas cargadas")
    else:
        print("Notas:")
        for ele in estudiante["notas"]:
            print("-", ele)


def listar_estudiantes(lista: list):
    if len(lista) == 0:
        print("No hay estudiantes")
    else:
        con = 0

        for ele in lista:
            print("ID:", con)
            con += 1
            mostra_diccionario(ele)


def listar_nombres(lista: list):
    if len(lista) == 0:
        print("No hay estudiantes")
    else:
        con = 0

        for ele in lista:
            print("ID:", con, "Nombre:", ele["nombre"])
            con += 1


def Caalcular_Promedio(lista_notas: list):
    sum = 0
    con = 0

    if len(lista_notas) > 0:
        for ele in lista_notas:
            sum += ele
            con += 1

        pro = sum / con
        return pro
    else:
        print("No hay notas")
        return 0


def materias(lista_bd: list, materias):
    for ele in materias:
        print(ele)
