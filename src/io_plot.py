from pathlib import Path
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def wczytaj_dane(sciezka: str | Path) -> pd.DataFrame:
    """Wczytuje dane z pliku CSV i usuwa braki danych, duplikaty czasu oraz wartości spoza zakresu 30-220 bpm."""
    df = pd.read_csv(sciezka)

    wymagane_kolumny = ["czas (s)", "HR (bpm)"]
    brakujace = [kol for kol in wymagane_kolumny if kol not in df.columns]
    if brakujace:
        raise ValueError(f"Brak wymaganych kolumn w pliku CSV: {brakujace}")

    df = df.copy()
    df["czas (s)"] = pd.to_numeric(df["czas (s)"], errors="coerce")
    df["HR (bpm)"] = pd.to_numeric(df["HR (bpm)"], errors="coerce")

    # 1. Usunięcie braków w czasie i HR
    df = df.dropna(subset=["czas (s)", "HR (bpm)"])
    # 2. Usunięcie powtórzeń czasu (zostawiamy pierwszy pomiar)
    df = df.drop_duplicates(subset=["czas (s)"], keep="first")
    # 3. Filtrowanie zakresu kontrolnego 30-220 bpm
    df = df[(df["HR (bpm)"] >= 30) & (df["HR (bpm)"] <= 220)]

    return df.reset_index(drop=True)


def rysuj_wykres(df: pd.DataFrame, plik_wyjsciowy: str | Path) -> str:
    """Rysuje wykres tętna w czasie, zapisuje go jako PNG i zwraca ścieżkę do pliku."""
    sciezka_wyj = Path(plik_wyjsciowy)
    sciezka_wyj.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(10, 5))

    if not df.empty and "czas (s)" in df.columns and "HR (bpm)" in df.columns:
        czas = pd.to_numeric(df["czas (s)"], errors="coerce")
        hr = pd.to_numeric(df["HR (bpm)"], errors="coerce")
        ax.plot(czas, hr, marker="o", linestyle="-", linewidth=1.5, label="HR (bpm)")

    ax.set_title("Przebieg tętna w czasie")
    ax.set_xlabel("czas (s)")
    ax.set_ylabel("HR (bpm)")
    ax.grid(True, linestyle="--", alpha=0.6)

    fig.tight_layout()
    fig.savefig(sciezka_wyj, format="png", dpi=150)
    plt.close(fig)

    return str(sciezka_wyj)