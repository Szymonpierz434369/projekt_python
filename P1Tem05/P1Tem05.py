# Czlonkowie zespolu: Szymon Pierz, Kamila Węglarz
# Temat 5: wykonanie wykresu boxplot

import tkinter as tk
from tkinter import filedialog, messagebox

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

try:
    # Import wymagany przy uruchamianiu programu w calej aplikacji Stat4U_2026.
    from .P1Tem05_boxplot import wczytaj_dane, utworz_wykres
except ImportError:
    # Ten import pozwala uruchomic plik bezposrednio w programie Geany.
    from P1Tem05_boxplot import wczytaj_dane, utworz_wykres


def eXecute(*lista_parametrow) -> None:
    """Uruchamia proste okno programu do tworzenia wykresu boxplot."""
    rodzic = None
    if len(lista_parametrow) > 0:
        rodzic = lista_parametrow[0]

    if rodzic is None:
        okno = tk.Tk()
    else:
        okno = tk.Toplevel(rodzic)

    okno.title("P1Tem05 - wykres boxplot")
    okno.geometry("800x600")

    napis = tk.Label(
        okno,
        text="Wczytaj plik CSV, aby wykonac wykres boxplot",
        font=("Arial", 14)
    )
    napis.pack(pady=10)

    ramka_wykresu = tk.Frame(okno)
    ramka_wykresu.pack(fill=tk.BOTH, expand=True)

    def wybierz_plik():
        sciezka = filedialog.askopenfilename(
            title="Wybierz plik z danymi",
            filetypes=[("Pliki CSV", "*.csv"), ("Wszystkie pliki", "*.*")]
        )

        if sciezka == "":
            return

        try:
            dane = wczytaj_dane(sciezka)
            figura = utworz_wykres(dane)

            for element in ramka_wykresu.winfo_children():
                element.destroy()

            wykres = FigureCanvasTkAgg(figura, master=ramka_wykresu)
            wykres.draw()
            wykres.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            napis.config(text="Wczytany plik: " + sciezka)
        except Exception as blad:
            messagebox.showerror("Blad", str(blad))

    przycisk = tk.Button(okno, text="Wczytaj dane CSV", command=wybierz_plik)
    przycisk.pack(pady=10)

    if rodzic is None:
        okno.mainloop()


if __name__ == "__main__":
    eXecute()
