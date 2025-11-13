import entidades

class Tareas(): 
    def __init__(self, valor, consigna, fechaLimite, criteriosDeEvaluacion, descripcion):
        self.valor = valor
        self.consigna = consigna
        self.fechaLimite = fechaLimite
        self.criteriosDeEvaluacion = criteriosDeEvaluacion 
        self.descripcion = descripcion
        self.entrega=False
        self.aprobado=False

class trabajoPractico(Tareas):
    def __init__(self,consigna,fechaEntrega,criterioEvaluacion):
        descripcion = "Trabajo Practico"
        valor = 200
        super().__init__(valor,descripcion,consigna,fechaEntrega,criterioEvaluacion)
        
class proyectoExtra(Tareas):
        def __init__(self,consigna,fechaEntrega,criterioEvaluacion):
            descripcion = "Proyecto Extra"
            valor = 1000
            super().__init__(valor,descripcion,consigna,fechaEntrega,criterioEvaluacion)
