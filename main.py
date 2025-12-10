from utils.validaciones import *
from utils import db_manager
import sys

def mostrar_tabla(productos):
    """
    Muestra los productos en la consola.
    Args:
        productos: Lista de tuplas con los productos. 
            Cada tupla tiene la forma (id, nombre, descripcion, cantidad, precio, categoria).
    Muestra:
        Una tabla con encabezados ID, Nombre, Categoría, Precio y Cantidad.
        Si no hay productos, imprime un mensaje indicando que no se encontraron.
    """
    if not productos:
        print("⚠️ No se encontraron productos.⚠️")
        return

    # Encabezado
    print(f"🛒{'ID':<5} {'Nombre':<20} {'Categoría':<15} {'Precio':<10} {'Cantidad':<10}🛒")
    print("-" * 60)
    # Filas ordenadas:
    for producto in productos:
        #categoria puede dar error si es None, asi que cambiamos por esto:
        categoria = producto[5] if producto[5] else ""
        print(
            f"{producto[0]:<5} "
            f"{producto[1][:18]:<20} "
            f"{categoria[:13]:<15} "
            f"${producto[4]:<9.2f} "
            f"{producto[3]:<10}"
        )

def menu_registrar():
    imprimir_titulo("💡Registrar nuevo producto💡")
    """
    Menú para registrar un nuevo producto.
    Solicita al usuario ingresar nombre, descripción, categoría, cantidad y precio.
    Llama a la función registrar_producto de db_manager y muestra un mensaje de éxito o error.
    """
    
    nombre= val_input_str("Ingrese el nombre del producto: ")
    descripcion = input("Ingrese una breve descripcion(opcional): ")
    categoria = val_input_str ("Ingrese la categoria: ")
    cantidad= val_input_int("cantidad inicial: ")
    precio = val_input_float("precio unitario: ")
    
    if db_manager.registrar_producto(nombre, descripcion, cantidad, precio, categoria):
        imprimir_exito("✔️ Producto registrado correctamente.")

def menu_mostrar():
    """
    Menú para mostrar todos los productos registrados en la base de datos.
    Llama a la función obtener_productos de db_manager y luego mostrar_tabla.
    """
    imprimir_titulo("📊 Lista de productos 📊")
    productos= db_manager.obtener_productos()
    mostrar_tabla(productos)

def menu_actualizar():
    """
    Menú para actualizar un producto existente.
    Muestra la lista de productos, solicita el ID del producto a modificar y permite editar sus campos.
    """
    imprimir_titulo("🏷️ Actualizar producto 🏷️")
    menu_mostrar()
    producto_id = val_input_int("Ingrese el ID del producto que quiere modificar")
    producto_actual = db_manager.buscar_producto_id(producto_id)
    if not producto_actual:
        imprimir_error("✖️ Producto no encontrado.")
        return

    print(f"Editando: {producto_actual[1]}")
    print("Deje vacío el campo que no desea modificar.")

    nuevo_nombre = input(f"Nombre [{producto_actual[1]}]: ").strip() or producto_actual[1]
    nueva_desc = input(f"Descripción [{producto_actual[2]}]: ").strip() or producto_actual[2]
    nueva_cat = input(f"Categoría [{producto_actual[5]}]: ").strip() or producto_actual[5]
   
    cant_str = input(f"Cantidad [{producto_actual[3]}]: ").strip()
    nueva_cant=int (cant_str) if cant_str.isdigit() else producto_actual[3]
        
    precio_str = input(f"Precio [{producto_actual[4]}]:").strip()    
    nuevo_precio = float(precio_str) if precio_str else producto_actual[4]
    
    if db_manager.actualizar_producto(producto_id, nuevo_nombre, nueva_desc, nueva_cant, nuevo_precio, nueva_cat):
        imprimir_exito("📌Producto actualizado.")
    else:
        imprimir_error("✖️ no se pudo actualizar")

def menu_eliminar():
    """
    Menú para eliminar un producto por ID.
    Muestra la lista de productos, solicita el id a eliminar y pide una confirmación.
    """
    imprimir_titulo("❌ Eliminar producto ❌")
    menu_mostrar() # Muestra el menu para que se vea el id que se esta aligiendo
    
    producto_id = val_input_int("ID del producto a eliminar")
    
    #Realizar confirmacion verificando que la respuesta sea s o n
    while True:
        confirm = input(f"¿Está seguro que desea eliminar el ID {producto_id}? (s/n): ").lower()
        if confirm in ("s", "n"):
            break
        imprimir_error("✖️ Opción inválida. Ingrese 's' o 'n'.")
        
    if confirm == "s":
        if db_manager.eliminar_producto(producto_id):
            imprimir_exito("☑️ Producto eliminado exitosamente")
        else:
            imprimir_error("ℹ️ No se encontró el ID.")
    else:
        print("✖️ Operación cancelada.")

def menu_buscar():
    """
    Menú para buscar productos.
    Permite buscar por ID o por nombre o categoría.
    Muestra los resultados en una tabla.
    """
    imprimir_titulo ("🔍 Busqueda de Productos 🔍")
    print ("1.- Buscar por ID")
    print ("2.- Buscar por nombre o categoria")
    opcion = input("Opcion: ")
    
    if opcion =="1":
        producto_id = val_input_int("ID")
        res = db_manager.buscar_producto_id(producto_id)
        if res:
            mostrar_tabla([res])
        else:
            imprimir_error("ℹ️ No se encontro el IDℹ")
    elif opcion =="2":
        termino = val_input_str("🔍 Ingrese nombre o categoria a buscar: ")
        res=db_manager.buscar_producto_texto(termino)
        mostrar_tabla(res)
    else:
        imprimir_error ("✖️ Opcion no valida")

def menu_reporte ():
    """
    Menú para generar un reporte de productos con bajo stock.
    Solicita al usuario un límite de cantidad y muestra los productos que están por debajo o igual a ese límite.
    """
    imprimir_titulo("🟢🟡🔴 Reporte: Bajo Stock 🟢🟡🔴")
    limite= val_input_int("Ingrese el limite de cantidad para el reporte: ")
    res= db_manager.reporte_bajo_stock(limite)
    if res:
        imprimir_exito(f"🔴 Se encontraron {len(res)} productos con stock <={limite} 🔴")
        mostrar_tabla(res)
    else: 
        imprimir_exito("🟢 Los productos se encuentran sobre el limite de stock. 🟢")

#PROXIMAMENTE: "EL PRODUCTO ESTA CERCA DEL LIMITE" JAJA

def main ():
    """
    Función principal del programa.
    Inicializa la base de datos y muestra el menú principal de gestión del inventario en bucle hasta que el ususario decida cerrarlo.
    """
    #Esto se asegura que la db existe
    db_manager.inicializar_db()
    
    while True:
        print("📝 Gestion del inventario 📝")
        print("1.- Registrar producto")
        print("2.- Mostrar todo")
        print("3.- Actualizar producto")
        print("4.- Eliminar producto")
        print("5.- Buscar producto")
        print("6.- Reporte de Bajo stock")
        print("7.- Salir")
        
        opcion =input("Seleccione una opcion: ")
        
        if opcion == "1":
            menu_registrar()
        elif opcion == "2":
            menu_mostrar()
        elif opcion == "3":
            menu_actualizar()
        elif opcion == "4":
            menu_eliminar()
        elif opcion == "5":
            menu_buscar()
        elif opcion == "6":
            menu_reporte()
        elif opcion == "7":
            print(f"{Fore.CYAN}{Style.BRIGHT}🌟 Hasta pronto 🌟{Style.RESET_ALL}")
            sys.exit()
        else:
            imprimir_error("✖️ Opcion invalida, porfavor intente nuevamente")

if __name__== "__main__":
    main()
    