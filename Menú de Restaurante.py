# Importamos las librerias
#import mysql.connector
#from colorama import init, Fore, Style

# Inicializamos colorama
#init(autoreset=True)



# Creamos el cursor
#cursor = conexion.cursor()

def iniciar_sistema():

    print("BIENVENIDO AL SISTEMA DE Menú del Restaurante")

# Bucle principal
while True:
    print("\nSelecciones una opcion: ")
    print("🍽️ 1. Agregar un plato")
    print("🍽️ 2. Eliminar un plato")
    print("🍽️ 3. Mostrar el menú")
    print("🍽️ 4. Salir del programa")

    #Entrada del usuario
    op = input("🍖 Ingrese la opcion deseada: \n")

    # Opcion 1: Agregar plato
    if op == "1":
        nuevo_plato = input("🍽️ Ingrese el nuevo plato a agregar: ").strip()
        if nuevo_plato:
            print(f"🍽️ Plato '{nuevo_plato}' agregado correctamente al menú.")
        else:
            print("⚠️ No puedo agregar un plato vacio.")
    elif op == "2":
        Eliminar_plato = input("🍽️ Ingrese el nombre del plato para eliminarlo: ").strip()
        if Eliminar_plato:
            print(f"️✖️ Plato '{Eliminar_plato}' Eliminado del menú.")
        else:
            print(f"✖️ El Plato '{Eliminar_plato}' no se encuentra en el menú. ")
    elif op == "3":
        platos = cursor.fetchall()

        if len(platos) == 0:
            print("📋 El menú está vacío. No hay platos registrados.")
        else:
            print("\n📋 Menú del Restaurante:\n")

            for plato in platos:
                print(f"{plato[0]}. {plato[1]}")
    elif op == "4":
        print("🤗 Gracias por el uso del programa. ¡Hasta Pronto!")
        break
    else:
        print("Opcion invalida. Por favor ingrese una opcion del 1 al 4. \n")

# Cerrar cursor
cursor.close()

# Cerrar conexion
#conexion.close()

# Ejecutar sistema
iniciar_sistema()



