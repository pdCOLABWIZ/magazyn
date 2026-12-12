import streamlit as st
from magazyn import filtruj_towary, generuj_towary, przyjecie, wydanie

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

# Dodatkowa funkcja: podsumowanie, alert niskiego stanu i wyszukiwarka
df_aktualny = st.session_state["towary"]
niskie_stany = df_aktualny.loc[df_aktualny["liczba"] <= 5]

if not niskie_stany.empty:
    lista_niskich = ", ".join(niskie_stany["nazwa"].tolist())
    st.warning(f"Niski stan magazynowy (≤ 5 szt.): {lista_niskich}")

st.subheader("Aktualny stan magazynu")
fraza = st.text_input("Filtruj po nazwie towaru", placeholder="Wpisz fragment nazwy...")
df_widok = filtruj_towary(df_aktualny, fraza)

st.dataframe(df_widok, hide_index=True)
