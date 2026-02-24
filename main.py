import tkinter as tk
from tkinter import ttk
import datetime
import pyperclip

class PasswordGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("FACTORY Password Generator")

        self.root.geometry("400x350")
        self.root.resizable(False, False)

            # Variabili di stato
        self.auto_update = tk.BooleanVar(value=True)
        self.current_pass = tk.StringVar()

        self.setup_ui()
        self.update_loop()

    def setup_ui(self):
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill="both", expand=True)

        # Checkbox per sincronizzazione ora
        self.check_sync = ttk.Checkbutton(
            main_frame, text="Sincronizza con ora di sistema", 
            variable=self.auto_update, command=self.toggle_inputs
        )
        self.check_sync.pack(pady=10)

        # Frame per input manuali
        self.input_frame = ttk.LabelFrame(main_frame, text=" Parametri Manuali ", padding="10")
        self.input_frame.pack(fill="x", pady=10)

        # Griglia per i campi data/ora
        labels = ["Anno", "Mese", "Giorno", "Ora", "Minuto"]
        self.entries = {}
        
        for i, label in enumerate(labels):
            ttk.Label(self.input_frame, text=label).grid(row=0, column=i, padx=5)
            entry = ttk.Entry(self.input_frame, width=6, justify="center")
            entry.grid(row=1, column=i, padx=2)
            self.entries[label.lower()] = entry

        # Campo Password
        ttk.Label(main_frame, text="Password Generata:", font=("Segoe UI", 10, "bold")).pack(pady=(20, 5))
        self.pass_display = ttk.Entry(main_frame, textvariable=self.current_pass, 
                                     font=("Consolas", 12), justify="center", state="readonly")
        self.pass_display.pack(fill="x", pady=5)

        # Bottone Copia
        self.btn_copy = ttk.Button(main_frame, text="Copia Password", command=self.copy_to_clipboard)
        self.btn_copy.pack(pady=10)

        self.toggle_inputs() # Imposta stato iniziale

    def toggle_inputs(self):
        state = "disabled" if self.auto_update.get() else "normal"
        for entry in self.entries.values():
            entry.config(state=state)
        
        if not self.auto_update.get():
            # Popola con l'ora attuale al momento del distacco
            now = datetime.datetime.now()
            self.entries['anno'].delete(0, tk.END); self.entries['anno'].insert(0, now.year)
            self.entries['mese'].delete(0, tk.END); self.entries['mese'].insert(0, f"{now.month:02d}")
            self.entries['giorno'].delete(0, tk.END); self.entries['giorno'].insert(0, f"{now.day:02d}")
            self.entries['ora'].delete(0, tk.END); self.entries['ora'].insert(0, f"{now.hour:02d}")
            self.entries['minuto'].delete(0, tk.END); self.entries['minuto'].insert(0, f"{now.minute:02d}")

    def update_loop(self):
        if self.auto_update.get():
            now = datetime.datetime.now()
            self.generate_string(now.year, now.month, now.day, now.hour, now.minute)
        else:
            try:
                self.generate_string(
                    self.entries['anno'].get(), self.entries['mese'].get(),
                    self.entries['giorno'].get(), self.entries['ora'].get(),
                    self.entries['minuto'].get()
                )
            except:
                pass # Evita errori durante la digitazione manuale
        
        self.root.after(1000, self.update_loop) # Aggiorna ogni secondo

    def generate_string(self, y, m, d, hh, mm):
        # Formattazione rigorosa FACT-YYYYMMDD HHMM-ORY
        res = f"FACT-{y}{int(m):02d}{int(d):02d} {int(hh):02d}{int(mm):02d}-ORY"
        self.current_pass.set(res)

    def copy_to_clipboard(self):
        pyperclip.copy(self.current_pass.get())
        self.btn_copy.config(text="Copiato!")
        self.root.after(2000, lambda: self.btn_copy.config(text="Copia Password"))

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGenerator(root)
    root.mainloop()