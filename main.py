import tkinter as tk
from tkinter import ttk, messagebox

# Ventana principal
root = tk.Tk()
root.geometry('900x550')
root.title("MineSys - Sistema Minero")

# Notebook con pestañas
notebook = ttk.Notebook(root)

# Crear pestañas
tab1 = ttk.Frame(notebook)  # Yacimientos
tab2 = ttk.Frame(notebook)  # Maquinaria
tab3 = ttk.Frame(notebook)  # Empleados
tab4 = ttk.Frame(notebook)  # Seguridad

# Agregar pestañas al Notebook
notebook.add(tab1, text="Yacimientos")
notebook.add(tab2, text="Maquinaria")
notebook.add(tab3, text="Empleados")
notebook.add(tab4, text="Seguridad")
notebook.pack(expand=True, fill="both")

# Pestaña 1: Yacimientos 
tk.Label(tab1, text="Registro de Yacimientos", font=("Arial",16,"bold"), fg="blue").pack(pady=20)

form1 = tk.Frame(tab1)
form1.pack(pady=10, anchor="w", padx=50)

campos_yacimiento = ["Código", "Nombre", "Ubicación", "Mineral", "Método explotación", 
                     "Fecha inicio", "Reservas", "Vida útil", "Estado"]
entradas_yacimiento = {}

# Crear formulario dinámicamente
for i, campo in enumerate(campos_yacimiento):
    tk.Label(form1, text=f"{campo}:", font=("Arial",12)).grid(row=i, column=0, sticky="w", pady=5, padx=(0,10))
    entradas_yacimiento[campo] = tk.Entry(form1, width=30, font=("Arial",12), relief="solid", bd=1)
    entradas_yacimiento[campo].grid(row=i, column=1, pady=5, sticky="w")

# Botones
frame_btn1 = tk.Frame(tab1)
frame_btn1.pack(pady=20)

def guardar_yacimiento():
    messagebox.showinfo("Registro", "Yacimiento registrado correctamente")

tk.Button(frame_btn1, text="Guardar", bg="#4CAF50", fg="white", width=12, command=guardar_yacimiento).pack(side=tk.LEFT, padx=5)
tk.Button(frame_btn1, text="Limpiar", bg="#FF9800", fg="white", width=12, command=lambda: [e.delete(0,'end') for e in entradas_yacimiento.values()]).pack(side=tk.LEFT, padx=5)

#  Pestaña 2: Maquinaria 
tk.Label(tab2, text="Registro de Maquinaria", font=("Arial",16,"bold"), fg="green").pack(pady=20)
form2 = tk.Frame(tab2)
form2.pack(pady=10, anchor="w", padx=50)

campos_maquinaria = ["Número de serie", "Tipo", "Marca", "Modelo", "Capacidad", 
                     "Año fabricación", "Horas uso", "Consumo combustible", "Ubicación", "Estado"]
entradas_maquinaria = {}

for i, campo in enumerate(campos_maquinaria):
    tk.Label(form2, text=f"{campo}:", font=("Arial",12)).grid(row=i, column=0, sticky="w", pady=5, padx=(0,10))
    entradas_maquinaria[campo] = tk.Entry(form2, width=30, font=("Arial",12), relief="solid", bd=1)
    entradas_maquinaria[campo].grid(row=i, column=1, pady=5, sticky="w")

frame_btn2 = tk.Frame(tab2)
frame_btn2.pack(pady=20)

def guardar_maquinaria():
    messagebox.showinfo("Registro", "Maquinaria registrada correctamente")

tk.Button(frame_btn2, text="Guardar", bg="#4CAF50", fg="white", width=12, command=guardar_maquinaria).pack(side=tk.LEFT, padx=5)
tk.Button(frame_btn2, text="Limpiar", bg="#FF9800", fg="white", width=12, command=lambda: [e.delete(0,'end') for e in entradas_maquinaria.values()]).pack(side=tk.LEFT, padx=5)

#  Pestaña 3: Empleados 
tk.Label(tab3, text="Registro de Empleados", font=("Arial",16,"bold"), fg="red").pack(pady=20)
form3 = tk.Frame(tab3)
form3.pack(pady=10, anchor="w", padx=50)

campos_empleados = ["Número", "Nombres", "Apellidos", "Documento", "Cargo", 
                    "Especialidad", "Turno", "Fecha contratación"]
entradas_empleados = {}

for i, campo in enumerate(campos_empleados):
    tk.Label(form3, text=f"{campo}:", font=("Arial",12)).grid(row=i, column=0, sticky="w", pady=5, padx=(0,10))
    entradas_empleados[campo] = tk.Entry(form3, width=30, font=("Arial",12), relief="solid", bd=1)
    entradas_empleados[campo].grid(row=i, column=1, pady=5, sticky="w")

frame_btn3 = tk.Frame(tab3)
frame_btn3.pack(pady=20)

def guardar_empleado():
    messagebox.showinfo("Registro", "Empleado registrado correctamente")

tk.Button(frame_btn3, text="Guardar", bg="#4CAF50", fg="white", width=12, command=guardar_empleado).pack(side=tk.LEFT, padx=5)
tk.Button(frame_btn3, text="Limpiar", bg="#FF9800", fg="white", width=12, command=lambda: [e.delete(0,'end') for e in entradas_empleados.values()]).pack(side=tk.LEFT, padx=5)

# Pestaña 4: Seguridad 
tk.Label(tab4, text="Registro de Seguridad Minera", font=("Arial",16,"bold"), fg="purple").pack(pady=20)
form4 = tk.Frame(tab4)
form4.pack(pady=10, anchor="w", padx=50)

campos_seguridad = ["Código inspección", "Fecha", "Zona", "Tipo inspección", 
                    "Inspector", "Hallazgos", "Nivel riesgo", "Acciones correctivas"]
entradas_seguridad = {}

for i, campo in enumerate(campos_seguridad):
    tk.Label(form4, text=f"{campo}:", font=("Arial",12)).grid(row=i, column=0, sticky="w", pady=5, padx=(0,10))
    entradas_seguridad[campo] = tk.Entry(form4, width=30, font=("Arial",12), relief="solid", bd=1)
    entradas_seguridad[campo].grid(row=i, column=1, pady=5, sticky="w")

frame_btn4 = tk.Frame(tab4)
frame_btn4.pack(pady=20)

def guardar_seguridad():
    messagebox.showinfo("Registro", "Inspección de seguridad registrada correctamente")

tk.Button(frame_btn4, text="Guardar", bg="#4CAF50", fg="white", width=12, command=guardar_seguridad).pack(side=tk.LEFT, padx=5)
tk.Button(frame_btn4, text="Limpiar", bg="#FF9800", fg="white", width=12, command=lambda: [e.delete(0,'end') for e in entradas_seguridad.values()]).pack(side=tk.LEFT, padx=5)

# Ejecutar la ventana
root.mainloop()