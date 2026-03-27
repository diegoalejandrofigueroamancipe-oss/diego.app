import mysql.connector

conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="crud_simple"
)

cursor = conexion.cursor()

print("Conexión exitosa")
import mysql.connector

# CONEXIÓN
conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",   # pon aquí tu contraseña
    database="crud_simple"
)

cursor = conexion.cursor()

print("Conexión exitosa")

# INSERTAR
def insertar():
    nombre = input("Nombre: ")
    edad = input("Edad: ")

    sql = "INSERT INTO personas (nombre, edad) VALUES (%s,%s)"
    cursor.execute(sql,(nombre,edad))
    conexion.commit()

    print("Persona agregada")

# MOSTRAR
def mostrar():
    cursor.execute("SELECT * FROM personas")

    resultados = cursor.fetchall()

    print("\nLISTA DE PERSONAS")
    for fila in resultados:
        print(fila)

# ACTUALIZAR
def actualizar():
    id = input("ID a actualizar: ")
    nombre = input("Nuevo nombre: ")
    edad = input("Nueva edad: ")

    sql = "UPDATE personas SET nombre=%s, edad=%s WHERE id=%s"
    cursor.execute(sql,(nombre,edad,id))
    conexion.commit()

    print("Registro actualizado")

# ELIMINAR
def eliminar():
    id = input("ID a eliminar: ")

    sql = "DELETE FROM personas WHERE id=%s"
    cursor.execute(sql,(id,))
    conexion.commit()

    print("Registro eliminado")

# MENÚ
while True:

    print("\n----- MENU CRUD -----")
    print("1 Insertar")
    print("2 Mostrar")
    print("3 Actualizar")
    print("4 Eliminar")
    print("5 Salir")

    opcion = input("Seleccione: ")

    if opcion == "1":
        insertar()

    elif opcion == "2":
        mostrar()

    elif opcion == "3":
        actualizar()

    elif opcion == "4":
        eliminar()

    elif opcion == "5":
        print("Programa terminado")
        break

    else:
        print("Opción incorrecta")