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
        "opakowanie": svg_na_obraz("Opakowanie pionowe", "Ostrożnie szkło • 19 kg", "📦", "#FEE2E2"),
    },
    "Słuchawki Sony WH-1000XM5": {
        "produkt": svg_na_obraz("Sony WH-1000XM5", "Podgląd produktu", "🎧", "#EFF6FF"),
        "opakowanie": svg_na_obraz("Etui + kartonik", "Opakowanie zbiorcze • 0,6 kg", "📦", "#FEF3C7"),
    },
    "Pralka Bosch Serie 6": {
        "produkt": svg_na_obraz("Pralka Bosch Serie 6", "Podgląd produktu", "🧺", "#EFF6FF"),
        "opakowanie": svg_na_obraz("Folia + styropian + paleta", "Transport na palecie • 72 kg", "📦", "#DCFCE7"),
    },
    "Ekspres do kawy DeLonghi": {
        "produkt": svg_na_obraz("Ekspres DeLonghi", "Podgląd produktu", "☕", "#EFF6FF"),
        "opakowanie": svg_na_obraz("Karton z wypełnieniem", "Góra/dół oznaczone • 10 kg", "📦", "#FEF3C7"),
    },
    "Monitor Dell 27 cali 4K": {
        "produkt": svg_na_obraz("Monitor Dell 27\" 4K", "Podgląd produktu", "🖥️", "#EFF6FF"),
        "opakowanie": svg_na_obraz("Karton płaski", "Ostrożnie matryca • 7,5 kg", "📦", "#FEE2E2"),
    },
}


def pobierz_podglad(nazwa_towaru: str) -> dict[str, str]:
    """Zwraca zdjęcia produktu i opakowania (lub domyślny podgląd dla nowo dodanych towarów)."""
    if nazwa_towaru in PODGLADY:
        return PODGLADY[nazwa_towaru]
    return {
        "produkt": svg_na_obraz(nazwa_towaru[:28], "Nowy produkt w magazynie", "🔌", "#F1F5F9"),
        "opakowanie": svg_na_obraz("Opakowanie standardowe", "Brak zdjęcia katalogowego", "📦", "#FEF3C7"),
    }


st.set_page_config(
    page_title="Centrum Logistyczne Elektromarketu",
    layout="centered",
)

st.title("Centrum Logistyczne Elektromarketu")
st.caption("Etap 1: zarządzanie stanem magazynu w pamięci sesji")

# Generowanie danych tylko raz na sesję użytkownika
if "towary" not in st.session_state:
    st.session_state["towary"] = generuj_towary(seed=42)

# Formularz operacji magazynowych (przyjęcie / wydanie)
with st.form("formularz_magazynowy", clear_on_submit=True):
    st.subheader("Nowa operacja magazynowa")
    nazwa = st.text_input("Towar", placeholder="np. Laptop Lenovo ThinkPad 14")
    ilosc = st.number_input("Ilość", min_value=1, step=1, value=1)
    operacja = st.radio(
        "Rodzaj operacji",
        options=["Przyjęcie", "Wydanie"],
        horizontal=True,
    )
    zatwierdzono = st.form_submit_button("Wykonaj operację")

if zatwierdzono:
    try:
        if operacja == "Przyjęcie":
            st.session_state["towary"] = przyjecie(
                st.session_state["towary"], nazwa, int(ilosc)
            )
            st.success(f"Przyjęto {int(ilosc)} szt. towaru: {nazwa.strip()}.")
        else:
            st.session_state["towary"] = wydanie(
                st.session_state["towary"], nazwa, int(ilosc)
            )
            st.success(f"Wydano {int(ilosc)} szt. towaru: {nazwa.strip()}.")
    except ValueError as blad:
        st.error(str(blad))

# Alert niskiego stanu magazynowego
df_aktualny = st.session_state["towary"]
niskie_stany = df_aktualny.loc[df_aktualny["liczba"] <= 5]

if not niskie_stany.empty:
    lista_niskich = ", ".join(niskie_stany["nazwa"].tolist())
    st.warning(f"Niski stan magazynowy (≤ 5 szt.): {lista_niskich}")

# Wykres ilości produktów zamiast tabeli
st.subheader("Stan magazynu (wykres)")
fraza = st.text_input("Filtruj po nazwie towaru", placeholder="Wpisz fragment nazwy...")
df_widok = filtruj_towary(df_aktualny, fraza)

if df_widok.empty:
    st.info("Brak towarów pasujących do podanej frazy.")
else:
    st.bar_chart(
        df_widok,
        x="nazwa",
        y="liczba",
        horizontal=True,
        x_label="Liczba sztuk",
        y_label="Towar",
    )

    # Sekcja ze zdjęciami podglądowymi produktu i opakowania
    st.subheader("Podgląd produktu i opakowania")
    wybrany_towar = st.selectbox(
        "Wybierz towar",
        options=df_widok["nazwa"].tolist(),
    )

    stan_wybranego = int(
        df_widok.loc[df_widok["nazwa"] == wybrany_towar, "liczba"].iloc[0]
    )
    st.metric(label="Aktualny stan magazynowy", value=f"{stan_wybranego} szt.")

    podglad = pobierz_podglad(wybrany_towar)
    kol_produkt, kol_opakowanie = st.columns(2)

    with kol_produkt:
        st.image(
            podglad["produkt"],
            caption=f"Produkt: {wybrany_towar}",
            use_container_width=True,
        )

    with kol_opakowanie:
        st.image(
            podglad["opakowanie"],
            caption="Opakowanie logistyczne",
            use_container_width=True,
        )
