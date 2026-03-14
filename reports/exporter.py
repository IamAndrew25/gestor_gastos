from controllers.gasto_controller import *
import pandas as pd

def exportar_csv():
    obt = obtener_todos()
    dato = pd.DataFrame(obt, columns=["id", "descripcion", "monto", "categoria", "fecha"])
    dato.to_csv("gastos.csv", index=False)



