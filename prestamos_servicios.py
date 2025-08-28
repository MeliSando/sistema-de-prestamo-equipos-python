# Tuplas de categorías y estados
categorias = ("Computadores", "Cámaras", "Accesorios")
estados = ("Disponible", "Prestado")

# Listas para almacenar equipos y usuarios
equipos_disponibles = [
    {"nombre": "Laptop Dell", "categoria": "Computadores", "estado": "Disponible"},
    {"nombre": "Cámara Canon", "categoria": "Cámaras", "estado": "Disponible"},
    {"nombre": "Proyector Epson", "categoria": "Accesorios", "estado": "Disponible"},
]
usuarios = []

# Diccionario para almacenar préstamos
prestamos = {}

def registrar_equipo():
    nombre = input("Ingrese el nombre del equipo: ")
    print("Categorías:", categorias)
    categoria = input("Seleccione la categoría: ")
    if categoria not in categorias:
        print("Categoría no válida.")
        return
    equipos_disponibles.append({"nombre": nombre, "categoria": categoria, "estado": estados[0]})
    print(f"Equipo '{nombre}' registrado correctamente.")

def registrar_usuario():
    nombre = input("Ingrese el nombre del usuario: ")
    if nombre not in usuarios:
        usuarios.append(nombre)
        print(f"Usuario '{nombre}' registrado correctamente.")
    else:
        print("El usuario ya está registrado.")

def listar_equipos():
    print("\nEquipos disponibles:")
    for equipo in equipos_disponibles:
        if equipo["estado"] == estados[0]:
            print(f"- {equipo['nombre']} ({equipo['categoria']})")

def listar_prestados():
    print("\nEquipos prestados:")
    if not prestamos:
        print("No hay equipos prestados.")
    else:
        for equipo, info in prestamos.items():
            print(f"- {equipo} prestado a {info['usuario']} el {info['fecha']}")

def prestar_equipo():
    listar_equipos()
    equipo = input("Ingrese el equipo a prestar: ")
    if equipo not in [e["nombre"] for e in equipos_disponibles]:
        print("Equipo no registrado.")
        return
    usuario = input("Ingrese el nombre del usuario: ")
    if usuario not in usuarios:
        print("Usuario no registrado. Regístrelo primero.")
        return
    fecha = input("Ingrese la fecha de préstamo (YYYY-MM-DD): ")
    for e in equipos_disponibles:
        if e["nombre"] == equipo and e["estado"] == estados[0]:
            e["estado"] = estados[1]
            prestamos[equipo] = {"usuario": usuario, "fecha": fecha, "estado": estados[1]}
            print(f"Equipo '{equipo}' prestado a {usuario}.")
            return
    print("Equipo no disponible.")

def devolver_equipo():
    listar_prestados()
    equipo = input("Ingrese el equipo a devolver: ")
    if equipo in prestamos:
        for e in equipos_disponibles:
            if e["nombre"] == equipo:
                e["estado"] = estados[0]
        prestamos.pop(equipo)
        print(f"Equipo '{equipo}' devuelto.")
    else:
        print("Equipo no encontrado en préstamos.")

def eliminar_equipo():
    nombre = input("Ingrese el nombre del equipo a eliminar: ")
    for e in equipos_disponibles:
        if e["nombre"] == nombre:
            if e["estado"] == estados[1]:
                print("No se puede eliminar un equipo que está prestado.")
                return
            equipos_disponibles.remove(e)
            print(f"Equipo '{nombre}' eliminado correctamente.")
            return
    print("Equipo no encontrado.")

# Menú principal
while True:
    print("\n--- SISTEMA DE PRÉSTAMOS ---")
    print("1. Registrar equipo")
    print("2. Registrar usuario")
    print("3. Ver equipos disponibles")
    print("4. Ver equipos prestados")
    print("5. Prestar equipo")
    print("6. Devolver equipo")
    print("7. Eliminar equipo")
    print("8. Salir")
    
    opcion = input("Seleccione una opción: ")
    if opcion == "1":
        registrar_equipo()
    elif opcion == "2":
        registrar_usuario()
    elif opcion == "3":
        listar_equipos()
    elif opcion == "4":
        listar_prestados()
    elif opcion == "5":
        prestar_equipo()
    elif opcion == "6":
        devolver_equipo()
    elif opcion == "7":
        eliminar_equipo()
    elif opcion == "8":
        print("Saliendo del sistema...")
        break
    else:
        print("Opción no válida.")
