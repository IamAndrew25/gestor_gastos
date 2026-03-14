from database.conexion import get_connection
from models.gasto import Gasto

def guardar_gasto(gasto):
    obt = get_connection()
    cursor = obt.cursor()
    cursor.execute("""
    INSERT INTO gastos (descripcion, monto, categoria, fecha)
    VALUES (%s, %s, %s, %s)
    """, (gasto.descripcion, gasto.monto, gasto.categoria, gasto.fecha))
    obt.commit()
    obt.close()
    
def obtener_todos():
    c_bs = get_connection()
    cursor = c_bs.cursor()
    cursor.execute("SELECT * FROM gastos")
    resultado = cursor.fetchall()
    c_bs.close()
    return resultado

def eliminar_gasto(id):
    conection = get_connection()
    cursor = conection.cursor()
    cursor.execute("DELETE FROM gastos WHERE id=%s", (id,))
    conection.commit()
    conection.close()

def filtrar_por_categoria(categoria):
    cn = get_connection()
    cursor = cn.cursor()
    cursor.execute("SELECT * FROM gastos WHERE categoria = %s", (categoria,))
    resultado = cursor.fetchall()
    cn.close()
    return resultado


def total_por_categoria():
    cnn = get_connection()
    cursor = cnn.cursor()
    cursor.execute("SELECT categoria, SUM(monto) FROM gastos GROUP BY categoria")
    result = cursor.fetchall()
    cnn.close()
    return result

    
