import subprocess
import tkinter as tk
from tkinter import ttk

def calcular():
    if not (n.get().isdigit() and h.get().isdigit()):
        resumen.config(text="Escribe solo números enteros en ambos campos.", fg="red")
        return
    resumen.config(text="Calculando...", fg="black")
    ven.update_idletasks()

    r = subprocess.run(["./convocatorias", n.get(), h.get()],
                       capture_output=True, text=True)
    filas = [l.split() for l in r.stdout.splitlines()]
    tabla.delete(*tabla.get_children())
    list(map(lambda f: tabla.insert("", "end",
             values=("Convocatoria " + f[0], f[1] + " h", f[2] + " pts")), filas))

    horas = sum(map(lambda f: int(f[1]), filas))
    puntos = sum(map(lambda f: int(f[2]), filas))
    resumen.config(
        text=(f"Elige {len(filas)} convocatorias: usas {horas} h de {h.get()} "
              f"disponibles y sumas {puntos} puntos de CV.") if filas
             else "Ninguna combinación cumple las condiciones.",
        fg="black")
    aviso.config(text="N mayor a 20 puede tardar (2^N combinaciones)."
                 if int(n.get()) > 20 else "")

ven = tk.Tk()
ven.title("Selector de convocatorias")
ven.geometry("520x430")

tk.Label(ven, text="Selector de convocatorias", font=("Arial", 14, "bold")).pack(pady=(10, 0))
tk.Label(ven, justify="center", fg="gray30",
         text="Elige el mejor conjunto de cursos y hackatones entre las primeras N,\n"
              "con puntaje de CV creciente y sin pasarte de tus horas semanales.").pack(pady=4)

tk.Label(ven, text="¿Cuántas convocatorias revisar? (N)").pack()
n = tk.Entry(ven, justify="center"); n.insert(0, "12"); n.pack()
tk.Label(ven, text="Horas semanales disponibles (el total debe ser menor)").pack()
h = tk.Entry(ven, justify="center"); h.insert(0, "12"); h.pack()
tk.Button(ven, text="Calcular", command=calcular).pack(pady=8)

tabla = ttk.Treeview(ven, columns=("c", "h", "p"), show="headings", height=8)
tabla.heading("c", text="Convocatoria"); tabla.heading("h", text="Horas/sem"); tabla.heading("p", text="Puntaje CV")
tabla.column("c", width=180, anchor="center")
tabla.column("h", width=100, anchor="center")
tabla.column("p", width=100, anchor="center")
tabla.pack(padx=10)

resumen = tk.Label(ven, wraplength=480, font=("Arial", 10, "bold"))
resumen.pack(pady=6)
aviso = tk.Label(ven, fg="darkorange")
aviso.pack()

ven.mainloop()