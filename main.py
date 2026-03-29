import tkinter as tk
from ui.app_tkinter import AppTkinter


def main():
    """
    Función que da arranque de la aplicación.
    """
    # Crear la ventana principal de Tkinter
    root = tk.Tk()

    # Instanciar nuestra aplicación GUI, pasándole la ventana root
    app = AppTkinter(root)

    # Iniciar el bucle de eventos de Tkinter
    root.mainloop()


if __name__ == "__main__":
    main()
