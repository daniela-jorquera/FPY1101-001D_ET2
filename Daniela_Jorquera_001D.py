juegos = { # PRIMER DICCIONARIO
'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True,
'NovaStudio'],
'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False,
'BrightWorks'],
'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True,
'OrionGames'],
'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True,
'VelocityLab'],
'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False,
'GreenSeed'],
'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False,
'IronGate'],
}

inventario = { # SEGUNDO DICCIONARIO
'G001': [9990, 7], # PRECIO / STOCK
'G002': [19990, 0],
'G003': [42990, 3],
'G004': [14990, 5],
'G005': [17990, 9],
'G006': [39990, 2],
}

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingresa una de las opciones que desees ejecutar: "))
            if opcion < 1 or opcion > 6:
                print("Debe seleccionar una opción válida")
            else:
                return opcion
        except ValueError:
            print("Debe seleccionar una opción válida")

def stock_plataforma(codigo, juegos, inventario):
    if codigo == "" or codigo == " ":
        print("No puedes dejar vacíos ni espacios en blanco")
    elif codigo in juegos and codigo in inventario:
        datos = juegos[codigo]
        precio, stock = inventario[codigo]
        print(f"Titulo: {datos[0]}, Plataforma: {datos[1]}, Genero: {datos[2]}, Clasificacion: {datos[3]}, Multiplayer: {datos[4]},"
              f"Editor: {datos[5]}")
        print(f"Precio: {precio}, Stock: {stock}")
    else:
        print("Codigo no encontrado")
    
def busqueda_precio(precio_minimo, precio_maximo, juegos, inventario):
    resultado = []
    for codigo, datos in inventario.items():
        precio, stock = datos
        if precio_minimo <= precio <= precio_maximo and stock > 0:
            titulo = juegos[codigo][0]
            resultado.append(f"Titulo: {titulo}, Codigo: {codigo}")
    if resultado:
        print(resultado)
    else:
        print("no se pudieron encontrar resultados")

def actualizar_precio(codigo, nuevo_precio, inventario):
    if codigo not in inventario:
        return False
    elif codigo in inventario:
        inventario[codigo] = [nuevo_precio]
        print(inventario)
        return True
# ----------------------------------------------------------------------------------
def validar_nuevo_codigo(nuevo_codigo, juegos, inventario):
    if nuevo_codigo != "" and nuevo_codigo != " " and nuevo_codigo not in juegos and nuevo_codigo not in inventario:
        return True
    else:
        return False
    
def validar_nuevo_titulo(nuevo_titulo):
    if nuevo_titulo != "" and nuevo_titulo != " ":
        return True
    else:
        return False
    
def validar_nueva_plataforma(nueva_plataforma):
    if nueva_plataforma != "" and nueva_plataforma != " ":
        return True
    else:
        return False
    
def validar_nuevo_genero(nuevo_genero):
    if nuevo_genero != "" and nuevo_genero != " ":
        return True
    else:
        return False
    
def validar_nueva_clasificacion(nueva_clasificacion):
    if nueva_clasificacion != "E" or nueva_clasificacion != "T" or nueva_clasificacion != "M":
        return False
    else:
        return True
    
def validar_nuevo_multiplayer(nuevo_multiplayer):
    if nuevo_multiplayer == "s":
        return True
    elif nuevo_multiplayer == "n":
        return False
    
def validar_nuevo_editor(nuevo_editor):
    if nuevo_editor != "" and nuevo_editor != " ":
        return True
    else:
        return False
    
def validar_nuevo_precio(nuevo_precio):
    if nuevo_precio:
        return False
    else:
        return True
    
def validar_nuevo_stock(nuevo_stock):
    if nuevo_stock:
        return False
    else:
        return True

def eliminar_juego(codigo, inventario, juegos):
    if codigo in inventario and codigo in juegos:
        del inventario[codigo]
        del juegos[codigo]
        return True
    else:
        return False

def menu():
    while True:
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Stock por plataforma")
        print("2. Búsqueda de juegos por rango de precio")
        print("3. Actualizar precio de juego")
        print("4. Agregar juego")
        print("5. Eliminar juego")
        print("6. Salir")
        print("=====================================")

        opcion = leer_opcion()

        if opcion == 1:
            print("1. Stock por plataforma")
            codigo = input("Ingresa el codigo de la plataforma que deseas buscar: ").upper()
            stock_plataforma(codigo, juegos, inventario)

        elif opcion == 2:
            while True:
                try:
                    print("2. Búsqueda de juegos por rango de precio")
                    precio_minimo = int(input("Ingresa el rango mínimo de precio a buscar: "))
                    precio_maximo = int(input("Ingresa el rango máximo de precio a buscar: "))
                    if precio_minimo > precio_maximo:
                        print("El monto mínimo no puede exceder el monto máximo")
                    elif precio_maximo < 0:
                        print("No puedes ingresar numeros negativos")
                    else:
                        busqueda_precio(precio_minimo, precio_maximo, juegos, inventario)
                        break
                except ValueError:
                    print("Debe ingresar valores enteros")

        elif opcion == 3:
            print("3. Actualizar precio de juego")
            while True:
                codigo = input("Ingrese el codigo del juego del que desea actualizar el precio: ").upper()
                try:
                    nuevo_precio = int(input("Ingrese el nuevo precio a designar: "))
                    if nuevo_precio > 0:   
                        if actualizar_precio(codigo, nuevo_precio, inventario):
                            print("Precio actualizado")
                        else:
                         print("El codigo no existe")
                    else:
                        print("No puedes ingresar numeros negativos")
                except ValueError:
                    print("Solo puedes ingresar numeros enteros positivos")

        elif opcion == 4:
            print("4. Agregar juego")
            while True: 
                nuevo_codigo = input("Ingrese el nuevo codigo: ").upper()
                if validar_nuevo_codigo(nuevo_codigo, inventario, juegos):
                    print("Codigo aadido exitosamente")
                else:
                    print("Error, asegurate de no tener vacíos o solo espacios en blanco")
                    continue

                nuevo_titulo = input("Ingresa el nuevo titulo: ").capitalize()
                if validar_nuevo_titulo(nuevo_titulo):
                    print("Titulo añadido exitosamente")
                else:
                    print("Error, asegurate de no tener vacíos o solo espacios en blanco")
                    continue

                nueva_plataforma = input("Ingresa la nueva plataforma: ")
                if validar_nueva_plataforma(nueva_plataforma):
                    print("Nueva plataforma añadida exitosamente")
                else:
                    print("Error, asegurate de no tener vacíos o solo espacios en blanco")
                    continue


                nuevo_genero = input("Ingresa el nuevo genero: ")
                if validar_nuevo_genero(nuevo_genero):
                    print("Nuevo genero añadido exitosamente")
                else:
                    print("Error, asegurate de no tener vacíos o solo espacios en blanco")
                    continue


                nueva_clasificacion = input("Ingresa la nueva clasificacion (E/T/M): ").upper()
                if not validar_nueva_clasificacion(nueva_clasificacion):
                    print("Nueva clasificación añadida exitosamente")
                else:
                    print("Error, asegúrate de que la claisficación sea E / T / M")
                    continue


                nuevo_multiplayer = input("¿Quieres agregar multiplayer? (s/n): ").lower()
                if validar_nuevo_multiplayer(nuevo_multiplayer):
                    print("Multiplayer añadido exitosamente")
                else:
                    print("No se a añadido multiplayer")
                    continue


                nuevo_editor = input("Ingresa el nuevo editor: ").capitalize()
                if validar_nuevo_editor(nuevo_editor):
                    print("Editor añadido exitosamente")
                else:
                    print("Error, asegurate de no tener vacíos o solo espacios en blanco")
                    continue

                try: 
                    nuevo_precio = int(input("Ingresa el nuevo precio del videojuego: "))
                    if nuevo_precio < 0:
                        print("No puedes ingresar numeros negativos")
                    else:
                        if not validar_nuevo_precio(nuevo_precio):
                            print("Nuevo precio añadido con exito")
                        else:
                            print("Error, asegurate de ingresar numeros enteros positivos")
                            continue
                except ValueError:
                    print("Solo puedes ingresar numeros enteros positivos")
                    continue

                try:
                    nuevo_stock = int(input("Ingresa el nuevo stock del videojuego: "))
                    if nuevo_stock < 0:
                        print("No puedes ingresar numeros negativos")
                    else:
                        if not validar_nuevo_stock(nuevo_stock):
                            print("Nuevo stock añadido correctamente")
                            continue
                        else:
                            print("Error, asrgurate de ingresar numeros enteros positivos")
                            continue
                except ValueError:
                    print("Solo puedes ingresar numeros enteros positivos")
                    break

        elif opcion == 5:
            print("Eliminar juego")
            codigo = input("Ingresa el codigo del juego que deseas eliminar: ")
            if eliminar_juego(codigo, inventario, juegos):
                print("Juego eliminado exitosamente")
            else:
                print("El codigo no existe")


        elif opcion == 6:
            print("6. Salir")
            print("Programa finalizado")
            break
        else:
            print("Debe seleccionar una opción válida")

menu()
            


