import pandas as pd


def srednie_hr(df: pd.DataFrame) -> float:
    """Oblicza średnią wartość tętna z kolumny 'HR (bpm)', pomijając braki danych."""
    if df.empty or "HR (bpm)" not in df.columns:
        return float("nan")
    
    hr_series = pd.to_numeric(df["HR (bpm)"], errors="coerce").dropna()
    if hr_series.empty:
        return float("nan")
        
    return float(hr_series.mean())


def maks_hr(df: pd.DataFrame) -> float:
    """Zwraca maksymalną wartość tętna z kolumny 'HR (bpm)', pomijając braki danych."""
    if df.empty or "HR (bpm)" not in df.columns:
        return float("nan")
    
    hr_series = pd.to_numeric(df["HR (bpm)"], errors="coerce").dropna()
    if hr_series.empty:
        return float("nan")
        
    return float(hr_series.max())