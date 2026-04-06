import tkinter as tk
from tkinter import messagebox
import logica

def abrir_nuevo_ticket():
    # Creamos una ventana emergente
    v2 = tk.Toplevel()
    v2.title("Nuevo Ticket")
    v2.geometry("400x500")

    tk.Label(v2, text="Problema (Máx 5 palabras):").pack(pady=5)
    e1 = tk.Entry(v2, width=40)
    e1.pack()

    tk.Label(v2, text="Prioridad:").pack(pady=5)
    
    # ERROR DE DISEÑO: Código repetitivo. En Clean Code esto sería un bucle o una clase.
    btn_r = tk.Button(v2, text="Roja (Alta)", bg="#ff4d4d")
    btn_r.pack(fill="x", padx=50, pady=2)
    btn_a = tk.Button(v2, text="Amarilla (Mod)", bg="#ffd633")
    btn_a.pack(fill="x", padx=50, pady=2)
    btn_v = tk.Button(v2, text="Verde (Baja)", bg="#33cc33")
    btn_v.pack(fill="x", padx=50, pady=2)

    tk.Label(v2, text="Comentarios:").pack(pady=5)
    e2 = tk.Text(v2, height=5, width=40)
    e2.pack()

    tk.Label(v2, text="Fecha de Vencimiento:").pack(pady=5)
    e3 = tk.Entry(v2, width=40)
    e3.pack()

    def confirmar():
        # Capturamos los datos, pero no usamos try-except si algo sale mal
        logica.guardar_nuevo(e1.get(), "Alta (Quemado en código)", e2.get("1.0", tk.END), e3.get())
        v2.destroy()
        actualizar_lista()

    tk.Button(v2, text="Confirmar", command=confirmar, bg="lightblue").pack(pady=10)
    tk.Button(v2, text="Cancelar", command=v2.destroy).pack()

def actualizar_lista():
    lista_tickets.delete(0, tk.END)
    for t in logica.obtener_pendientes():
        # Formato de la fila de la lista
        fila = f"[{t['pr']}] | {t['id']} | {t['p']} | Vence: {t['f']}"
        lista_tickets.insert(tk.END, fila)

def iniciar_app():
    global lista_tickets
    v = tk.Tk()
    v.title("Gestor de Tickets para Negocios")
    v.geometry("800x500")

    # --- PANEL IZQUIERDO (Estilo Gmail) ---
    panel_izq = tk.Frame(v, bg="#e0e0e0", width=200)
    panel_izq.pack(side="left", fill="y")
    
    tk.Button(panel_izq, text="+ NUEVO TICKET", command=abrir_nuevo_ticket, bg="white", font=("Arial", 10, "bold")).pack(pady=20, padx=10, fill="x")
    
    tk.Label(panel_izq, text="Filtros Prioridad", bg="#e0e0e0").pack(pady=5)
    # Más código repetitivo
    tk.Button(panel_izq, text="Alta").pack(fill="x", padx=10)
    tk.Button(panel_izq, text="Moderada").pack(fill="x", padx=10)
    
    tk.Label(panel_izq, text="Filtros Fecha", bg="#e0e0e0").pack(pady=10)
    tk.Button(panel_izq, text="Próximo a vencer").pack(fill="x", padx=10)

    # --- PANEL DERECHO (Lista de Tickets) ---
    panel_der = tk.Frame(v)
    panel_der.pack(side="right", fill="both", expand=True)

    tk.Label(panel_der, text="TICKETS PENDIENTES", font=("Arial", 14, "bold")).pack(pady=10)
    
    lista_tickets = tk.Listbox(panel_der, font=("Consolas", 11))
    lista_tickets.pack(fill="both", expand=True, padx=20, pady=10)

    v.mainloop()