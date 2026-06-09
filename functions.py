libros = []

def agregar_libro():
    titulo = input("Ingrese el nombre del libro:\n")
    autor = input("Ingrese el nombre del autor:\n")
    libro = {
        "titulo": titulo,
        "autor": autor
    }
    libros.append(libro)

def mostrar_libro(libros):
    print(f"{libros}")

def busca_libro():
    for p in libros:
        libro_busca = input("Ingrese el título del libro que busca:\n")
        if p{titulo} == libro_busca:
            
        

def prestar():
    input("Ingrese el título del libro que quiere pedir prestado:\n")

def devolver():
    input("Ingrese el título del libro que desea devolver:\n")

def eliminar():
    input("Ingrese el libro que desea eliminar:\n")

def modificar():
    titulo = input("Ingrese el libro que desea modificar:\n")