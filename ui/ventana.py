
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

from modelos.contacto import Contacto
from servicios.agenda import AgendaTelefonica


class VentanaAgenda:

    def __init__(self, root):
        self.root = root
        self.agenda = AgendaTelefonica()

        self.root.title("Agenda Telefónica")
        self.root.geometry("1050x700")
        self.root.configure(bg="#EAF0F6")
        self.root.resizable(True, True)

        # Cerrar la aplicación mediante el botón de la ventana
        self.root.protocol("WM_DELETE_WINDOW", self.salir)

        self.crear_interfaz()
        self.visualizar()

    def crear_interfaz(self):

        # ENCABEZADO
        encabezado = tk.Frame(self.root, bg="#193B60", height=65)
        encabezado.pack(fill="x")

        titulo = tk.Label(
            encabezado,
            text="AGENDA TELEFÓNICA",
            font=("Arial", 23, "bold"),
            bg="#193B60",
            fg="white"
        )
        titulo.pack(pady=12)

        # FORMULARIO
        formulario = tk.LabelFrame(
            self.root,
            text="Datos del contacto",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=15,
            pady=15
        )
        formulario.pack(fill="x", padx=10, pady=12)

        # Variables de entrada
        self.nombre = tk.StringVar()
        self.telefono = tk.StringVar()
        self.correo = tk.StringVar()
        self.edad = tk.StringVar()
        self.frecuencia = tk.StringVar(value="0.0")
        self.categoria = tk.StringVar(value="Familia")
        self.favorito = tk.BooleanVar(value=False)

        # Nombre
        tk.Label(
            formulario, text="Nombre:",
            bg="white", font=("Arial", 10)
        ).grid(row=0, column=0, padx=5, pady=10, sticky="e")

        tk.Entry(
            formulario, textvariable=self.nombre, width=30
        ).grid(row=0, column=1, padx=5, pady=10)

        # Teléfono
        tk.Label(
            formulario, text="Teléfono:",
            bg="white", font=("Arial", 10)
        ).grid(row=0, column=2, padx=5, pady=10, sticky="e")

        tk.Entry(
            formulario, textvariable=self.telefono, width=25
        ).grid(row=0, column=3, padx=5, pady=10)

        # Correo
        tk.Label(
            formulario, text="Correo:",
            bg="white", font=("Arial", 10)
        ).grid(row=1, column=0, padx=5, pady=10, sticky="e")

        tk.Entry(
            formulario, textvariable=self.correo, width=30
        ).grid(row=1, column=1, padx=5, pady=10)

        # Edad
        tk.Label(
            formulario, text="Edad:",
            bg="white", font=("Arial", 10)
        ).grid(row=1, column=2, padx=5, pady=10, sticky="e")

        tk.Entry(
            formulario, textvariable=self.edad, width=25
        ).grid(row=1, column=3, padx=5, pady=10)

        # Frecuencia mensual
        tk.Label(
            formulario, text="Frecuencia mensual:",
            bg="white", font=("Arial", 10)
        ).grid(row=2, column=0, padx=5, pady=10, sticky="e")

        tk.Entry(
            formulario, textvariable=self.frecuencia, width=30
        ).grid(row=2, column=1, padx=5, pady=10)

        # Categoría
        tk.Label(
            formulario, text="Categoría:",
            bg="white", font=("Arial", 10)
        ).grid(row=2, column=2, padx=5, pady=10, sticky="e")

        combo_categoria = ttk.Combobox(
            formulario,
            textvariable=self.categoria,
            values=["Familia", "Trabajo", "Otros"],
            state="readonly",
            width=22
        )
        combo_categoria.grid(row=2, column=3, padx=5, pady=10)

        # Favorito
        tk.Checkbutton(
            formulario,
            text="Contacto favorito",
            variable=self.favorito,
            bg="white",
            font=("Arial", 10)
        ).grid(row=3, column=1, padx=5, pady=10, sticky="w")

        # BOTONES
        botones = tk.Frame(self.root, bg="#EAF0F6")
        botones.pack(pady=8)

        tk.Button(
            botones,
            text="Registrar",
            command=self.registrar,
            bg="#16865B",
            fg="white",
            width=14
        ).pack(side="left", padx=5)

        tk.Button(
            botones,
            text="Visualizar",
            command=self.visualizar,
            bg="#2874A6",
            fg="white",
            width=14
        ).pack(side="left", padx=5)

        tk.Button(
            botones,
            text="Consultar",
            command=self.consultar,
            bg="#7043A1",
            fg="white",
            width=14
        ).pack(side="left", padx=5)

        tk.Button(
            botones,
            text="Reporte",
            command=self.mostrar_reporte,
            bg="#C27A19",
            fg="white",
            width=14
        ).pack(side="left", padx=5)

        tk.Button(
            botones,
            text="Limpiar",
            command=self.limpiar,
            bg="#607D8B",
            fg="white",
            width=14
        ).pack(side="left", padx=5)

        tk.Button(
            botones,
            text="Salir",
            command=self.salir,
            bg="#B83232",
            fg="white",
            width=14
        ).pack(side="left", padx=5)

        # TABLA PRINCIPAL
        marco_tabla = tk.LabelFrame(
            self.root,
            text="Contactos registrados",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=5,
            pady=5
        )
        marco_tabla.pack(fill="both", expand=True, padx=10, pady=10)

        columnas = (
            "codigo",
            "nombre",
            "telefono",
            "correo",
            "edad",
            "categoria",
            "favorito",
            "frecuencia"
        )

        self.tabla = ttk.Treeview(
            marco_tabla,
            columns=columnas,
            show="headings",
            height=12
        )

        encabezados = {
            "codigo": "Código",
            "nombre": "Nombre",
            "telefono": "Teléfono",
            "correo": "Correo",
            "edad": "Edad",
            "categoria": "Categoría",
            "favorito": "Favorito",
            "frecuencia": "Frecuencia"
        }

        anchos = {
            "codigo": 65,
            "nombre": 145,
            "telefono": 115,
            "correo": 180,
            "edad": 60,
            "categoria": 100,
            "favorito": 85,
            "frecuencia": 90
        }

        for columna in columnas:
            self.tabla.heading(
                columna,
                text=encabezados[columna]
            )
            self.tabla.column(
                columna,
                width=anchos[columna],
                anchor="center"
            )

        desplazamiento = ttk.Scrollbar(
            marco_tabla,
            orient="vertical",
            command=self.tabla.yview
        )

        self.tabla.configure(
            yscrollcommand=desplazamiento.set
        )

        self.tabla.pack(
            side="left",
            fill="both",
            expand=True
        )

        desplazamiento.pack(side="right", fill="y")

    # REGISTRAR CONTACTO
    def registrar(self):

        try:
            nombre = self.nombre.get().strip()
            telefono = self.telefono.get().strip()
            correo = self.correo.get().strip()
            edad_texto = self.edad.get().strip()
            frecuencia_texto = self.frecuencia.get().strip()
            categoria = self.categoria.get()
            favorito = self.favorito.get()

            if not nombre or not telefono or not correo:
                messagebox.showwarning(
                    "Datos incompletos",
                    "Complete el nombre, teléfono y correo."
                )
                return

            if not edad_texto or not frecuencia_texto:
                messagebox.showwarning(
                    "Datos incompletos",
                    "Ingrese la edad y la frecuencia mensual."
                )
                return

            if not telefono.isdigit():
                messagebox.showwarning(
                    "Teléfono incorrecto",
                    "El teléfono debe contener solamente números."
                )
                return

            if "@" not in correo or "." not in correo.split("@")[-1]:
                messagebox.showwarning(
                    "Correo incorrecto",
                    "Ingrese una dirección de correo válida."
                )
                return

            edad = int(edad_texto)
            frecuencia = float(frecuencia_texto)

            if edad < 0:
                messagebox.showwarning(
                    "Edad incorrecta",
                    "La edad no puede ser negativa."
                )
                return

            if frecuencia < 0:
                messagebox.showwarning(
                    "Frecuencia incorrecta",
                    "La frecuencia no puede ser negativa."
                )
                return

            codigo = self.agenda.cantidad_contactos() + 1

            contacto = Contacto(
                codigo,
                nombre,
                telefono,
                correo,
                edad,
                categoria,
                favorito,
                frecuencia
            )

            self.agenda.registrar_contacto(contacto)

            self.visualizar()
            self.limpiar()

            messagebox.showinfo(
                "Registro exitoso",
                "El contacto se registró y guardó correctamente."
            )

        except ValueError as error:
            messagebox.showerror(
                "Error de datos",
                str(error)
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"No se pudo registrar el contacto:\n{error}"
            )

    # VISUALIZAR CONTACTOS
    def visualizar(self):

        for elemento in self.tabla.get_children():
            self.tabla.delete(elemento)

        contactos = self.agenda.listar_contactos()

        for contacto in contactos:
            self.tabla.insert(
                "",
                "end",
                values=(
                    contacto.codigo,
                    contacto.nombre,
                    contacto.telefono,
                    contacto.correo,
                    contacto.edad,
                    contacto.categoria,
                    "Sí" if contacto.favorito else "No",
                    contacto.frecuencia_mensual
                )
            )

    # CONSULTAR CONTACTOS
    def consultar(self):

        criterio = simpledialog.askstring(
            "Consultar contacto",
            "Ingrese el nombre o teléfono que desea buscar:",
            parent=self.root
        )

        if criterio is None:
            return

        criterio = criterio.strip()

        if not criterio:
            messagebox.showwarning(
                "Consulta",
                "Ingrese un nombre o teléfono para buscar."
            )
            return

        for elemento in self.tabla.get_children():
            self.tabla.delete(elemento)

        resultados = self.agenda.consultar_contacto(criterio)

        for contacto in resultados:
            self.tabla.insert(
                "",
                "end",
                values=(
                    contacto.codigo,
                    contacto.nombre,
                    contacto.telefono,
                    contacto.correo,
                    contacto.edad,
                    contacto.categoria,
                    "Sí" if contacto.favorito else "No",
                    contacto.frecuencia_mensual
                )
            )

        if resultados:
            messagebox.showinfo(
                "Consulta",
                f"Se encontraron {len(resultados)} contacto(s)."
            )
        else:
            messagebox.showinfo(
                "Consulta",
                "No se encontraron contactos."
            )

    # GENERAR REPORTE
    def mostrar_reporte(self):

        ventana = tk.Toplevel(self.root)
        ventana.title("Reporte de contactos")
        ventana.geometry("650x400")
        ventana.configure(bg="white")
        ventana.resizable(False, False)

        titulo = tk.Label(
            ventana,
            text="REPORTE DE CONTACTOS",
            font=("Arial", 18, "bold"),
            bg="white",
            fg="#193B60"
        )
        titulo.pack(pady=20)

        columnas = (
            "categoria",
            "favoritos",
            "no_favoritos"
        )

        tabla_reporte = ttk.Treeview(
            ventana,
            columns=columnas,
            show="headings",
            height=5
        )

        tabla_reporte.heading(
            "categoria",
            text="Categoría"
        )
        tabla_reporte.heading(
            "favoritos",
            text="Favoritos"
        )
        tabla_reporte.heading(
            "no_favoritos",
            text="No favoritos"
        )

        tabla_reporte.column(
            "categoria",
            width=180,
            anchor="center"
        )
        tabla_reporte.column(
            "favoritos",
            width=150,
            anchor="center"
        )
        tabla_reporte.column(
            "no_favoritos",
            width=150,
            anchor="center"
        )

        matriz = self.agenda.generar_matriz()
        categorias = self.agenda.obtener_categorias()

        total_favoritos = 0
        total_no_favoritos = 0

        for i, categoria in enumerate(categorias):

            favoritos = matriz[i][0]
            no_favoritos = matriz[i][1]

            total_favoritos += favoritos
            total_no_favoritos += no_favoritos

            tabla_reporte.insert(
                "",
                "end",
                values=(
                    categoria,
                    favoritos,
                    no_favoritos
                )
            )

        tabla_reporte.insert(
            "",
            "end",
            values=(
                "TOTAL",
                total_favoritos,
                total_no_favoritos
            )
        )

        tabla_reporte.pack(
            padx=20,
            pady=15,
            fill="x"
        )

        total = tk.Label(
            ventana,
            text=(
                f"Total de contactos: "
                f"{total_favoritos + total_no_favoritos}"
            ),
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#193B60"
        )
        total.pack(pady=10)

    # LIMPIAR FORMULARIO
    def limpiar(self):

        self.nombre.set("")
        self.telefono.set("")
        self.correo.set("")
        self.edad.set("")
        self.frecuencia.set("0.0")
        self.categoria.set("Familia")
        self.favorito.set(False)

    # SALIR DE LA APLICACIÓN
    def salir(self):

        respuesta = messagebox.askyesno(
            "Cerrar aplicación",
            "¿Está seguro de que desea salir?",
            parent=self.root
        )

        if respuesta:
            self.root.destroy()
