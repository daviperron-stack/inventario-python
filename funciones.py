from inventario_db import obtener_conexion
from colorama import Fore, Style

# ---------------------------------------------------------
# FUNCIÓN: Mostrar tabla
# ---------------------------------------------------------
def mostrar_tabla(filas, titulo="Resultados"):
    print(f"\n{Fore.CYAN}{Style.BRIGHT}{titulo}{Style.RESET_ALL}")
    print(Fore.CYAN + "-" * 75)

    print(f"{Fore.CYAN}{Style.BRIGHT}"
          f"{'ID':<5} {'Nombre':<20} {'Cantidad':<10} {'Precio':<10} {'Categoría':<15}"
          f"{Style.RESET_ALL}")
    
    print(Fore.CYAN + "-" * 75)

    for fila in filas:
        id_, nombre, desc, cantidad, precio, categoria = fila
        categoria = categoria if categoria else "-"
        print(f"{Fore.WHITE}{id_:<5} {nombre:<20} {cantidad:<10} $ {precio:<10.2f} {categoria:<15}")

    print(Fore.CYAN + "-" * 75)

#===================================== CRUD ====================================================

# ---------------------------------------------------------
# FUNCIÓN: Agregar producto
# ---------------------------------------------------------
def agregar_producto():
    try:
        print(Fore.CYAN + "\nAGREGAR PRODUCTO" + Style.RESET_ALL)

        nombre = input(Fore.GREEN + "Nombre: " + Fore.WHITE).strip().title()
        while not nombre:
            nombre = input(Fore.YELLOW + "El nombre no puede estar vacío. Intente nuevamente: " + Fore.WHITE).strip().title()

        descripcion = input(Fore.GREEN + "Descripción: " + Fore.WHITE).strip()

        while True:
            cantidad = input(Fore.GREEN + "Cantidad: " + Fore.WHITE).strip()
            if cantidad.isdigit():
                cantidad = int(cantidad)
                break
            print(Fore.RED + "Cantidad inválida." + Style.RESET_ALL)

        while True:
            precio = input(Fore.GREEN + "Precio: " + Fore.WHITE).strip()
            try:
                precio = float(precio)
                break
            except ValueError:
                print(Fore.RED + "Precio inválido. Debe ingrear un numero!" + Style.RESET_ALL)

        categoria = input(Fore.GREEN + "Categoría: " + Fore.WHITE).strip().title()

        con = obtener_conexion()
        cur = con.cursor()

        cur.execute("""
            INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
            VALUES (?, ?, ?, ?, ?)
        """, (nombre, descripcion, cantidad, precio, categoria))

        con.commit()
        con.close()

        print(Fore.GREEN + f"\n✓ Producto '{nombre}' agregado correctamente." + Style.RESET_ALL)

    except Exception as e:
        print(Fore.RED + f"ERROR: {e}" + Style.RESET_ALL)


# ---------------------------------------------------------
# FUNCIÓN: Mostrar todos los productos
# ---------------------------------------------------------
def mostrar_todos():
    try:
        con = obtener_conexion()
        cur = con.cursor()

        cur.execute("SELECT * FROM productos")
        filas = cur.fetchall()
        con.close()

        if filas:
            mostrar_tabla(filas, "PRODUCTOS EN EL INVENTARIO")
        else:
            print(Fore.YELLOW + "\nNo hay productos cargados." + Style.RESET_ALL)

    except Exception as e:
        print(Fore.RED + f"ERROR: {e}" + Style.RESET_ALL)


# ---------------------------------------------------------
# FUNCIÓN: Buscar producto
# ---------------------------------------------------------
def buscar_producto():
    try:
        texto = input(Fore.GREEN + "\nIngrese texto a buscar: " + Fore.WHITE).strip().lower()
        while not texto:
            texto = input(Fore.YELLOW + "El texto no puede estar vacío: " + Fore.WHITE).strip().lower()

        con = obtener_conexion()
        cur = con.cursor()

        cur.execute("SELECT * FROM productos WHERE LOWER(nombre) LIKE ?", (f"%{texto}%",))
        filas = cur.fetchall()
        con.close()

        if filas:
            mostrar_tabla(filas, "RESULTADOS DE BÚSQUEDA")
        else:
            print(Fore.YELLOW + f"\nNo se encontraron productos que coincidan con '{texto}'." + Style.RESET_ALL)

    except Exception as e:
        print(Fore.RED + f"ERROR: {e}" + Style.RESET_ALL)


# ---------------------------------------------------------
# FUNCIÓN: Eliminar producto
# ---------------------------------------------------------
def eliminar_producto():
    try:
        mostrar_todos()

        id_prod = input(Fore.GREEN + "\nIngrese el ID del producto a eliminar: " + Fore.WHITE).strip()
        if not id_prod.isdigit():
            print(Fore.RED + "ID inválido." + Style.RESET_ALL)
            return

        id_prod = int(id_prod)

        con = obtener_conexion()
        cur = con.cursor()

        cur.execute("SELECT * FROM productos WHERE id = ?", (id_prod,))
        fila = cur.fetchone()

        if not fila:
            print(Fore.YELLOW + "No existe un producto con ese ID." + Style.RESET_ALL)
            con.close()
            return

        confirm = input(Fore.YELLOW + f"¿Eliminar '{fila[1]}'? (S/N): " + Fore.WHITE).lower()
        if confirm != "s":
            print(Fore.CYAN + "Operación cancelada." + Style.RESET_ALL)
            con.close()
            return

        cur.execute("DELETE FROM productos WHERE id = ?", (id_prod,))
        con.commit()
        con.close()

        print(Fore.GREEN + "\n✓ Producto eliminado correctamente." + Style.RESET_ALL)

    except Exception as e:
        print(Fore.RED + f"ERROR: {e}" + Style.RESET_ALL)


# ---------------------------------------------------------
# FUNCIÓN: Actualizar producto
# ---------------------------------------------------------
def actualizar_producto():
    try:
        mostrar_todos()

        id_prod = input(Fore.GREEN + "\nIngrese el ID del producto a actualizar: " + Fore.WHITE).strip()
        if not id_prod.isdigit():
            print(Fore.RED + "ID inválido." + Style.RESET_ALL)
            return

        id_prod = int(id_prod)

        con = obtener_conexion()
        cur = con.cursor()

        cur.execute("SELECT * FROM productos WHERE id = ?", (id_prod,))
        fila = cur.fetchone()

        if not fila:
            print(Fore.YELLOW + "No existe un producto con ese ID." + Style.RESET_ALL)
            con.close()
            return

        print(Fore.CYAN + "\nDeje vacío para mantener el valor existente.\n" + Style.RESET_ALL)

        nuevo_nombre = input(Fore.GREEN + f"Nombre ({fila[1]}): " + Fore.WHITE).title().strip() or fila[1]
        nueva_desc = input(Fore.GREEN + f"Descripción ({fila[2]}): " + Fore.WHITE).strip() or fila[2]

        cantidad_val = input(Fore.GREEN + f"Cantidad ({fila[3]}): " + Fore.WHITE).strip()
        cantidad_val = int(cantidad_val) if cantidad_val.isdigit() else fila[3]

        precio_val = input(Fore.GREEN + f"Precio (${fila[4]}): " + Fore.WHITE).strip()
        try:
            precio_val = float(precio_val) if precio_val else fila[4]
        except ValueError:
            print(Fore.YELLOW + "Precio inválido. Manteniendo el valor actual." + Style.RESET_ALL)
            precio_val = fila[4]

        nueva_cat = input(Fore.GREEN + f"Categoría ({fila[5]}): " + Fore.WHITE).title().strip() or fila[5]

        cur.execute("""
            UPDATE productos
            SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ?
            WHERE id = ?
        """, (nuevo_nombre, nueva_desc, cantidad_val, precio_val, nueva_cat, id_prod))

        con.commit()
        con.close()

        print(Fore.GREEN + "\n✓ Producto actualizado correctamente." + Style.RESET_ALL)

    except Exception as e:
        print(Fore.RED + f"ERROR: {e}" + Style.RESET_ALL)


# ---------------------------------------------------------
# FUNCIÓN: Reporte por límite de cantidad
# ---------------------------------------------------------
def reporte_cantidad():
    try:
        limite = input(Fore.GREEN + "\nMostrar productos con cantidad ≤: " + Fore.WHITE).strip()

        if not limite.isdigit():
            print(Fore.RED + "Debe ingresar un número válido." + Style.RESET_ALL)
            return

        limite = int(limite)

        con = obtener_conexion()
        cur = con.cursor()

        cur.execute("SELECT * FROM productos WHERE cantidad <= ?", (limite,))
        filas = cur.fetchall()
        con.close()

        if filas:
            mostrar_tabla(filas, f"PRODUCTOS CON CANTIDAD ≤ {limite}")
        else:
            print(Fore.YELLOW + "\nNo hay productos que cumplan esa condición." + Style.RESET_ALL)

    except Exception as e:
        print(Fore.RED + f"ERROR: {e}" + Style.RESET_ALL)
