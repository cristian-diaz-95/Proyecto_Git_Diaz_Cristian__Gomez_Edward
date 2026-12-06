
#funcion del menu
def mostrar_menu():
    print(
        "========================================\n"
        "   MIBOLSILLO - CONTROL DE GASTOS\n"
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

def listar_gastos():
    if not gastos:
        print("No hay gastos registrados.")
        return

    print("\nGastos registrados:")
    for numero, gasto in enumerate(gastos, start=1):
        print(
            f"{numero}. {gasto['descripcion']} | "
            f"{gasto['categoria']} | ${gasto['valor']:,.2f}"
        )

def mostrar_total():
    total = -sum(gasto["valor"] for gasto in gastos)
    print(f"\nGastos registrados: {len(gastos)}")
    print(f"Total gastado: ${total:,.2f}")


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
                    listar_gastos()
                case 3:
                    mostrar_total()
                case 4:
                    print("\nvuelve pronto")
                    break
                
    except ValueError:
        print("\n valor ingresado es invalido")
