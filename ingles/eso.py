import tkinter as tk
from tkinter import messagebox

# Diccionario de verbos irregulares
irregular_verbs = {
    "eat": ("ate", "eaten", "comer"),
    "go": ("went", "gone", "ir"),
    "see": ("saw", "seen", "ver"),
    "write": ("wrote", "written", "escribir"),
    "run": ("ran", "run", "correr"),
}

def transform_verb():
    verb = entry_infinitive.get().lower()
    if verb in irregular_verbs:
        past_simple, past_participle, spanish = irregular_verbs[verb]
        entry_past_simple.config(state="normal")
        entry_past_participle.config(state="normal")
        entry_spanish.config(state="normal")

        entry_past_simple.delete(0, tk.END)
        entry_past_participle.delete(0, tk.END)
        entry_spanish.delete(0, tk.END)

        entry_past_simple.insert(0, past_simple)
        entry_past_participle.insert(0, past_participle)
        entry_spanish.insert(0, spanish)

        entry_past_simple.config(state="readonly")
        entry_past_participle.config(state="readonly")
        entry_spanish.config(state="readonly")
    else:
        messagebox.showerror("Error", "Escoge un verbo bien, down.")

# Ventana principal
root = tk.Tk()
root.title("Irregular Verbs Transformer")

# Caja de texto para infinitivo
tk.Label(root, text="Verb (Infinitive)").pack()
entry_infinitive = tk.Entry(root)
entry_infinitive.pack()

# Botón
tk.Button(root, text="TRANSFORM VERB", command=transform_verb).pack()

# Cajas de texto de resultados
tk.Label(root, text="Past Simple").pack()
entry_past_simple = tk.Entry(root, state="readonly")
entry_past_simple.pack()

tk.Label(root, text="Past Participle").pack()
entry_past_participle = tk.Entry(root, state="readonly")
entry_past_participle.pack()

tk.Label(root, text="Spanish").pack()
entry_spanish = tk.Entry(root, state="readonly")
entry_spanish.pack()

root.mainloop()
