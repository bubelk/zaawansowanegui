import tkinter as tk
from tkinter import ttk

def show_selection(event):
    selected_value = combo.get()
    language_label.config(text=f"Wybrano język: {selected_value}")

def start_progress():
    pbar.start(10)
    status_label.config(text="Status: Proces trwa...")

def stop_progress():
    pbar.stop()
    status_label.config(text="Status: Proces zakończony.")

root = tk.Tk()
root.title("Zaawansowane GUI Ttk")

notebook = ttk.Notebook(root)
notebook.pack(pady=10, padx=10, expand=True, fill="both")

tab1 = ttk.Frame(notebook, padding="10")
tab2 = ttk.Frame(notebook, padding="10")

notebook.add(tab1, text="Karta 1: Kontrolki")
notebook.add(tab2, text="Karta 2: Postęp")

ttk.Label(tab1, text="Wybierz język:").grid(row=0, column=0, padx=5, pady=5, sticky="w")

programming_languages = ["Python", "Java", "C++", "JavaScript", "C#"]
combo = ttk.Combobox(tab1, values=programming_languages, state="readonly")
combo.current(0)  # Ustawienie domyślnej wartości
combo.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

language_label = ttk.Label(tab1, text="Wybrano język: Python")
language_label.grid(row=1, column=1, padx=5, pady=5, sticky="w")

combo.bind("<<ComboboxSelected>>", show_selection)

status_label = ttk.Label(tab2, text="Status: Oczekuje")
status_label.pack(pady=10)

pbar = ttk.Progressbar(tab2, orient="horizontal", length=300, mode="indeterminate")
pbar.pack(pady=10)

ttk.Button(tab2, text="Start Procesu", command=start_progress).pack(side="left", padx=5)
ttk.Button(tab2, text="Stop Procesu", command=stop_progress).pack(side="left", padx=5)

root.mainloop()
