import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showerror, showinfo

from zona_fit_gui.cliente import Cliente
from zona_fit_gui.cliente_dao import ClienteDAO


class App(tk.Tk):
    COLOR_VENTANA = '#1d2d44'

    def __init__(self):
        super().__init__()
        self.id_cliente = None
        self.configurar_ventana()
        self.configurar_grid()
        self.mostrar_titulo()
        self.mostrar_formulario()
        self.cargar_tabla()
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

    def cargar_tabla(self):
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

        #Asociar el evento select
        self.tabla.bind('<<TreeviewSelect>>', self.cargar_cliente)

        #Publicamos la tabla
        self.tabla.grid(row=0, column=0)
        #mostramos el frame de la tabla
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
        #Validar los campos:
        if(self.nombre_text_entry.get() and self.apellido_text_entry.get() and self.membresia_text_entry.get()):
            if self.validar_membresia():
                self.guardar_cliente()
            else:
                showerror(title='Atencion', message='El valor de membresia NO es númerico')
                self.membresia_text_entry.delete(0, tk.END)
                self.membresia_text_entry.focus_set()
        else:
            showerror(title='Atencion', message='Debe llenar el formulario')
            self.nombre_text_entry.focus_set()

    def validar_membresia(self):
        try:
            int(self.membresia_text_entry.get())
            return True
        except:
            return False

    def guardar_cliente(self):
        #Recuperar los valores de las cajas de texto
        nombre = self.nombre_text_entry.get()
        apellido = self.apellido_text_entry.get()
        membresia = self.membresia_text_entry.get()

        #Validanos el valor de delf.id_cliente
        if self.id_cliente is None:
            cliente = Cliente(nombre=nombre, apellido=apellido, membresia=membresia)
            ClienteDAO.insertar(cliente)
            showinfo(title='Cliente agregado')
        else:
            cliente = Cliente(self.id_cliente, nombre, apellido, membresia)
            ClienteDAO.actualizar(cliente)
            showinfo(title='Actualizar', message='Cliente actualizado')
        #Volvemos a mostrar los datos, en la tabla, y limpiamos formulario
        self.recargar_datos()

    def cargar_cliente(self, event):
        elemento_seleccionado = self.tabla.selection()[0]
        elemento = self.tabla.item(elemento_seleccionado)
        cliente_tupla = elemento['values'] #tupla de valores delelemento selecionado
        #recuperar el id del registro
        self.id_cliente = cliente_tupla[0]
        nombre = cliente_tupla[1]
        apellido = cliente_tupla[2]
        membresia = cliente_tupla[3]
        #limpiar formulario
        self.limpiar_formulario()
        #cargar los valores en el formulario
        self.nombre_text_entry.insert(0, nombre)
        self.apellido_text_entry.insert(0, apellido)
        self.membresia_text_entry.insert(0, membresia)

    def recargar_datos(self):
        #Cargar datos
        self.cargar_tabla()
        #limpiar los datos.
        self.limpiar_datos()

    def eliminar_cliente(self):
        if self.id_cliente is None:
            showerror(title='Atencion', message='Seleccione un cliente')
        else:
            cliente = Cliente(id=self.id_cliente)
            ClienteDAO.eliminar(cliente)
            showinfo(title='Eliminado', message='Cliente eliminado')
            self.recargar_datos()

    def limpiar_datos(self):
        self.limpiar_formulario()
        self.id_cliente = None

    def limpiar_formulario(self):
        self.nombre_text_entry.delete(0, tk.END)
        self.apellido_text_entry.delete(0, tk.END)
        self.membresia_text_entry.delete(0, tk.END)



if __name__ == '__main__':
    app = App()
    app.mainloop()
