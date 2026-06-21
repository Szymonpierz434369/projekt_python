import pandas as pd
import matplotlib.pyplot as plt


def wczytaj_dane(sciezka):
    """Wczytuje dane z pliku CSV i zwraca tylko kolumny liczbowe."""
    try:
        dane = pd.read_csv(sciezka)
    except UnicodeDecodeError:
        dane = pd.read_csv(sciezka, encoding="cp1250")

    dane_liczbowe = dane.select_dtypes(include="number")

    if dane_liczbowe.empty:
        raise ValueError("Plik nie zawiera kolumn liczbowych.")

    return dane_liczbowe


def utworz_wykres(dane):
    """Tworzy wykres boxplot dla wszystkich kolumn liczbowych."""
    figura, osie = plt.subplots(figsize=(7, 4.5))
    dane.boxplot(ax=osie)
    osie.set_title("Wykres boxplot")
    osie.set_xlabel("Badane grupy")
    osie.set_ylabel("Wartosci")
    osie.grid(True, linestyle="--", alpha=0.5)
    figura.tight_layout()
    return figura
