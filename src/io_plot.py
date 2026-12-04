from pathlib import Path
import pandas as pd
import matplotlib

# Ustawienie backendu niewymagającego środowiska graficznego (ważne przy testach w pytest/CI)
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def wczytaj_dane(sciezka: str | Path) -> pd.DataFrame:
    """Wczytuje dane z pliku CSV bez usuwania wierszy z brakami danych."""
    df = pd.read_csv(sciezka)
    
    wymagane_kolumny = ["czas (s)", "HR (bpm)"]
    brakujace = [kol for kol in wymagane_kolumny if kol not in df.columns]
    if brakujace:
        raise ValueError(f"Brak wymaganych kolumn w pliku CSV: {brakujace}")
        
    return df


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