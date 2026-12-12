import random
import pandas as pd


def generuj_towary(seed: int = 42) -> pd.DataFrame:
    """Generuje powtarzalny stan początkowy magazynu elektromarketu."""
    rng = random.Random(seed)

    nazwy = [
        "Smartfon Samsung Galaxy S25",
        "Laptop Lenovo ThinkPad 14",
        "Telewizor LG OLED 55 cali",
        "Słuchawki Sony WH-1000XM5",
        "Pralka Bosch Serie 6",
        "Ekspres do kawy DeLonghi",
        "Monitor Dell 27 cali 4K",
    ]

    # Losujemy początkową liczbę sztuk dla każdego produktu (od 3 do 25)
    liczby = [rng.randint(3, 25) for _ in nazwy]

    return pd.DataFrame(
        {
            "nazwa": nazwy,
            "liczba": pd.Series(liczby, dtype="int64"),
        }
    )


def przyjecie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    """Zwiększa stan istniejącego towaru lub dopisuje nowy towar do tabeli."""
    czysta_nazwa = nazwa.strip()
    if not czysta_nazwa:
        raise ValueError("Nazwa towaru nie może być pusta.")
    if n <= 0:
        raise ValueError("Liczba przyjmowanych sztuk musi być większa od zera.")

    wynik = df.copy()
    maska = wynik["nazwa"] == czysta_nazwa

    if maska.any():
        # Aktualizacja bez przypisań łańcuchowych (bezpieczne w pandas 3.x)
        wynik.loc[maska, "liczba"] = wynik.loc[maska, "liczba"] + int(n)
    else:
        # Dopisanie nowego wiersza przez pd.concat
        nowy_wiersz = pd.DataFrame(
            {
                "nazwa": [czysta_nazwa],
                "liczba": pd.Series([int(n)], dtype="int64"),
            }
        )
        wynik = pd.concat([wynik, nowy_wiersz], ignore_index=True)

    return wynik


def wydanie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    """Zmniejsza stan towaru. Zgłasza ValueError przy braku towaru lub zbyt małym stanie."""
    czysta_nazwa = nazwa.strip()
    if not czysta_nazwa:
        raise ValueError("Nazwa towaru nie może być pusta.")
    if n <= 0:
        raise ValueError("Liczba wydawanych sztuk musi być większa od zera.")

    wynik = df.copy()
    maska = wynik["nazwa"] == czysta_nazwa

    if not maska.any():
        raise ValueError(f"Towar „{czysta_nazwa}” nie istnieje w magazynie.")

    aktualny_stan = int(wynik.loc[maska, "liczba"].iloc[0])
    if n > aktualny_stan:
        raise ValueError(
            f"Za mało towaru „{czysta_nazwa}”. "
            f"Na stanie: {aktualny_stan} szt., próba wydania: {n} szt."
        )

    # Przy stanie 0 wiersz pozostaje w tabeli
    wynik.loc[maska, "liczba"] = aktualny_stan - int(n)
    return wynik


def filtruj_towary(df: pd.DataFrame, fraza: str) -> pd.DataFrame:
    """Zwraca kopię tabeli przefiltrowaną po fragmencie nazwy (funkcja dodatkowa)."""
    tekst = fraza.strip()
    if not tekst:
        return df.copy()
    maska = df["nazwa"].str.contains(tekst, case=False, na=False, regex=False)
    return df.loc[maska].copy()
