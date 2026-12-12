from io import StringIO

# Biblioteki zewnetrzne sluza do obslugi tabel i rysowania wykresu.
import matplotlib.pyplot as plt
import pandas as pd


def tylko_kolumny_liczbowe(dane):
    """Zwraca kopie ramki danych ograniczona do kolumn liczbowych."""
    # Boxplot ma sens tylko dla danych liczbowych, dlatego tekstowe kolumny pomijam.
    dane_liczbowe = dane.select_dtypes(include="number")

    # Jezeli po odfiltrowaniu nic nie zostanie, uzytkownik dostaje jasny komunikat.
    if dane_liczbowe.empty:
        raise ValueError("Dane nie zawieraja kolumn liczbowych.")

    return dane_liczbowe


def wczytaj_dane(sciezka):
    """Wczytuje dane z pliku CSV i zwraca tylko kolumny liczbowe."""
    try:
        # Najpierw probuje standardowego odczytu pliku CSV.
        dane = pd.read_csv(sciezka)
    except UnicodeDecodeError:
        # Ten wariant pomaga przy plikach zapisanych w starszym kodowaniu Windows.
        dane = pd.read_csv(sciezka, encoding="cp1250")

    return tylko_kolumny_liczbowe(dane)


def wczytaj_dane_z_tekstu(tekst):
    """Wczytuje dane CSV wpisane recznie w polu tekstowym."""
    # Puste pole tekstowe nie powinno byc dalej przetwarzane.
    if tekst.strip() == "":
        raise ValueError("Nie wpisano danych.")

    # StringIO pozwala pandas czytac tekst tak, jakby byl plikiem.
    dane = pd.read_csv(StringIO(tekst))
    return tylko_kolumny_liczbowe(dane)


def utworz_wykres(dane, kolumny=None):
    """Tworzy wykres boxplot dla wybranych kolumn liczbowych."""
    # Jezeli uzytkownik zaznaczyl kolumny, wykres powstaje tylko dla nich.
    if kolumny is not None and len(kolumny) > 0:
        dane = dane.loc[:, kolumny]

    # Zabezpieczenie przed rysowaniem pustego wykresu.
    if dane.empty:
        raise ValueError("Nie wybrano danych do narysowania wykresu.")

    # Tworze figure i osie, a pandas rysuje na nich gotowy boxplot.
    figura, osie = plt.subplots(figsize=(7.5, 4.8))
    dane.boxplot(ax=osie)

    # Opisy osi i siatka ulatwiaja odczytanie wartosci na wykresie.
    osie.set_title("Wykres boxplot")
    osie.set_xlabel("Badane grupy")
    osie.set_ylabel("Wartosci")
    osie.grid(True, linestyle="--", alpha=0.5)

    # tight_layout ogranicza nachodzenie napisow na brzegi okna.
    figura.tight_layout()
    return figura
