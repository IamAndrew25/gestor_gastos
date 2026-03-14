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
                         6. Exportar los gastos acumulados en un archivo csv \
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
        print(f"{mostrar}")

    elif variable == 3:
        cate = input("Que categorita deseas filtar: ")
        rs = filtrar_por_categoria(cate)
        print(f"{rs}")   

    elif variable == 4:
        try: 
            eli = int(input("Que variable deseas eliminar: "))
            result = eliminar_gasto(eli)
            print(f"ELIMINADO")
        except ValueError:
            print(f"Ingresaste mal el producto a eliminar..")    

    elif variable == 5:
        resp = total_por_categoria()
        for i in resp:
            print(f"{i[0]}: {i[1]}")

    elif variable == 6:
        rep = exportar_csv()
        print(f"Gastos exportados a gastos.csv")


    elif variable == 7:
        print(f"Salida")
        break       
        

        


