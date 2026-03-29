from modelos.tarea import Tarea


class TareaServicio:
    """
    Clase que maneja la lógica de negocio para las tareas.
    Actúa como un gestor de la lista de tareas.
    """

    def __init__(self):
        self.lista_de_tareas = []
        self._contador_id = 0

    def agregar_tarea(self, descripcion):
        """Agrega una nueva tarea a la lista."""
        if not descripcion.strip():
            return False  # No agregar tareas vacías

        nueva_tarea = Tarea(self._contador_id, descripcion)
        self.lista_de_tareas.append(nueva_tarea)
        self._contador_id += 1
        return True

    def eliminar_tarea(self, indice_lista):
        """Elimina una tarea de la lista."""
        if 0 <= indice_lista < len(self.lista_de_tareas):
            del self.lista_de_tareas[indice_lista]
            return True
        return False

    def completar_tarea(self, indice_lista):
        """Marca una tarea como completada."""
        if 0 <= indice_lista < len(self.lista_de_tareas):
            self.lista_de_tareas[indice_lista].completar()
            return True
        return False

    def listar_tareas(self):
        """Devuelve la lista completa de objetos Tarea."""
        return self.lista_de_tareas