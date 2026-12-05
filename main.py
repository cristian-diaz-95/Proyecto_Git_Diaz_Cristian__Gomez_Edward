
#funcion del menu
def mostrar_menu():
    print(
        "========================================\n"
        "   MIBOLSILLO - FONDO DE EMPLEADOS UNIDOS\n"
        "========================================\n"
        "1. Registrar gasto\n"
        "2. Listar gastos\n"
        "3. Ver total gastado\n"
        "4. Salir\n"
        "========================================\n"
        "Seleccione una opción: "
    )

while True:
    mostrar_menu()
    try:
        opcion=int(input("\n ingrese una opcion: "))
        if opcion < 1 or opcion > 4:
            raise ValueError
        else:
            match opcion:
                case 1:
                    pass
                case 2:
                    pass
                case 3:
                    pass
                case 4:
                    print("\nvuelve pronto")
                    break
                
    except ValueError:
        print("\n valor ingresado es invalido")