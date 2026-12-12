import base64
import streamlit as st
from magazyn import filtruj_towary, generuj_towary, przyjecie, wydanie


def svg_na_obraz(tytul: str, podtytul: str, ikona: str, kolor_tla: str) -> str:
    """Tworzy prosty obrazek podglądowy (SVG) jako data URI obsługiwany przez st.image."""
    svg = f"""
    <svg xmlns="http://www.w3.org/2000/svg" width="420" height="240" viewBox="0 0 420 240">
        <rect width="420" height="240" rx="16" fill="{kolor_tla}" />
        <rect x="14" y="14" width="392" height="212" rx="12" fill="none" stroke="#CBD5E1" stroke-width="2" />
        <text x="210" y="105" font-size="64" text-anchor="middle">{ikona}</text>
        <text x="210" y="160" font-family="Arial, sans-serif" font-size="18" font-weight="bold"
              fill="#0F172A" text-anchor="middle">{tytul}</text>
        <text x="210" y="188" font-family="Arial, sans-serif" font-size="13"
              fill="#475569" text-anchor="middle">{podtytul}</text>
    </svg>
    """.strip()
    zakodowany = base64.b64encode(svg.encode("utf-8")).decode("utf-8")
    return f"data:image/svg+xml;base64,{zakodowany}"


# Słownik podglądów: możesz podmienić dowolną wartość na URL zdjęcia (https://...)
# lub ścieżkę do pliku w repozytorium (np. "img/laptop.png").
PODGLADY = {
    "Smartfon Samsung Galaxy S25": {
        "produkt": svg_na_obraz("Smartfon Galaxy S25", "Podgląd produktu", "📱", "#EFF6FF"),
        "opakowanie": svg_na_obraz("Pudełko detaliczne", "Karton plombowany • 0,4 kg", "📦", "#FEF3C7"),
    },
    "Laptop Lenovo ThinkPad 14": {
        "produkt": svg_na_obraz("Laptop ThinkPad 14", "Podgląd produktu", "💻", "#EFF6FF"),
        "opakowanie": svg_na_obraz("Karton transportowy", "Wkładka piankowa • 2,3 kg", "📦", "#FEF3C7"),
    },
    "Telewizor LG OLED 55 cali": {
        "produkt": svg_na_obraz("Telewizor LG OLED 55\"", "Podgląd produktu", "📺", "#EFF6FF"),
        "opakowanie": svg_na_obraz("Opakowanie pionowe", "Ostro
