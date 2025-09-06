# Sistema de Gestión de Biblioteca Digital

class Libro:
    def __init__(self, titulo, autor, categoria, isbn):
        self.info = (titulo, autor)  # tupla inmutable
        self.categoria = categoria
        self.isbn = isbn

    def __str__(self):
        return f"{self.info[0]} ({self.isbn})"


class Usuario:
    def __init__(self, nombre, id_usuario):
        self.nombre = nombre
        self.id_usuario = id_usuario
        self.libros_prestados = []  # lista de libros prestados

    def __str__(self):
        return f"{self.nombre} (ID: {self.id_usuario})"


class Biblioteca:
    def __init__(self):
        self.libros = {}          # diccionario {ISBN: Libro}
        self.usuarios = {}        # diccionario {ID: Usuario}
        self.ids_usuarios = set() # conjunto de IDs únicos

    # -------- Usuarios --------
    def registrar_usuario(self, usuario):
        if usuario.id_usuario in self.ids_usuarios:
            print("No se registró: el ID de usuario ya existe.")
        else:
            self.usuarios[usuario.id_usuario] = usuario
            self.ids_usuarios.add(usuario.id_usuario)
            print(f"Usuario registrado: {usuario}")

    # -------- Libros --------
    def agregar_libro(self, libro):
        if libro.isbn in self.libros:
            print("No se añadió el libro: ya existe un libro con ese ISBN.")
        else:
            self.libros[libro.isbn] = libro
            print(f"Libro añadido: {libro}")

    # -------- Préstamos --------
    def prestar_libro(self, id_usuario, isbn):
        if id_usuario not in self.usuarios:
            print("El usuario no está registrado.")
            return
        if isbn not in self.libros:
            print("El libro ya está prestado o no existe.")
            return

        usuario = self.usuarios[id_usuario]
        libro = self.libros.pop(isbn)
        usuario.libros_prestados.append(libro)
        print(f"Préstamo exitoso: '{libro.info[0]}' a {usuario.nombre}")

    def devolver_libro(self, id_usuario, isbn):
        if id_usuario not in self.usuarios:
            print("El usuario no está registrado.")
            return

        usuario = self.usuarios[id_usuario]
        for libro in usuario.libros_prestados:
            if libro.isbn == isbn:
                usuario.libros_prestados.remove(libro)
                self.libros[isbn] = libro
                print(f"Devolución registrada: '{libro.info[0]}' devuelto por {usuario.nombre}")
                return
        print("El libro no está registrado como prestado.")

    # -------- Mostrar tablas --------
    def mostrar_catalogo(self):
        print("\nCatálogo actual:")
        print(f"{'ISBN':<10}{'Título':<30}{'Autor':<25}{'Categoría'}")
        print("-"*75)
        for libro in self.libros.values():
            print(f"{libro.isbn:<10}{libro.info[0]:<30}{libro.info[1]:<25}{libro.categoria}")

    def listar_prestados(self, id_usuario):
        if id_usuario not in self.usuarios:
            print("El usuario no está registrado.")
            return
        usuario = self.usuarios[id_usuario]
        print(f"\nLibros prestados a {usuario.nombre}:")
        print(f"{'ISBN':<10}{'Título':<30}{'Autor':<25}{'Categoría'}")
        print("-"*75)
        for libro in usuario.libros_prestados:
            print(f"{libro.isbn:<10}{libro.info[0]:<30}{libro.info[1]:<25}{libro.categoria}")

    def mostrar_catalogo_completo(self):
        print("\nCatálogo final (incluye prestados):")
        print(f"{'ISBN':<10}{'Título':<30}{'Autor':<25}{'Categoría':<15}{'Estado'}")
        print("-"*95)
        # disponibles
        for libro in self.libros.values():
            print(f"{libro.isbn:<10}{libro.info[0]:<30}{libro.info[1]:<25}{libro.categoria:<15}Disponible")
        # prestados
        for usuario in self.usuarios.values():
            for libro in usuario.libros_prestados:
                print(f"{libro.isbn:<10}{libro.info[0]:<30}{libro.info[1]:<25}{libro.categoria:<15}Prestado a {usuario.nombre}")


# ===============================
# PRUEBA AUTOMÁTICA (como en las fotos)
# ===============================
if __name__ == "__main__":
    biblioteca = Biblioteca()

    # Usuarios
    u1 = Usuario("María", "U101")
    u2 = Usuario("Carlos", "U102")
    biblioteca.registrar_usuario(u1)
    biblioteca.registrar_usuario(u2)
    biblioteca.registrar_usuario(Usuario("Ana", "U102"))  # duplicado

    # Libros
    l1 = Libro("La Odisea", "Homero", "Clásico", "ISBN-101")
    l2 = Libro("Don Quijote", "Miguel de Cervantes", "Novela", "ISBN-102")
    l3 = Libro("El Principito", "Antoine de Saint-Exupéry", "Infantil", "ISBN-103")

    biblioteca.agregar_libro(l1)
    biblioteca.agregar_libro(l2)
    biblioteca.agregar_libro(l3)
    biblioteca.agregar_libro(Libro("Duplicado", "Autor X", "Otro", "ISBN-103"))  # ISBN duplicado

    biblioteca.mostrar_catalogo()

    # Préstamos
    print("\nPréstamos:")
    biblioteca.prestar_libro("U101", "ISBN-101")
    biblioteca.prestar_libro("U101", "ISBN-103")
    biblioteca.prestar_libro("U101", "ISBN-103")  # intentar de nuevo

    biblioteca.listar_prestados("U101")

    # Devoluciones
    print("\nDevoluciones:")
    biblioteca.devolver_libro("U101", "ISBN-101")
    biblioteca.devolver_libro("U101", "ISBN-102")  # no lo tiene

    biblioteca.listar_prestados("U101")

    # Catálogo final
    biblioteca.mostrar_catalogo_completo()