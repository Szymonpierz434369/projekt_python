# Czlonkowie zespolu: Szymon Pierz, Kamila Weglarz
# Temat 5: wykonanie wykresu boxplot

import tkinter as tk
from tkinter import filedialog, messagebox

# Ten import pozwala wstawic wykres matplotlib bezposrednio do okna tkinter.
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

try:
    # Import wymagany przy uruchamianiu programu w calej aplikacji Stat4U_2026.
    from .P1Tem05_boxplot import wczytaj_dane, wczytaj_dane_z_tekstu, utworz_wykres
except ImportError:
    # Ten import pozwala uruchomic plik bezposrednio w programie Geany.
    from P1Tem05_boxplot import wczytaj_dane, wczytaj_dane_z_tekstu, utworz_wykres


def eXecute(*lista_parametrow) -> None:
    """Uruchamia okno programu do tworzenia wykresu boxplot."""
    # Jesli program zostanie uruchomiony z glownej aplikacji, dostaje okno rodzica.
    rodzic = lista_parametrow[0] if len(lista_parametrow) > 0 else None
    okno = tk.Tk() if rodzic is None else tk.Toplevel(rodzic)

    # Podstawowe ustawienia glownego okna programu.
    okno.title("P1Tem05 - wykres boxplot")
    okno.geometry("900x700")

    # Slownik przechowuje aktualnie wczytane dane oraz ostatnio utworzony wykres.
    dane_programu = {"dane": None, "figura": None}
    # Dla kazdej kolumny liczbowej bedzie tu zapisana zmienna pola wyboru.
    zmienne_kolumn = {}

    # Krotki komunikat pokazuje uzytkownikowi aktualny stan programu.
    napis = tk.Label(
        okno,
        text="Wczytaj plik CSV albo wpisz dane recznie, aby wykonac wykres boxplot",
        font=("Arial", 13),
    )
    napis.pack(pady=8)

    # Ramka z przyciskami sluzy do podstawowej obslugi programu.
    ramka_przyciskow = tk.Frame(okno)
    ramka_przyciskow.pack(fill=tk.X, padx=10, pady=4)

    # W tej ramce pojawiaja sie pola wyboru dla kolumn liczbowych.
    ramka_kolumn = tk.LabelFrame(okno, text="Kolumny liczbowe")
    ramka_kolumn.pack(fill=tk.X, padx=10, pady=4)

    # Pole tekstowe daje mozliwosc sprawdzenia programu bez osobnego pliku CSV.
    ramka_reczna = tk.LabelFrame(okno, text="Dane wpisane recznie w formacie CSV")
    ramka_reczna.pack(fill=tk.X, padx=10, pady=4)

    # Wstawiam przykladowe dane, zeby po uruchomieniu od razu bylo co testowac.
    pole_tekstu = tk.Text(ramka_reczna, height=5)
    pole_tekstu.insert(
        "1.0",
        "Grupa_A,Grupa_B,Grupa_C\n12,15,11\n14,18,13\n15,17,12\n13,16,14",
    )
    pole_tekstu.pack(fill=tk.X, padx=5, pady=5)

    # Tutaj zostanie osadzony narysowany wykres boxplot.
    ramka_wykresu = tk.Frame(okno)
    ramka_wykresu.pack(fill=tk.BOTH, expand=True, padx=10, pady=8)

    def odswiez_liste_kolumn(dane):
        # Po wczytaniu nowych danych poprzednia lista kolumn musi zostac usunieta.
        for element in ramka_kolumn.winfo_children():
            element.destroy()

        # Dla kazdej kolumny liczbowej tworzone jest osobne pole wyboru.
        zmienne_kolumn.clear()
        for nazwa in dane.columns:
            zmienna = tk.BooleanVar(value=True)
            zmienne_kolumn[nazwa] = zmienna
            tk.Checkbutton(ramka_kolumn, text=nazwa, variable=zmienna).pack(
                side=tk.LEFT, padx=5, pady=4
            )

    def wybrane_kolumny():
        # Funkcja zwraca tylko te kolumny, ktore sa zaznaczone w oknie programu.
        return [nazwa for nazwa, zmienna in zmienne_kolumn.items() if zmienna.get()]

    def pokaz_wykres():
        # Bez danych nie ma czego rysowac, wiec pokazujemy czytelny blad.
        dane = dane_programu["dane"]
        if dane is None:
            raise ValueError("Najpierw wczytaj dane z pliku albo pola tekstowego.")

        # Wykres jest tworzony w module pomocniczym, a tutaj tylko go wyswietlamy.
        figura = utworz_wykres(dane, wybrane_kolumny())
        dane_programu["figura"] = figura

        # Przed pokazaniem nowego wykresu usuwany jest poprzedni.
        for element in ramka_wykresu.winfo_children():
            element.destroy()

        # FigureCanvasTkAgg laczy wykres matplotlib z interfejsem tkinter.
        wykres = FigureCanvasTkAgg(figura, master=ramka_wykresu)
        wykres.draw()
        wykres.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def ustaw_dane(dane, opis):
        # Wspolna funkcja dla danych z pliku i danych wpisanych recznie.
        dane_programu["dane"] = dane
        odswiez_liste_kolumn(dane)
        pokaz_wykres()
        napis.config(text=opis)

    def wybierz_plik():
        # Okno dialogowe pozwala uzytkownikowi wskazac plik CSV.
        sciezka = filedialog.askopenfilename(
            title="Wybierz plik z danymi",
            filetypes=[("Pliki CSV", "*.csv"), ("Wszystkie pliki", "*.*")],
        )

        if sciezka == "":
            return

        try:
            # Dane z pliku sa wczytywane i od razu rysowane na wykresie.
            dane = wczytaj_dane(sciezka)
            ustaw_dane(dane, "Wczytany plik: " + sciezka)
        except Exception as blad:
            messagebox.showerror("Blad", str(blad))

    def wczytaj_z_pola():
        try:
            # Tekst z pola traktowany jest tak samo jak zawartosc pliku CSV.
            dane = wczytaj_dane_z_tekstu(pole_tekstu.get("1.0", tk.END))
            ustaw_dane(dane, "Wczytano dane wpisane recznie.")
        except Exception as blad:
            messagebox.showerror("Blad", str(blad))

    def odswiez_wykres():
        try:
            # Po zmianie zaznaczonych kolumn mozna odrysowac ten sam zestaw danych.
            pokaz_wykres()
        except Exception as blad:
            messagebox.showerror("Blad", str(blad))

    def zapisz_wykres():
        # Zapis ma sens dopiero wtedy, gdy wykres zostal juz utworzony.
        if dane_programu["figura"] is None:
            messagebox.showwarning("Brak wykresu", "Najpierw utworz wykres.")
            return

        # Uzytkownik wybiera miejsce oraz nazwe pliku PNG.
        sciezka = filedialog.asksaveasfilename(
            title="Zapisz wykres",
            defaultextension=".png",
            filetypes=[("Plik PNG", "*.png")],
        )

        if sciezka == "":
            return

        try:
            # Matplotlib zapisuje aktualna figure do wskazanego pliku.
            dane_programu["figura"].savefig(sciezka)
            messagebox.showinfo("Zapisano", "Wykres zapisano do pliku PNG.")
        except Exception as blad:
            messagebox.showerror("Blad", str(blad))

    # Przyciski lacza akcje uzytkownika z funkcjami programu.
    tk.Button(ramka_przyciskow, text="Wczytaj dane CSV", command=wybierz_plik).pack(
        side=tk.LEFT, padx=5
    )
    tk.Button(ramka_przyciskow, text="Wczytaj z pola", command=wczytaj_z_pola).pack(
        side=tk.LEFT, padx=5
    )
    tk.Button(
        ramka_przyciskow,
        text="Odrysuj wybrane kolumny",
        command=odswiez_wykres,
    ).pack(side=tk.LEFT, padx=5)
    tk.Button(ramka_przyciskow, text="Zapisz PNG", command=zapisz_wykres).pack(
        side=tk.LEFT, padx=5
    )

    # Petla mainloop jest potrzebna tylko przy samodzielnym uruchomieniu pliku.
    if rodzic is None:
        okno.mainloop()


if __name__ == "__main__":
    # Sekcja testowa pozwala uruchomic program bez glownej aplikacji.
    eXecute()
