# CSV → boxplot (Python, pandas, matplotlib)

University team project (AGH, *Scripting languages*): a small desktop tool that loads any CSV file, keeps the numeric columns and draws a boxplot for each of them – median, quartiles, whiskers and outliers.

**Stack:** Python 3 · pandas · matplotlib · tkinter

![Example boxplot](docs/boxplot.png)

*Example output for `P1Tem05/P1Tem05_dodatki.csv` – groups A and C each have one clear outlier.*

## My part

Team: **Szymon Pierz**, Kamila Węglarz.

I wrote the CSV handling and data validation (encoding fallback to cp1250 for Polish files, skipping text columns, error when no numeric column exists) and the boxplot module (`P1Tem05_boxplot.py`). Kamila added manual data entry, PNG export, column selection and the final integration test.

## Run

```bash
pip install -r P1Tem05/P1Tem05_requirements.txt
python P1Tem05/P1Tem05.py
```

Click **"Wczytaj dane CSV"** and pick `P1Tem05_dodatki.csv` or your own file. The first row must contain column names.

The module also plugs into the course's Stat4U_2026 app: copy the files to `src/App2026N/T05`; the main app calls `eXecute(*params)` from `P1Tem05.py`.

---

### 🇵🇱 Po polsku

Projekt zespołowy z języków skryptowych na AGH: program wczytuje plik CSV, wybiera kolumny liczbowe i rysuje dla nich wykres pudełkowy. Moja część: wczytywanie i walidacja danych CSV oraz moduł wykresu. Program można też uruchomić w Geany (F5).
