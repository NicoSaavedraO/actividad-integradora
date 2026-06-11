libros = []
libros_prestados = []
def agregar_libro(titulo, autor):
    titulo = input("Ingrese el nombre del libro:\n")
    autor = input("Ingrese el nombre del autor:\n")
    libro = {
        "titulo": titulo,
        "autor": autor
    }
    libros.append(libro)

def mostrar_libro(libros):
    print(libros)

def busca_libro():
    buscar_libro = input("Ingrese el libro a buscar:\n")
    if buscar_libro in libros:
        print(libros)

def prestar(presta_libro):
    presta_libro = input("Ingrese el libro que quiere pedir prestado:\n")
    if presta_libro in libros:
        print(f"El libro fue prestado correctamente.")
        libros_prestados.append(libros)
        libros.remove(libros)
    elif presta_libro not in libros and presta_libro in libros_prestados:
        print("El libro no se encuentra disponible")
    elif presta_libro not in libros_prestados and presta_libro not in libros:
        print("No existe este libro en la biblioteca.")

def devolver():
    devolver_libro = input("Ingrese el título del libro que desea devolver:\n")
    if devolver_libro in libros_prestados:
        print("Muchas gracias, esperamos que lo haya disfrutado")
        libros_prestados.remove(devolver_libro)
        libros.append(devolver_libro)
    elif devolver_libro not in libros_prestados:
        print("No se puede devolver este libro.")

def eliminar():
    eliminar_libro = input("Ingrese el libro que desea eliminar:\n")
    if eliminar_libro in libros:
        print("Libro eliminado exitosamente.")
        libros.remove(eliminar_libro)

def modificar():
    modificar_libro = input("Ingrese el libro que desea modificar:\n")
    if modificar_libro in libros:
        while True:
            select = int(input("¿Qué desea modificar?\n1. Título del libro\n2. Autor del libro\n"))
            if select == 1:
                titulo = input("Ingrese el titulo:\n")
                break
            elif select == 2:
                autor = input("Ingrese el autor/a:\n")
                break
        libro = {
            "titulo": titulo,
            "autor": autor
        }
        libros.remove(modificar_libro)
        libros.append(libro)