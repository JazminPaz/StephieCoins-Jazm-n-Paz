#mis más sinceras disculpas pero usé ia para sta parte para no tener que pensar ejhemplos ni tipearlos, se que no es lo ideal :(


from entidades import Estudiante, Profesor
from tareas import trabajoPractico
from beneficios import Tutorias

# Crear objetos
prof = Profesor(1, "Laura", "Martínez", "pass123", "profesor@gmail.com", 35, "Matemática")
estu = Estudiante(2, "Sofía", "Gómez", "clave123", "sofi@gmail.com", 20, "4to A", 1234, 0)

# Crear tarea
t1 = trabajoPractico("Resolver ejercicios", "2025-11-15", "Corrección y presentación")
prof.asignarTarea(estu, t1)

# Entregar y aprobar
estu.entregarTarea(t1)
prof.aprobarTarea(estu, t1)

# Crear y canjear beneficio
b1 = Tutorias("Tutoría extra", 150, "Sesión individual", estu, prof, "2025-11-20")
estu.canjearBeneficio(b1)
prof.verBeneficiosEstudiante(estu)