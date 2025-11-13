from tareas import trabajoPractico
from tareas import Tareas 
from mailAutomation import EmailSender 

class Usuario():
    def __init__(self, id, nombre, apellido, password, correo, edad):
        self.id = id
        self.nombre = nombre
        self.apellido= apellido
        self.password = password
        self.correo = correo
        self.edad = edad 

class Estudiante(Usuario):    
    def __init__(self, id, nombre, apellido, password, correo, edad, curso, legajo, coins):
        super().__init__(id, nombre, apellido, password, correo, edad)
        self.curso = curso
        self.legajo = legajo
        self.coin = coins 
        self.Tareas = []
        self.beneficios = []
    def entregarTarea(self,tarea):
        for t in self.Tareas:
            if t == tarea:
                t.entrega = True 
                print(f"Tarea '{t.descripcion}' entregada correctamente.")

    def checkearTareas(self):
        if not self.Tareas:
            print("No tienes tareas asignadas.")
        else:
            for t in self.Tareas:
                estado = "Aprobada" if t.aprobado else "Pendiente"
                entrega = "Entregada" if t.entrega else "No entregada"
                print(f"Tarea: {t.descripcionn} | Estado: {estado} | Entrega: {entrega}")
    def canjearBeneficio(self, beneficio):
        profesor = beneficio.profesor
        if self.coins >= beneficio.precio:
            self.coins -= beneficio.precio
            self.beneficios.append(beneficio)
            print(f"Canjeaste el beneficio '{beneficio.beneficio}' correctamente.")

            # Notificar al profesor
            correo = EmailSender(profesor.correo, profesor.password)
            correo.enviar_mail(
                destinatario=profesor.correo,
                asunto="Un estudiante canjeó un beneficio",
                mensaje=f"{self.nombre} {self.apellido} canjeó el beneficio '{beneficio.beneficio}'."
            )
        else:
            print("No tienes suficientes monedas para este beneficio.")
    def verMisBeneficios(self):
        if not self.beneficios:
            print("Todavía no canjeaste ningún beneficio.")
        else:
            print("Tus beneficios canjeados:")
            for b in self.beneficios:
                print(f"- {b.beneficio} (Costo: {b.precio})")

class Profesor(Usuario):
    def __init__(self, id, nombre, apellido, password, correo, edad, especialidad):
        super().__init__(id, nombre, apellido, password, correo, edad)
        self.especialidad = especialidad 
    
    def asignarTarea(self,estudiante,tarea):
        estudiante.tareas.append(tarea)
        usuario = "stephiecoinsjaz@gmail.com"
        contraseña = "evfv mobc mgrv npbn"  # Contraseña de aplicación
        correo = EmailSender(usuario, contraseña)
        correo.enviar_mail(
            destinatario="stephiecoinsjaz@gmail.com",
            asunto="Te asignaron una tarea",
            mensaje="Revisá tu lista de tareas, allí encontrarás una nueva tarea que puedes hacer")
        print(f"Tarea '{tarea.descripcionn}' asignada a {estudiante.nombre}.")
       
    def checkearEntrega(self,estudiante,tarea):
        for t in estudiante.tareas:
            if t == tarea:
                print(f"La tarea '{t.descripcion}' ha sido marcada como entregada: {t.entrega}")
    def aprobarTarea(self,estudiante,tarea):
        for t in estudiante.Tareas:
            if t == tarea:
                t.aprobado = True
                estudiante.coins += t.valor
                print(f"El estudiante {estudiante.nombre} ahora tiene {estudiante.coins} monedas.")

                # Notificar al estudiante
                correo = EmailSender(self.correo, self.password)
                correo.enviar_mail(
                    destinatario=estudiante.correo,
                    asunto="Tarea aprobada",
                    mensaje=f"Tu tarea '{t.descripcionn}' fue aprobada. ¡Ganaste {t.valor} monedas!"
                )

    def verBeneficiosEstudiante(self, estudiante):
        if not estudiante.beneficios:
            print(f"{estudiante.nombre} no ha canjeado beneficios.")
        else:
            print(f"Beneficios canjeados por {estudiante.nombre}:")
            for b in estudiante.beneficios:
                print(f"- {b.beneficio} (Costo: {b.precio})")