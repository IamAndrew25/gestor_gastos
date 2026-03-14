from  controllers.gasto_controller import *
from reports.exporter import exportar_csv
from models.gasto import Gasto
from  datetime import datetime

print("=== GESTOR DE GASTOS ===")

while True:
    variable = int(input(""" 
                         1. Agregar gasto \n
                         2. Ver todos los gastos \n
                         3. Filtrar por categoría \n
                         4. Eliminar gasto \n
                         5. Sumar total por categorias \n
                         6. Exportar los gastos acumulados en un archivo csv \n
                         7. Salir \n
                         Elige una opción: """))


    if variable == 1:
        try:
            descripcion = input("Descripcion: ")
            monto = float(input("Monto: "))
            categoria = input(  "Categoria: ")
            fecha = input(      "Fecha (YYYY-MM-DD): ")
            datetime.strptime(fecha, "%Y-%m-%d")
            gasto = Gasto(descripcion, monto, categoria, fecha)
            guardar_gasto(gasto)
            print(f"GASTO GUARDADO...")

        except ValueError:
            print(f"Escriba de nuevo, introduce el dato correcto..")
                       
    elif variable == 2:
        mostrar = obtener_todos()
        for i in mostrar:
            print(f"id: {i[0]} Monto: {i[1]} Categoria: {i[2]} Fecha: {i[3]} ")

    elif variable == 3:
        categoria = input("Que categorita deseas filtar: ")
        resultado = filtrar_por_categoria(categoria)
        for i in resultado:
            print(f"{i}")   

    elif variable == 4:
        try: 
            delete = int(input("Que variable deseas eliminar: "))
            result = eliminar_gasto(delete)
            print(f"ELIMINADO")
        except ValueError:
            print(f"Ingresaste mal el producto a eliminar..")    

    elif variable == 5:
        respuesta = total_por_categoria()
        for i in respuesta:
            print(f"{i[0]}: {i[1]}")

    elif variable == 6:
        exportar_csv()
        print(f"Gastos exportados a gastos.csv")


    elif variable == 7:
        print(f"Salida")
        break       
        

        


