import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from valuta_pb import ValutaValtoPB


class ValutaApp:
    def __init__(self, master):
        self.master = master
        self.master.title("MNB Valutaváltó - Polgár Béla - TGQ8K5")
        self.master.geometry("460x350")
        self.master.resizable(False, False)

        self.valto = ValutaValtoPB()

        self.cim_label = tk.Label(master, text="MNB Hivatalos Valutaváltó", font=("Arial", 14, "bold"))
        self.cim_label.pack(pady=12)

        self.datum_label = tk.Label(master, text="Árfolyamok betöltése...", font=("Arial", 9), fg="gray")
        self.datum_label.pack(pady=2)

        self.urlap_frame = tk.Frame(master)
        self.urlap_frame.pack(pady=15, padx=20)

        tk.Label(self.urlap_frame, text="Összeg:", font=("Arial", 10)).grid(row=0, column=0, sticky="w", pady=6)
        self.osszeg_entry = tk.Entry(self.urlap_frame, font=("Arial", 11), width=18)
        self.osszeg_entry.insert(0, "100")
        self.osszeg_entry.grid(row=0, column=1, pady=6, padx=10)
        self.osszeg_entry.bind("<Return>", self.atvaltas_esemeny)

        tk.Label(self.urlap_frame, text="Erről a valutáról:", font=("Arial", 10)).grid(row=1, column=0, sticky="w", pady=6)
        self.forras_combo = ttk.Combobox(self.urlap_frame, state="readonly", font=("Arial", 10), width=16)
        self.forras_combo.grid(row=1, column=1, pady=6, padx=10)

        tk.Label(self.urlap_frame, text="Erre a valutára:", font=("Arial", 10)).grid(row=2, column=0, sticky="w", pady=6)
        self.cel_combo = ttk.Combobox(self.urlap_frame, state="readonly", font=("Arial", 10), width=16)
        self.cel_combo.grid(row=2, column=1, pady=6, padx=10)

        self.csere_gomb = tk.Button(
            self.urlap_frame,
            text="⇅",
            font=("Segoe UI Symbol", 15, "bold"),
            bg="#e3ecf7",
            fg="#2b579a",
            activebackground="#c5d9f1",
            activeforeground="#1e3f73",
            relief="flat",
            bd=0,
            width=3,
            cursor="hand2",
            command=self.valutak_csereje
        )
        self.csere_gomb.grid(row=1, column=2, rowspan=2, padx=8, ipady=8)
        self.csere_gomb.bind("<Enter>", lambda e: self.csere_gomb.config(bg="#cfe0f5"))
        self.csere_gomb.bind("<Leave>", lambda e: self.csere_gomb.config(bg="#e3ecf7"))

        self.valtas_gomb = tk.Button(
            master,
            text="Átváltás",
            font=("Arial", 11, "bold"),
            bg="#2b579a",
            fg="white",
            activebackground="#1e3f73",
            activeforeground="white",
            relief="flat",
            width=18,
            pady=5,
            cursor="hand2",
            command=self.atvaltas_esemeny
        )
        self.valtas_gomb.pack(pady=10)

        self.eredmeny_label = tk.Label(master, text="Eredmény: -", font=("Arial", 13, "bold"), fg="#1a5e20")
        self.eredmeny_label.pack(pady=10)

        self.adatok_inicializalasa()

    def adatok_inicializalasa(self):
        try:
            valutak = self.valto.adatok_betoltese()
            self.forras_combo["values"] = valutak
            self.cel_combo["values"] = valutak

            if "EUR" in valutak:
                self.forras_combo.set("EUR")
            else:
                self.forras_combo.current(0)

            if "HUF" in valutak:
                self.cel_combo.set("HUF")
            else:
                self.cel_combo.current(0)

            most = datetime.now().strftime("%Y.%m.%d. %H:%M")
            self.datum_label.config(text=f"MNB árfolyam dátuma: {self.valto.datum} (Lekérve: {most})")
        except Exception as hiba:
            messagebox.showerror("Hálózati hiba", f"Nem sikerült lekérni az MNB árfolyamokat:\n{hiba}")

    def valutak_csereje(self):
        aktualis_forras = self.forras_combo.get()
        aktualis_cel = self.cel_combo.get()

        self.forras_combo.set(aktualis_cel)
        self.cel_combo.set(aktualis_forras)

        if self.osszeg_entry.get().strip():
            self.atvaltas_esemeny()

    def atvaltas_esemeny(self, event=None):
        try:
            osszeg_szoveg = self.osszeg_entry.get().strip()
            forras = self.forras_combo.get()
            cel = self.cel_combo.get()

            eredmeny = self.valto.valtas(osszeg_szoveg, forras, cel)
            self.eredmeny_label.config(text=f"{osszeg_szoveg} {forras} = {eredmeny:,.2f} {cel}")
        except ValueError:
            messagebox.showwarning("Hibás adat", "Kérem, érvényes pozitív számot adjon meg!")
        except Exception as hiba:
            messagebox.showerror("Hiba", f"Hiba történt az átváltás során:\n{hiba}")


if __name__ == "__main__":
    root = tk.Tk()
    app = ValutaApp(root)
    root.mainloop()