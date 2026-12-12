import base64
import html
import streamlit as st
from magazyn import filtruj_towary, generuj_towary, przyjecie, wydanie


def wstrzyknij_style_rwd() -> None:
    """Dodaje responsywne style CSS dla ekranów PC oraz smartfonów w proporcjach 9:16."""
    st.markdown(
        """
        <style>
        /* Kontener główny: szeroki i czytelny na PC */
        .block-container {
            max-width: 1140px;
            padding-top: 1.8rem;
            padding-bottom: 2.5rem;
        }

        /* Baner powitalny centrum logistycznego */
        .hero-box {
            background: linear-gradient(135deg, #0F172A 0%, #1E3A8A 60%, #0284C7 100%);
            color: #F8FAFC;
            padding: 1.6rem 1.8rem;
            border-radius: 16px;
            margin-bottom: 1.2rem;
            box-shadow: 0 8px 24px rgba(15, 23, 42, 0.14);
        }
        .hero-badge {
            display: inline-block;
            background: rgba(255, 255, 255, 0.16);
            color: #E0F2FE;
            padding: 0.25rem 0.7rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
            letter-spacing: 0.03em;
            margin-bottom: 0.65rem;
        }
        .hero-title {
            margin: 0 0 0.45rem 0;
            font-size: 1.85rem;
            line-height: 1.2;
            font-weight: 700;
            color: #FFFFFF;
        }
        .hero-desc {
            margin: 0;
            font-size: 0.98rem;
            line-height: 1.5;
            color: #E2E8F0;
        }

        /* Siatka atutów firmy (4 kolumny na PC) */
        .atuty-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 0.85rem;
            margin-bottom: 1.1rem;
        }
        .atut-karta {
            background-color: var(--secondary-background-color);
            border: 1px solid rgba(148, 163, 184, 0.28);
            border-radius: 12px;
            padding: 0.95rem 1rem;
        }
        .atut-ikona {
            font-size: 1.35rem;
            margin-bottom: 0.3rem;
        }
        .atut-wartosc {
            font-size: 1.15rem;
            font-weight: 700;
            color: var(--text-color);
            margin-bottom: 0.2rem;
        }
        .atut-opis {
            font-size: 0.82rem;
            line-height: 1.35;
            color: var(--text-color);
            opacity: 0.8;
        }

        /* Wygodniejsze przyciski na ekranach dotykowych */
        div[data-testid="stFormSubmitButton"] > button {
            width: 100%;
            min-height: 46px;
            font-weight: 600;
            border-radius: 10px;
        }

        /* Tablety i węższe okna PC */
        @media (max-width: 960px) {
            .atuty-grid {
                grid-template-columns: repeat(2, 1fr);
            }
        }

        /* Smartfony w pionie (w tym proporcje 9:16) */
        @media (max-width: 640px), (max-aspect-ratio: 10/16) {
            .block-container {
                padding-top: 1rem;
                padding-left: 0.85rem;
                padding-right: 0.85rem;
                padding-bottom: 2rem;
            }
            .hero-box {
                padding: 1.15rem 1.1rem;
                border-radius: 14px;
            }
            .hero-title {
                font-size: 1.35rem;
            }
            .hero-desc {
                font-size: 0.88rem;
            }
            .atuty-grid {
                grid-template-columns: repeat(2, 1fr);
                gap: 0.6rem;
            }
            .atut-karta {
                padding: 0.75rem 0.8rem;
            }
            .atut-wartosc {
                font-size: 1rem;
            }
            .atut-opis {
                font-size: 0.76rem;
            }
            /* Większe pola klikalne pod obsługę kciukiem */
            input, textarea, select {
                font-size: 16px !important;
            }
            div[data-testid="stFormSubmitButton"] > button {
                min-height: 50px;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def pokaz_sekcje_o_centrum() -> None:
    """Wyświetla wizytówkę oraz najważniejsze atuty Centrum Logistycznego."""
    st.markdown(
        """
        <div class="hero-box">
            <div class="hero-badge">ISO 9001 • HUB DYSTRYBUCYJNY RTV / AGD</div>
            <div class="hero-title">Centrum Logistyczne Elektromarketu</div>
            <p class="hero-desc">
                Nowoczesny magazyn wysokiego składowania obsługujący sprzedaż internetową i sieć salonów.
                Łączymy automatyzację kompletacji z bezpiecznym pakowaniem wrażliwej elektroniki.
            </p>
        </div>

        <div class="atuty-grid">
            <div class="atut-karta">
                <div class="atut-ikona">⚡</div>
                <div class="atut-wartosc">Wysyłka w 24h</div>
                <div class="atut-opis">Zamówienia złożone do 16:00 wyjeżdżają tego samego dnia.</div>
            </div>
            <div class="atut-karta">
                <div class="atut-ikona">✅</div>
                <div class="atut-wartosc">99,8% zgodności</div>
                <div class="atut-opis">Podwójna weryfikacja kodów EAN i numerów seryjnych przed wydaniem.</div>
            </div>
            <div class="atut-karta">
                <div class="atut-ikona">🌱</div>
                <div class="atut-wartosc">100% zielonej energii</div>
                <div class="atut-opis">Hala zasilana fotowoltaiką oraz kartony pochodzące z recyklingu.</div>
            </div>
            <div class="atut-karta">
                <div class="atut-ikona">🛡️</div>
                <div class="atut-wartosc">Bezpieczny transport</div>
                <div class="atut-opis">Dedykowane strefy paletowe dla AGD i pionowe stelaże dla ekranów OLED.</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Rozwijane szczegóły – na smartfonie 9:16 nie wydłużają niepotrzebnie górnej części ekranu
    with st.expander("Dlaczego klienci i partnerzy wybierają nasze centrum logistyczne?"):
        st.markdown(
            """
            * **Automatyczna sortownia:** obsługujemy do **12 000 paczek dziennie** z pełnym śledzeniem statusu na każdym etapie.
            * **Kontrola mikroklimatu:** stała temperatura i wilgotność w hali chronią elektronikę użytkową przed uszkodzeniami.
            * **Ekologiczna flota i opakowania:** redukujemy puste przestrzenie w paczkach i korzystamy z biodegradowalnych wypełniaczy.
            * **Wsparcie 7 dni w tygodniu:** zespół dyspozytorów monitoruje terminowość dostaw do sklepów stacjonarnych i kurierów.
            """
        )


def svg_na_obraz(tytul: str, podtytul: str, ikona: str, kolor_tla: str) -> str:
    """Tworzy prosty obrazek podglądowy (SVG) jako data URI obsługiwany przez st.image."""
    bezpieczny_tytul = html.escape(tytul)
    bezpieczny_podtytul = html.escape(podtytul)
    svg = f"""
    <svg xmlns="http://www.w3.org/2000/svg" width="420" height="240" viewBox="0 0 420 240">
        <rect width="420" height="240" rx="16" fill="{kolor_tla}" />
        <rect x="14" y="14" width="392" height="212" rx="12" fill="none" stroke="#CBD5E1" stroke-width="2" />
        <text x="210" y="105" font-size="64" text-anchor="middle">{ikona}</text>
        <text x="210" y="160" font-family="Arial, sans-serif" font-size="18" font-weight="bold"
              fill="#0F172A" text-anchor="middle">{bezpieczny_tytul}</text>
        <text x="210" y="188" font-family="Arial, sans-serif" font-size="13"
              fill="#475569" text-anchor="middle">{bezpieczny_podtytul}</text>
    </svg>
    """.strip()
    zakodowany = base64.b64encode(svg.encode("utf-8")).decode("utf-8")
    return f"data:image/svg+xml;base64,{zakodowany}"


# Słownik podglądów: możesz podmienić dowolną wartość na URL zdjęcia (https://...)
# lub ścieżkę do pliku w repozytorium (np. "images/laptop.png").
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


# Layout "wide" + ograniczenie max-width w CSS zapewnia wygodny widok na PC
# i pełne wykorzystanie szerokości ekranu na smartfonach 9:16.
st.set_page_config(
    page_title="Centrum Logistyczne Elektromarketu",
    page_icon="📦",
    layout="wide",
)

wstrzyknij_style_rwd()
pokaz_sekcje_o_centrum()

# Generowanie danych tylko raz na sesję użytkownika
if "towary" not in st.session_state:
    st.session_state["towary"] = generuj_towary(seed=42)

# Na PC: formularz po lewej, wykres po prawej.
# Na smartfonie 9:16: Streamlit automatycznie układa kolumny pionowo jedna pod drugą.
kol_formularz, kol_wykres = st.columns([1, 1.45], gap="large")

with kol_formularz:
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

with kol_wykres:
    st.subheader("Stan magazynu (wykres)")
    fraza = st.text_input(
        "Filtruj po nazwie towaru",
        placeholder="Wpisz fragment nazwy...",
    )
    df_widok = filtruj_towary(st.session_state["towary"], fraza)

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

st.divider()

# Sekcja ze zdjęciami podglądowymi produktu i opakowania
st.subheader("Podgląd produktu i opakowania")
if df_widok.empty:
    st.info("Wyczyść filtr powyżej, aby zobaczyć podgląd produktów i opakowań.")
else:
    kol_wybor, kol_metryka = st.columns([2, 1], gap="medium")
    with kol_wybor:
        wybrany_towar = st.selectbox(
            "Wybierz towar",
            options=df_widok["nazwa"].tolist(),
        )
    with kol_metryka:
        stan_wybranego = int(
            df_widok.loc[df_widok["nazwa"] == wybrany_towar, "liczba"].iloc[0]
        )
        st.metric(label="Aktualny stan", value=f"{stan_wybranego} szt.")

    podglad = pobierz_podglad(wybrany_towar)
    kol_produkt, kol_opakowanie = st.columns(2, gap="medium")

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
