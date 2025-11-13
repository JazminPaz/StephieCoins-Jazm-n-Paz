class Beneficios():
    def __init__(self, beneficio, precio, descripcion, alumno, profesor):
        self.beneficio = beneficio
        self.precio = precio
        self.descripcion = descripcion
        self.alumno = alumno
        self.profesor = profesor 


class CambiarFecha(Beneficios):
     def __init__(self,beneficio, precio, descripcion, alumno, profesor, fechaPrevia, nuevaFecha):
        super().__init__ (beneficio, precio, descripcion, alumno, profesor)
        self.fechaPrevia = fechaPrevia
        self.nuevaFecha = nuevaFecha 

class PuntosExtra(Beneficios):
    def __init__(self,beneficio, precio, descripcion, alumno, profesor, cantidad):
        super().__init__ (beneficio, precio, descripcion, alumno, profesor)
        self.cantidad = cantidad 

class Tutorias(Beneficios):
    def __init__(self,beneficio, precio, descripcion, alumno, profesor, fechaTutoria):
        super().__init__ (beneficio, precio, descripcion, alumno, profesor)
        self.fechaTutoria = fechaTutoria 