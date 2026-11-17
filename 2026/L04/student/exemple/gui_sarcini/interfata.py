import tkinter as tk
from tkinter import messagebox
from logica import creeaza_sarcina

class Aplicatie:
    def __init__(self, root):
        self.sarcini = []
        self.urmatorul_id = 1
        self.intrare = tk.Entry(root)
        self.intrare.pack(padx=12, pady=8)
        tk.Button(root, text="Adaugă",
                  command=self.adauga).pack()
        self.lista = tk.Listbox(root, width=45)
        self.lista.pack(padx=12, pady=8)

    def adauga(self):
        try:
            sarcina = creeaza_sarcina(
                self.urmatorul_id, self.intrare.get())
        except ValueError as eroare:
            messagebox.showerror("Date invalide", str(eroare))
            return
        self.sarcini.append(sarcina)
        self.urmatorul_id += 1
        self.lista.insert(tk.END, sarcina["titlu"])
        self.intrare.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Sarcini PCLP")
    aplicatie = Aplicatie(root)
    root.mainloop()
