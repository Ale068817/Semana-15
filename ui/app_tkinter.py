import tkinter as tk
from tkinter import messagebox
from servicios.tarea_servicio import TareaServicio


class AppTkinter:


    def __init__(self, root):
        self.root = root
        self.root.title("Mi Lista de Tareas")
        self.root.geometry("400x500")

        self.servicio = TareaServicio()

        self.frame_entrada = tk.Frame(root)
        self.frame_entrada.pack(pady=10)

        self.entry_tarea = tk.Entry(self.frame_entrada, width=30)
        self.entry_tarea.pack(side=tk.LEFT, padx=5)

        self.boton_agregar = tk.Button(self.frame_entrada, text="Añade una Tarea", command=self._manejar_click_agregar)
        self.boton_agregar.pack(side=tk.LEFT)

        # Frame para la lista de tareas y la barra de desplazamiento
        self.frame_lista = tk.Frame(root)
        self.frame_lista.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.scrollbar = tk.Scrollbar(self.frame_lista)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.listbox_tareas = tk.Listbox(self.frame_lista, yscrollcommand=self.scrollbar.set, font=("Arial", 12))
        self.listbox_tareas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.scrollbar.config(command=self.listbox_tareas.yview)

        self.frame_botones = tk.Frame(root)
        self.frame_botones.pack(pady=10)

        self.boton_completar = tk.Button(self.frame_botones, text="Marcar Completada",
                                         command=self._manejar_click_completar)
        self.boton_completar.pack(side=tk.LEFT, padx=5)

        self.boton_eliminar = tk.Button(self.frame_botones, text="Eliminar", command=self._manejar_click_eliminar)
        self.boton_eliminar.pack(side=tk.LEFT, padx=5)

        self.label_feedback = tk.Label(root, text="", fg="green")
        self.label_feedback.pack()


        # Evento de Teclado: Permitir añadir tarea con la tecla Enter
        self.entry_tarea.bind("<Return>", lambda event: self._manejar_click_agregar())

        # Evento de Ratón: Permitir marcar tarea como completada con doble clic
        self.listbox_tareas.bind("<Double-Button-1>", self._manejar_doble_clic)

    def _manejar_click_agregar(self):
        """Maneja el evento de hacer clic en 'Añadir Tarea' o presionar Enter."""
        descripcion = self.entry_tarea.get()
        if self.servicio.agregar_tarea(descripcion):
            self._actualizar_lista_visual()
            self.entry_tarea.delete(0, tk.END)
            self._mostrar_feedback(f"Tarea '{descripcion}' añadida.")
        else:
            messagebox.showwarning("Entrada Inválida", "La descripción de la tarea no puede estar vacía.")

    def _manejar_click_completar(self):
        """Maneja el evento de hacer clic en 'Marcar Completada'."""
        seleccion = self.listbox_tareas.curselection()
        if seleccion:
            indice = seleccion[0]
            if self.servicio.completar_tarea(indice):
                self._actualizar_lista_visual()
                self._mostrar_feedback("Tarea marcada como completada.")
        else:
            messagebox.showinfo("Información", "Por favor, selecciona una tarea de la lista.")

    def _manejar_click_eliminar(self):
        """Maneja el evento de hacer clic en 'Eliminar'."""
        seleccion = self.listbox_tareas.curselection()
        if seleccion:
            indice = seleccion[0]
            tarea_eliminada = self.servicio.lista_de_tareas[indice].descripcion
            if self.servicio.eliminar_tarea(indice):
                self._actualizar_lista_visual()
                self._mostrar_feedback(f"Tarea '{tarea_eliminada}' eliminada.")
        else:
            messagebox.showinfo("Información", "Por favor, selecciona una tarea de la lista para eliminar.")

    def _manejar_doble_clic(self, event):
        """Maneja el evento de hacer doble clic en un elemento de la lista."""
        # El evento de doble clic actúa como "Marcar Completada"
        self._manejar_click_completar()

    def _actualizar_lista_visual(self):
        """Refresca el contenido del Listbox con los datos del servicio."""
        self.listbox_tareas.delete(0, tk.END)
        for tarea in self.servicio.listar_tareas():

            self.listbox_tareas.insert(tk.END, str(tarea))

            if tarea.estado_completado:
                # Aplicar un formato diferente (ej. tachado y gris) a las tareas completadas
                # Nota: Para cambiar colores de items individuales en Tkinter es más complejo.
                # Una alternativa simple es añadir un ícono o texto, como ya hacemos en __str__.
                pass


    def _mostrar_feedback(self, mensaje):

        self.label_feedback.config(text=mensaje)

        self.root.after(3000, lambda: self.label_feedback.config(text=""))



