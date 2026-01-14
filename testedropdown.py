import tkinter as tk
from tkinter import ttk

def atualizar_dropdown(novos_valores):
    combo['values'] = novos_valores
    if novos_valores:
        combo.current(0)  # seleciona o primeiro item

root = tk.Tk()

valores_iniciais = ["A", "B", "C"]

combo = ttk.Combobox(root, state="readonly")
combo['values'] = valores_iniciais
combo.current(0)
combo.pack(pady=10)

btn = tk.Button(
    root,
    text="Atualizar",
    command=lambda: atualizar_dropdown(["X", "Y", "Z"])
)
btn.pack()

root.mainloop()
