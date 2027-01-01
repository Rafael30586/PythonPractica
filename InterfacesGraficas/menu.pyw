import tkinter as tk

window = tk.Tk()
window.geometry("300x200")

menubar = tk.Menu(window) # Acá se está creando el menú
window.config(menu=menubar) # Aparentemente, acá se le está sumando la barra de menú a la ventana

file_menu = tk.Menu(menubar, tearoff=0) # crea el menú file (todavía sin el nombre)
file_menu.add_command(label="New") # añade el comando New
file_menu.add_command(label="Open") # añade el comando Open
file_menu.add_separator() # añade un separador
file_menu.add_command(
  label="Exit", command=window.destroy)

edit_menu = tk.Menu(menubar, tearoff=0) 
edit_menu.add_command(label="Cut") 
edit_menu.add_command(label="Copy")
edit_menu.add_command(label="Paste") 

menubar.add_cascade(label="File", menu=file_menu) # Añade el File menu a la barra de menú
menubar.add_cascade(label="Edit", menu=edit_menu) # Añade el Edit menú

window.mainloop()