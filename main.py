
import tkinter as tk
from ui.ventana import VentanaAgenda


def main():
    ventana = tk.Tk()
    aplicacion = VentanaAgenda(ventana)
    ventana.mainloop()


if __name__ == "__main__":
    main()
