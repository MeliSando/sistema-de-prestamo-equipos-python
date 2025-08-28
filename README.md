Sistema de Préstamos de Equipos

Este proyecto implementa un sistema de gestión de préstamos de equipos utilizando Python. El sistema permite registrar equipos, listarlos según su disponibilidad, gestionar préstamos y devoluciones, todo a través de una interfaz en consola.

Características principales

Listas para almacenar colecciones de equipos y usuarios.

Tuplas para definir categorías (Computadores, Cámaras, Accesorios) y estados (Disponible, Prestado) inmutables.

Diccionarios para asociar equipos con prestatarios y sus fechas de préstamo.

Simulación de operaciones CRUD:

Registrar nuevos equipos.

Consultar equipos disponibles y prestados.

Actualizar estado de equipos al prestar/devolver.

Eliminar registros de préstamos al devolver equipos.

Diseño y estructura del sistema

El código está compuesto por:

Datos iniciales:

categorias y estados como tuplas inmutables.

equipos_disponibles como lista de diccionarios, donde cada equipo tiene nombre, categoria y estado.

prestamos como diccionario, donde la clave es el nombre del equipo y el valor contiene información del préstamo (usuario, fecha, estado).

Funciones principales:

registrar_equipo(): Agrega un nuevo equipo a la lista de disponibles.

listar_equipos(): Muestra equipos con estado Disponible.

listar_prestados(): Muestra equipos actualmente prestados.

prestar_equipo(): Cambia el estado de un equipo a Prestado y lo agrega al diccionario de préstamos.

devolver_equipo(): Restaura el estado del equipo a Disponible y elimina su registro del diccionario de préstamos.

Menú interactivo: Permite al usuario navegar entre las opciones de forma continua hasta salir.

Ejemplo de uso en consola
1. Menú principal
--- SISTEMA DE PRÉSTAMOS ---
1. Registrar equipo
2. Ver equipos disponibles
3. Ver equipos prestados
4. Prestar equipo
5. Devolver equipo
6. Salir
Seleccione una opción:

2. Registro de un equipo
Ingrese el nombre del equipo: Impresora HP
Categorías: ('Computadores', 'Cámaras', 'Accesorios')
Seleccione la categoría: Accesorios
Equipo 'Impresora HP' registrado correctamente.

3. Listar equipos disponibles
Equipos disponibles:
- Laptop Dell (Computadores)
- Cámara Canon (Cámaras)
- Proyector Epson (Accesorios)
- Tablet Samsung (Computadores)
- Impresora HP (Accesorios)

4. Prestar un equipo
Equipos disponibles:
- Laptop Dell (Computadores)
- Cámara Canon (Cámaras)
- Proyector Epson (Accesorios)
Ingrese el equipo a prestar: Laptop Dell
Ingrese el nombre del usuario: Juan Pérez
Ingrese la fecha de préstamo (YYYY-MM-DD): 2025-08-28
Equipo 'Laptop Dell' prestado a Juan Pérez.

5. Listar equipos prestados
Equipos prestados:
- Laptop Dell prestado a Juan Pérez el 2025-08-28

Ejecutar el programa:

python sistema_prestamos.py