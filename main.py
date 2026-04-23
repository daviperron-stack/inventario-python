from inventario_db import crear_tabla
from funciones import (
    agregar_producto,
    mostrar_todos,
    buscar_producto,
    eliminar_producto,
    actualizar_producto,
    reporte_cantidad
)


from colorama import init, Fore, Style

# Inicializar colorama
init(autoreset=True)

# ======================================================================================
# FUNCIÓN: Menú principal
# ======================================================================================
def menu_principal():

    crear_tabla()  # Crea db si no existe

    print(Fore.CYAN + Style.BRIGHT + "\nBIENVENIDOS A MOTCOM\n")

    menu = f"""
            {Fore.MAGENTA}{Style.BRIGHT}*** Menú de opciones ***{Style.RESET_ALL}
            {Fore.YELLOW}1. Agregar producto
            2. Mostrar todos los productos
            3. Buscar producto
            4. Eliminar producto
            5. Actualizar producto
            6. Reporte por cantidad
            7. Salir
            {Fore.MAGENTA}*****************************{Style.RESET_ALL}
            """

    try:
        while True:
            print(menu)
            opcion = input(Fore.GREEN + "Seleccione una opción (1-7): ")

            match opcion:
                case "1": agregar_producto()
                case "2": mostrar_todos()
                case "3": buscar_producto()
                case "4": eliminar_producto()
                case "5": actualizar_producto()
                case "6": reporte_cantidad()
                case "7":
                    print(Fore.CYAN + "\nSaliendo del programa...")
                    break
                case _:
                    print(Fore.RED + "\nOpción incorrecta. Intente nuevamente.")

    except KeyboardInterrupt:
        print(Fore.RED + '\n\nPrograma interrumpido por el usuario. Saliendo de manera segura...')

    finally:
        print(Fore.CYAN + "\nGracias por usar MOTCOM.")

# ======================================================================================
# EJECUTAR PROGRAMA
# ======================================================================================
if __name__ == "__main__":
    crear_tabla()
    print("Base de datos creada correctamente.")
    menu_principal()
