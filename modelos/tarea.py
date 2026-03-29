class Tarea:

    def __init__(self, id, descripcion, estado_completado=False):
        self.id = id
        self.descripcion = descripcion
        self.estado_completado = estado_completado

    def completar(self):
        """Muestra que la tarea es completa"""
        self.estado_completado = True

    def __str__(self):
        """Representa en string de la tarea, útil para mostrarla en la lista."""
        estado = "✓" if self.estado_completado else "○"
        return f"{estado} {self.descripcion}"