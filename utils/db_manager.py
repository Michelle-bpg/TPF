import sqlite3
from utils.validaciones import *
from utils.config import DB_NAME, TABLE_NAME

def conectar_db():
    """Conecta a la base de datos y devuelve la conexión."""
    return sqlite3.connect(DB_NAME)

def inicializar_db():
    """Crea la tabla principal si no existe."""
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            sql = f'''
            CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT,
                cantidad INTEGER NOT NULL,
                precio REAL NOT NULL,
                categoria TEXT
            );'''
            cursor.execute(sql)
            conn.commit()
    except sqlite3.Error as e:
        imprimir_error(f"Error al iniciar la base de datos: {e}")

def registrar_producto(nombre, descripcion, cantidad, precio, categoria):
    """
    Registra un producto en la base de datos.
    Args:
        nombre (str): Nombre del producto.
        descripcion (str): Descripción opcional.
        cantidad (int): Cantidad inicial.
        precio (float): Precio unitario.
        categoria (str): Categoría del producto.
    Return:
        bool: True si el registro fue exitoso, False si hay error.
    """
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute(
                f'''
                INSERT INTO {TABLE_NAME} (nombre, descripcion, cantidad, precio, categoria)
                VALUES (?, ?, ?, ?, ?)
                ''',
                (nombre, descripcion, cantidad, precio, categoria))
            conn.commit()
            return True

    except sqlite3.Error as e:
        imprimir_error(f"⚠️ Error al registrar el producto: {e} ⚠️")
        return False

def obtener_productos():
    """
    Obtiene todos los productos de la base de datos.
    Return:
        Tupla: Lista de productos ordenados por id.
    """
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT * FROM {TABLE_NAME}")
            return cursor.fetchall()
    except sqlite3.Error as e:
        imprimir_error(f"⚠️ Error al buscar productos: {e} ⚠️")
        return None

def buscar_producto_id(producto_id):
    """"
    Busca un producto exacto por su ID.
    Args:
        producto_id (int): ID a buscar.
    Return:
        tuple or None: El producto encontrado, o None si no existe.
    """
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT * FROM {TABLE_NAME} WHERE id = ?", (producto_id,))
            return cursor.fetchone()
    except sqlite3.Error as e:
        imprimir_error(f"⚠️ Error al buscar producto: {e} ⚠️")
        return None

def buscar_producto_texto(texto):
    """
    Busca productos con nombre o categoría que tengan un texto dado por el usuiario.
    Args:
        texto (str): Texto a comparar (parcial o completo).
    Return:
        Tupla: Coincidencias encontradas.
    """
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            query= f"SELECT * FROM {TABLE_NAME} WHERE nombre LIKE ? OR categoria LIKE ? "
            cursor.execute(query, (f"%{texto}%",f"%{texto}%"))
            return cursor.fetchall()  
    except sqlite3.Error as e:
        imprimir_error(f"⚠️ Error al buscar producto por nombre: {e} ⚠️")
        return None

def actualizar_producto(producto_id, nombre, descripcion, cantidad, precio, categoria):
    """
    Actualiza un producto existente por idID.
    Args:
        producto_id (int): id del producto a actualizar.
        nombre (str): Nuevo nombre.
        descripcion (str): Nueva descripción.
        cantidad (int): Nueva cantidad.
        precio (float): Nuevo precio.
        categoria (str): Nueva categoría.
    Return:
        bool: True si la actualización fue exitoa, False si hubo error o no encontró el id.
    """
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            sql = f"""UPDATE {TABLE_NAME} 
                        SET nombre=?, descripcion=?, cantidad=?, precio=?, categoria=? 
                        WHERE id=?"""
            cursor.execute(sql, (nombre, descripcion, cantidad, precio, categoria, producto_id))
            if cursor.rowcount>0:
                conn.commit()
                return True
            else:
                return False
    except sqlite3.Error as e:
        imprimir_error(f"⚠️ Error al actualizar producto: {e} ⚠️")
        return False

def eliminar_producto(producto_id):
    """
    Elimina un producto de la base de datos por id.
    Args:
        producto_id (int): id del producto a eliminar.
    Return:
        bool: True si se elimino o False si no se encontro el id o tira error.
    """
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute(f"DELETE FROM {TABLE_NAME} WHERE id = ?", (producto_id,))
            if cursor.rowcount > 0:
                conn.commit()
                return True
            else:
                return False
    
    except sqlite3.Error as e:
        imprimir_error(f"⚠️ Error al eliminar producto: {e} ⚠️")
        return False
    
def reporte_bajo_stock(limite):
    """
    Retorna productos con cantidad igual o inferior a un límite dado.
    Args:
        limite (int): Cantidad máxima permitida.
    Return:
        Tupla: Productos con stock por debajo o igual al límite.
    """
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT * FROM {TABLE_NAME} WHERE cantidad <= ?", (limite,))
            return cursor.fetchall()
    except sqlite3.Error as e:
        imprimir_error(f"⚠️ Error al generar reporte: {e} ⚠️")
        return []