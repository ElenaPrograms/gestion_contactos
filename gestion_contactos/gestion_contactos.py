# Creamos un diccionario vacío para guardar contactos
contactos = {}

# Función para agregar contactos
def agregar():
    nombre = input("Nombre: ")
    telefono = input("Número: ")
    contactos[nombre] = telefono
    print("Contacto agregado!\n")

# Función para mostrar contactos
def mostrar():
    if contactos == {}:
        print("No hay contactos\n")
    else:
        print("--- CONTACTOS ---")
        for nom, tel in contactos.items():
            print(f"{nom}: {tel}")
        print("-----------------\n")

# Programa principal
print("=== MIS CONTACTOS ===")
while True:
    print("1. Agregar contacto")
    print("2. Mostrar contactos")
    print("3. Salir")
    
    opcion = input("Elige una opción: ")
    
    if opcion == "1":
        agregar()
    elif opcion == "2":
        mostrar()
    elif opcion == "3":
        print("¡Adiós!")
        break
    else:
        print("Opción mal escrita\n")