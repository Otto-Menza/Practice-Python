import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo


class App(tk.Tk):
    def __init__(self):
        super().__init__() #contructor de la clase padre
        #configurar ventana
        self.configurar_ventana()
        self.configurar_grid()
        #mostrar tabla:
        self.mostrar_tabla()

    #MEtodos_
    def configurar_ventana(self):
        self.geometry('600x400')
        self.configure(background='#1d2d44')
        self.title('Manejo de ventanas con POO')

    def configurar_grid(self):
        self.columnconfigure(0, weight=1) #tabla
        self.columnconfigure(1, weight=0) #scrollbar

    def mostrar_tabla(self):
        # Estilos
        estilos = ttk.Style()
        estilos.theme_use('clam')  # tem oscuro
        estilos.configure('Treeview', background='black', foreground='white', fieldbackground='black', rowheight=30)
        estilos.map('treeview', background=[('selected', '#3a86ff')])

        # definimos las columnas:
        columnas = ('Id', 'Nombre', 'Edad')
        self.tabla = ttk.Treeview(self, columns=columnas, show='headings')

        # Cabeceros de la tabla
        self.tabla.heading('Id', text='Id', anchor=tk.CENTER)
        self.tabla.heading('Nombre', text='Nombre', anchor=tk.W)
        self.tabla.heading('Edad', text='Edad', anchor=tk.W)

        # formato de las columnas:
        self.tabla.column('Id', width=80)
        self.tabla.column('Nombre', width=150)
        self.tabla.column('Edad', width=100)

        # cargar datos a la tabla:
        datos = ((1, 'Alenadra', 23), (2, 'Pedro', 35))
        for persona in datos:
            self.tabla.insert(parent='', index=tk.END, values=persona)

        # Agregar scrollbar
        scrollbar = ttk.Scrollbar(self, orient=tk.VERTICAL, command=self.tabla.yview)
        self.tabla.configure(yscroll=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky=tk.NS)

        # Asosiar un evento al registro en tabla
        self.tabla.bind('<<TreeviewSelect>>', self.mostrar_registro_seleccionad)

        # Publicamos la tablas
        self.tabla.grid(row=0, column=0, sticky=tk.NSEW)

    # Mostrar registro seleccinado
    def mostrar_registro_seleccionad(self, event):
        elemento_seleccionado = self.tabla.selection()[
            0]  # Solo se procesa el primer registro desde el registro donde seejecuta el evento
        elemento = self.tabla.item(elemento_seleccionado)
        persona = elemento['values']  # tupla del registro. recuperar la info del registro
        print(persona)
        showinfo(title='Persona Seleccionada', message=f'Persona: {persona}')



if __name__ == '__main__':
    app = App()
    app.mainloop()