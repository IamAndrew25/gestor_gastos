from database.conexion import get_connection
from models.gasto import Gasto

def guardar_gasto(gasto):
    conexion = get_connection()
    cursor = conexion.cursor()
    cursor.execute("""
    INSERT INTO gastos (descripcion, monto, categoria, fecha)
    VALUES (%s, %s, %s, %s)
    """, (gasto.descripcion, gasto.monto, gasto.categoria, gasto.fecha))
    conexion.commit()
    conexion.close()
    
def obtener_todos():
    conexion = get_connection()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM gastos")
    resultado = cursor.fetchall()
    conexion.close()
    return resultado

def eliminar_gasto(id):
    conexion = get_connection()
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM gastos WHERE id=%s", (id,))
    conexion.commit()
    conexion.close()

def filtrar_por_categoria(categoria):
    conexion = get_connection()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM gastos WHERE categoria = %s", (categoria,))
    resultado = cursor.fetchall()
    conexion.close()
    return resultado


def total_por_categoria():
    conexion = get_connection()
    cursor = conexion.cursor()
    cursor.execute("SELECT categoria, SUM(monto) FROM gastos GROUP BY categoria")
    resultado = cursor.fetchall()
    conexion.close()
    return resultado

    
