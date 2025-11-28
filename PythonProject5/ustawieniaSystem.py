import tkinter as tk
from tkinter import ttk

def save_settings():
    pbar.start(10)
    save_button.config(state="disabled")
    print("Trwa zapisywanie ustawień...")
    root.after(3000, stop_progress)

def stop_progress():
    pbar.stop()
    save_button.config(state="normal")
    print("Ustawienia zapisane")

root = tk.Tk()
root.title("Okno Ustawień")
root.geometry("400x300")

notebook = ttk.Notebook(root)
notebook.pack(padx=10, pady=10, expand=True, fill="both")

appearance_tab = ttk.Frame(notebook, padding=10)
notebook.add(appearance_tab, text="Wygląd")

ttk.Label(appearance_tab, text="Motyw aplikacji:").grid(row=0, column=0, sticky="w", pady=5)
theme_combo = ttk.Combobox(appearance_tab, values=["Jasny", "Ciemny", "Systemowy"], state="readonly")
theme_combo.current(0)
theme_combo.grid(row=0, column=1, pady=5, padx=10, sticky="ew")

high_contrast_var = tk.BooleanVar()
ttk.Checkbutton(appearance_tab, text="Włącz Wysoki Kontrast", variable=high_contrast_var).grid(row=1, column=0, columnspan=2, pady=10, sticky="w")

privacy_tab = ttk.Frame(notebook, padding=10)
notebook.add(privacy_tab, text="Prywatność")

ttk.Label(privacy_tab, text="Poziom udostępniania danych:").pack(anchor="w", pady=5)

ttk.Radiobutton(privacy_tab, text="Wszystkie", value="Wszystkie").pack(anchor="w")
ttk.Radiobutton(privacy_tab, text="Anonimowe", value="Anonimowe").pack(anchor="w")
ttk.Radiobutton(privacy_tab, text="Żadne", value="Żadne").pack(anchor="w")

status_frame = ttk.Frame(root, padding=10)
status_frame.pack(fill="x", side="bottom")

pbar = ttk.Progressbar(status_frame, orient="horizontal", length=300, mode="indeterminate")
pbar.pack(pady=5)

save_button = ttk.Button(status_frame, text="Zapisz Ustawienia", command=save_settings)
save_button.pack()

root.mainloop()
