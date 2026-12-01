import tkinter as tk
from shutil import which
from tkinter import ttk
from tkinter.messagebox import showinfo

#Creamos una ventana
ventana = tk.Tk()
ventana.geometry('600x400')
ventana.configure(background='#1d2d44')
ventana.title('Manejo de Tablas')

#definis el grid, centrando la tabla:
ventana.columnconfigure(0, weight=1)
ventana.columnconfigure(1, weight=0) #Configuracion de barra scroll

#Estilos
estilos = ttk.Style()
estilos.theme_use('clam') #tem oscuro
estilos.configure('Treeview', background='black', foreground='white', fieldbackground='black', rowheight=30)
estilos.map('treeview', background=[('selected', '#3a86ff')])

#definimos las columnas:
columnas = ('Id', 'Nombre', 'Edad')
tabla = ttk.Treeview(ventana, columns=columnas, show='headings')

#Cabeceros de la tabla
tabla.heading('Id', text='Id', anchor=tk.CENTER)
tabla.heading('Nombre', text='Nombre', anchor=tk.W)
tabla.heading('Edad', text='Edad', anchor=tk.W)

#formato de las columnas:
tabla.column('Id', width=80)
tabla.column('Nombre', width=150)
tabla.column('Edad', width=100)

#cargar datos a la tabla:
datos = ((1, 'Alenadra', 23), (2, 'Pedro', 35))
for persona in datos:
    tabla.insert(parent='', index=tk.END, values=persona)

#Agregar scrollbar
scrollbar = ttk.Scrollbar(ventana, orient=tk.VERTICAL, command=tabla.yview)
tabla.configure(yscroll=scrollbar.set)
scrollbar.grid(row=0, column=1, sticky=tk.NS)

# Mostrar registro seleccinado
def mostrar_registro_seleccionad(event):
    elemento_seleccionado = tabla.selection()[0] #Solo se procesa el primer registro desde el registro donde seejecuta el evento
    elemento = tabla.item(elemento_seleccionado)
    persona = elemento['values'] #tupla del registro. recuperar la info del registro
    print(persona)
    showinfo(title='Persona Seleccionada', message=f'Persona: {persona}')

#Asosiar un evento al registro en tabla
tabla.bind('<<TreeviewSelect>>', mostrar_registro_seleccionad)

#Publicamos la tablas
tabla.grid(row=0, column=0, sticky=tk.NSEW)

ventana.mainloop()