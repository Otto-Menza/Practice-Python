import tkinter as tk
from tkinter import ttk

from zona_fit_gui.cliente_dao import ClienteDAO


class App(tk.Tk):
    COLOR_VENTANA = '#1d2d44'

    def __init__(self):
        super().__init__()
        self.configurar_ventana()
        self.configurar_grid()
        self.mostrar_titulo()
        self.mostrar_formulario()
        self.mostrar_tabla()
        self.mostrar_botones()

    def configurar_ventana(self):
        self.geometry('700x500')
        self.title('Zona fit App')
        self.configure(background=App.COLOR_VENTANA)
        #Aplicamos estilos
        self.estilos = ttk.Style()
        self.estilos.theme_use('clam')
        self.estilos.configure(self, background=App.COLOR_VENTANA, foreground='white', fieldbackground='black')

    def configurar_grid(self):
        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)

    def mostrar_titulo(self):
        etiqueta = ttk.Label(self, text='Zona fit (GYM)', font=('Arial', 15), background=App.COLOR_VENTANA, foreground='white')
        etiqueta.grid(row=0, column=0, columnspan=2, pady=30)

    def mostrar_formulario(self):
        self.frame_formulario = ttk.Frame()
        #Nombre
        nombre_label = ttk.Label(self.frame_formulario, text='Nombre')
        nombre_label.grid(row=0, column=0, sticky=tk.W, pady=30, padx=5)
        self.nombre_text_entry = ttk.Entry(self.frame_formulario)
        self.nombre_text_entry.grid(row=0, column=1)
        # Apellido
        apellido_label = ttk.Label(self.frame_formulario, text='Apellido')
        apellido_label.grid(row=1, column=0, sticky=tk.W, pady=30, padx=5)
        self.apellido_text_entry = ttk.Entry(self.frame_formulario)
        self.apellido_text_entry.grid(row=1, column=1)
        # Membresia
        membresia_label = ttk.Label(self.frame_formulario, text='Membresia')
        membresia_label.grid(row=2, column=0, sticky=tk.W, pady=30, padx=5)
        self.membresia_text_entry = ttk.Entry(self.frame_formulario)
        self.membresia_text_entry.grid(row=2, column=1)

        #publicar el frame de formulario
        self.frame_formulario.grid(row=1, column=0)

    def mostrar_tabla(self):
        #crear el farme de la tabla
        self.frame_tabla = ttk.Frame(self)
        #Definimos los estilos de la tabla
        self.estilos.configure('Treeview', background='black', foreground='white', fieldbackground='black', rowheight=20)
        #Definimos las columnas:
        columnas = ('Id', 'Nombre', 'Apellido', 'Membresia')
        #Crear el objeto tabla
        self.tabla = ttk.Treeview(self.frame_tabla, columns=columnas, show='headings')
        #cabeceros
        self.tabla.heading('Id', text='Id', anchor=tk.CENTER)
        self.tabla.heading('Nombre', text='Nombre', anchor=tk.W)
        self.tabla.heading('Apellido', text='Apellido', anchor=tk.W)
        self.tabla.heading('Membresia', text='Membresía', anchor=tk.W)
        #columnas de tabla:
        self.tabla.column('Id', anchor=tk.CENTER, width=50)
        self.tabla.column('Nombre', anchor=tk.W, width=100)
        self.tabla.column('Apellido', anchor=tk.W, width=100)
        self.tabla.column('Membresia', anchor=tk.W, width=100)
        #cargar los datos d ela base de datos
        clientes = ClienteDAO.seleccionar()
        for cliente in clientes:
            self.tabla.insert(parent='', index=tk.END, values=(cliente.id, cliente.nombre, cliente.apellido, cliente.membresia))
        #Scrollbar
        scrollbar= ttk.Scrollbar(self.frame_tabla, orient=tk.VERTICAL, command=self.tabla.yview)
        self.tabla.configure(yscroll=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky=tk.NS)

        #Publicamos la tabla
        self.tabla.grid(row=0, column=0)
        #mostramos el frame d ela tabla
        self.frame_tabla.grid(row=1, column=1, padx=20)

    def mostrar_botones(self):
        self.frame_botones = ttk.Frame()
        #crear los botones
        # Boton Crear
        agregar_boton= ttk.Button(self.frame_botones, text='Guardar', command=self.validar_cliente)
        agregar_boton.grid(row=0, column=0, padx=30)
        # Boton Eliminar
        eliminar_boton = ttk.Button(self.frame_botones, text='Eliminar', command=self.eliminar_cliente)
        eliminar_boton.grid(row=0, column=1, padx=30)
        # Boton limpiar
        limpiar_boton = ttk.Button(self.frame_botones, text='Limpiar', command=self.limpiar_datos)
        limpiar_boton.grid(row=0, column=2, padx=30)

        #Aplicar uh estilo a los botones
        self.estilos.configure('TButton', background='#005f73')
        self.estilos.map('TButton', background=[('active', '#0a9396')])

        #publicar el framme de botones
        self.frame_botones.grid(row=2, column=0, columnspan=2, pady=20)

    def validar_cliente(self):
        pass

    def eliminar_cliente(self):
        pass

    def limpiar_datos(self):
        pass



if __name__ == '__main__':
    app = App()
    app.mainloop()
