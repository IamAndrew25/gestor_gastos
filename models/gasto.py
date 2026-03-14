class Gasto:
    def __init__(self, descripcion, monto, categoria, fecha):
        self.descripcion = descripcion
        self.monto = monto
        self.categoria = categoria
        self.fecha = fecha

    def __str__(self):
        return f"Descripcion: {self.descripcion} | Monto: {self.monto} |Categoria: {self.categoria} | Fecha: {self.fecha} "

