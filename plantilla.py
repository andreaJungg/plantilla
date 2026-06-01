#PLANTILLA DE USO GENERAL
#FUNCION LLAMADA MENÚ
def menu():
    while True:
        print("============")
        print("1.")
        print("2.")
        print("3.")
        print("4.")
        print("5. Salir del menu")
        print("============")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            print("")

        elif opcion == "2":
            print("")

        elif opcion == "3":
            print("")

        elif opcion == "4":
            print("")

        elif opcion == "5":
            print("Saliendo del menú...")
            break

        else:
            print("Opción no válida. Intente nuevamente.")
#ingresorde opcion
#if var opcion == 1:
#print(ingreso_datos())
#if var opcion == 5:
#break

# Función para validar números positivos
def validate_positive():
    numero = int(input("Ingrese un número positivo: "))

    while numero <= 0:
        print("Error, debe ser positivo")
        numero = int(input("Ingrese un número positivo: "))

    return numero

# Función para ingresar datos y números

def ingresar_datos():
    nombre = input("Ingrese su nombre: ")
    edad = int(input("Ingrese su edad: "))

    numero1 = int(input("Ingrese el primer número: "))
    numero2 = int(input("Ingrese el segundo número: "))