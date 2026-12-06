
#funcion del menu
def mostrar_menu():
    print(
        "========================================\n"
        "   MIBOLSILLO - MI PRESUPUESTO\n"
        "========================================\n"
        "1. Registrar gasto\n"
        "2. Listar gastos\n"
        "3. Ver total gastado\n"
        "4. Salir\n"
        "========================================\n"
        "Seleccione una opción: "
    )

# Lista compartida por las funcionalidades del programa.
gastos = []

def registrar_gasto():
    descripcion = input("Ingrese la descripcion del gasto: ").strip()
    categoria = input("Ingrese la categoria del gasto: ").strip()

    while True:
        try:
            valor = float(input("Ingrese el valor del gasto: "))
            if valor <= 0:
                raise ValueError
            break
        except ValueError:
            print("El valor debe ser un numero mayor que cero.")

    gasto = {
        "descripcion": descripcion,
        "categoria": categoria,
        "valor": valor,
    }
    gastos.append(gasto)
    print("Gasto registrado correctamente.")


while True:
    mostrar_menu()
    try:
        opcion=int(input("\n ingrese una opcion: "))
        if opcion < 1 or opcion > 4:
            raise ValueError
        else:
            match opcion:
                case 1:
                    registrar_gasto()
                case 2:
                    pass
                case 3:
                    pass
                case 4:
                    print("\nvuelve pronto")
                    break
                
    except ValueError:
        print("\n valor ingresado es invalido")
