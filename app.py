import base64
import html
import streamlit as st
from magazyn import filtruj_towary, generuj_towary, przyjecie, wydanie


def wstrzyknij_style_rwd() -> None:
    """Style CSS: paleta biało-czarno-niebiesko-zielona, pełny ekran PC i format 9:16 na smartfonach."""
    st.markdown(
        """
        <style>
        /* Zmienne kolorystyczne: biel, czerń, niebieski, zielony */
        :root {
            --kolor-bialy: #FFFFFF;
            --kolor-tlo: #F8FAFC;
            --kolor-czarny: #0B0F17;
            --kolor-tekst: #111827;
            --kolor-niebieski: #1D4ED8;
            --kolor-niebieski-ciemny: #1E3A8A;
            --kolor-zielony: #16A34A;
            --kolor-zielony-jasny: #DCFCE7;
            --kolor-obramowanie: #E2E8F0;
        }

        /* Główne tło aplikacji */
        .stApp {
            background-color: var(--kolor-tlo);
            color: var(--kolor-tekst);
        }

        /* Pełna szerokość ekranu na PC + odstęp od górnego paska Streamlit (Share / Fork / GitHub) */
        .block-container,
        .stMainBlockContainer {
            max-width: 100% !important;
            width: 100% !important;
            padding-top: 4.25rem !important;
            padding-bottom: 1.8rem;
            padding-left: 1.75rem;
            padding-right: 1.75rem;
        }

        /* Nagłówki sekcji w głębokiej czerni */
        h2, h3 {
            color: var(--kolor-czarny) !important;
            letter-spacing: -0.01em;
        }

        /* Baner powitalny: czerń przechodząca w głęboki niebieski + zielony akcent statusu */
        .hero-box {
            background: linear-gradient(125deg, #0B0F17 0%, #0F172A 48%, #1D4ED8 100%);
            color: var(--kolor-bialy);
            padding: 1.3rem 1.7rem;
            border-radius: 14px;
            border-bottom: 4px solid var(--kolor-zielony);
            margin-top: 0.25rem;
            margin-bottom: 0.95rem;
            box-shadow: 0 10px 26px rgba(11, 15, 23, 0.16);
        }
        .hero-badge {
            display: inline-block;
            background: rgba(22, 163, 74, 0.18);
            color: #86EFAC;
            border: 1px solid rgba(34, 197, 94, 0.45);
            padding: 0.22rem 0.7rem;
            border-radius: 999px;
            font-size: 0.76rem;
            font-weight: 700;
            letter-spacing: 0.04em;
            margin-bottom: 0.5rem;
        }
        .hero-title {
            margin: 0 0 0.35rem 0;
            font-size: 1.75rem;
            line-height: 1.2;
            font-weight: 700;
            color: var(--kolor-bialy);
        }
        .hero-desc {
            margin: 0;
            font-size: 0.95rem;
            line-height: 1.45;
            color: #E2E8F0;
        }

        /* Siatka atutów firmy (4 białe karty na PC) */
        .atuty-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 0.85rem;
            margin-bottom: 0.9rem;
        }
        .atut-karta {
            background-color: var(--kolor-bialy);
            border: 1px solid var(--kolor-obramowanie);
            border-top: 3px solid var(--kolor-niebieski);
            border-radius: 12px;
            padding: 0.9rem 1rem;
            box-shadow: 0 2px 8px rgba(11, 15, 23, 0.04);
        }
        .atut-karta.akcent-zielony {
            border-top-color: var(--kolor-zielony);
        }
        .atut-ikona {
            font-size: 1.25rem;
            margin-bottom: 0.25rem;
        }
        .atut-wartosc {
            font-size: 1.08rem;
            font-weight: 700;
            color: var(--kolor-czarny);
            margin-bottom: 0.15rem;
        }
        .atut-opis {
            font-size: 0.82rem;
            line-height: 1.35;
            color: #374151;
        }

        /* Sekcja kontaktowa i rejestrowa: 6 kafelków (3x2 na PC) */
        .kontakt-naglowek {
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 0.5rem;
            margin-bottom: 0.8rem;
        }
        .kontakt-tytul {
            font-size: 1.25rem;
            font-weight: 700;
            color: var(--kolor-czarny);
            margin: 0;
        }
        .kontakt-znacznik {
            font-size: 0.78rem;
            font-weight: 600;
            color: var(--kolor-bialy);
            background-color: var(--kolor-czarny);
            padding: 0.22rem 0.65rem;
            border-radius: 999px;
            border-left: 3px solid var(--kolor-zielony);
        }
        .kontakt-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 0.85rem;
            margin-bottom: 0.5rem;
        }
        .kontakt-karta {
            background-color: var(--kolor-bialy);
            border: 1px solid var(--kolor-obramowanie);
            border-left: 4px solid var(--kolor-niebieski);
            border-radius: 12px;
            padding: 0.95rem 1.05rem;
            box-shadow: 0 2px 8px rgba(11, 15, 23, 0.04);
            overflow-wrap: anywhere;
        }
        .kontakt-karta.akcent-zielony {
            border-left-color: var(--kolor-zielony);
        }
        .kontakt-karta-naglowek {
            display: flex;
            align-items: center;
            gap: 0.45rem;
            font-size: 0.96rem;
            font-weight: 700;
            color: var(--kolor-czarny);
            margin-bottom: 0.45rem;
        }
        .kontakt-linia {
            font-size: 0.84rem;
            line-height: 1.5;
            color: #374151;
            margin: 0.12rem 0;
        }
        .kontakt-linia strong {
            color: var(--kolor-czarny);
        }
        .kontakt-kod {
            display: inline-block;
            background-color: #EFF6FF;
            color: var(--kolor-niebieski-ciemny);
            font-family: monospace;
            font-size: 0.82rem;
            font-weight: 600;
            padding: 0.08rem 0.4rem;
            border-radius: 5px;
        }
        .kontakt-karta.akcent-zielony .kontakt-kod {
            background-color: var(--kolor-zielony-jasny);
            color: #14532D;
        }

        /* Formularz w czystej białej karcie */
        div[data-testid="stForm"] {
            background-color: var(--kolor-bialy);
            border: 1px solid var(--kolor-obramowanie);
            border-radius: 12px;
            padding: 1.15rem 1.2rem;
            box-shadow: 0 2px 8px rgba(11, 15, 23, 0.04);
        }

        /* Przycisk zatwierdzania: niebieski z białym tekstem, po najechaniu czerń */
        div[data-testid="stFormSubmitButton"] > button {
            width: 100%;
            min-height: 46px;
            font-weight: 600;
            border-radius: 10px;
            background-color: var(--kolor-niebieski);
            color: var(--kolor-bialy);
            border: 1px solid var(--kolor-niebieski);
            transition: background-color 0.2s ease, border-color 0.2s ease;
        }
        div[data-testid="stFormSubmitButton"] > button:hover {
            background-color: var(--kolor-czarny);
            border-color: var(--kolor-czarny);
            color: var(--kolor-bialy);
        }

        /* Metryka aktualnego stanu: biała karta z zielonym paskiem po lewej */
        div[data-testid="stMetric"] {
            background-color: var(--kolor-bialy);
            border: 1px solid var(--kolor-obramowanie);
            border-left: 4px solid var(--kolor-zielony);
            border-radius: 10px;
            padding: 0.75rem 1rem;
        }
        div[data-testid="stMetricValue"] {
            color: var(--kolor-czarny);
            font-weight: 700;
        }

        /* Rozwijany panel informacyjny */
        div[data-testid="stExpander"] {
            background-color: var(--kolor-bialy);
            border: 1px solid var(--kolor-obramowanie);
            border-radius: 10px;
        }

        /* Tablety i węższe okna PC */
        @media (max-width: 1024px) {
            .atuty-grid {
                grid-template-columns: repeat(2, 1fr);
            }
            .kontakt-grid {
                grid-template-columns: repeat(2, 1fr);
            }
        }

        /* Smartfony w pionie (format 9:16) */
        @media (max-width: 640px), (max-aspect-ratio: 10/16) {
            .block-container,
            .stMainBlockContainer {
                padding-top: 4rem !important;
                padding-left: 0.8rem;
                padding-right: 0.8rem;
                padding-bottom: 1.8rem;
            }
            .hero-box {
                padding: 1.1rem 1rem;
                border-radius: 12px;
            }
            .hero-title {
                font-size: 1.32rem;
            }
            .hero-desc {
                font-size: 0.86rem;
            }
            .atuty-grid {
                grid-template-columns: repeat(2, 1fr);
                gap: 0.55rem;
            }
            .atut-karta {
                padding: 0.7rem 0.75rem;
            }
            .atut-wartosc {
                font-size: 0.98rem;
            }
            .atut-opis {
                font-size: 0.75rem;
            }
            /* Na wąskim ekranie 9:16 kafelki kontaktowe w 1 kolumnie zapewniają czytelność e-maili i numerów */
            .kontakt-grid {
                grid-template-columns: 1fr;
                gap: 0.65rem;
            }
            .kontakt-karta {
                padding: 0.85rem 0.9rem;
            }
            /* Zapobiega automatycznemu przybliżaniu ekranu przy wpisywaniu na telefonie */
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
            <div class="hero-badge">● ISO 9001 • HUB DYSTRYBUCYJNY RTV / AGD</div>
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
            <div class="atut-karta akcent-zielony">
                <div class="atut-ikona">✅</div>
                <div class="atut-wartosc">99,8% zgodności</div>
                <div class="atut-opis">Podwójna weryfikacja kodów EAN i numerów seryjnych przed wydaniem.</div>
            </div>
            <div class="atut-karta akcent-zielony">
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

    with st.expander("Dlaczego klienci i partnerzy wybierają nasze centrum logistyczne?"):
        st.markdown(
            """
            * **Automatyczna sortownia:** obsługujemy do **12 000 paczek dziennie** z pełnym śledzeniem statusu na każdym etapie.
            * **Kontrola mikroklimatu:** stała temperatura i wilgotność w hali chronią elektronikę użytkową przed uszkodzeniami.
            * **Ekologiczna flota i opakowania:** redukujemy puste przestrzenie w paczkach i korzystamy z biodegradowalnych wypełniaczy.
            * **Wsparcie 7 dni w tygodniu:** zespół dyspozytorów monitoruje terminowość dostaw do sklepów stacjonarnych i kurierów.
            """
        )


def pokaz_sekcje_kontaktowa() -> None:
    """Wyświetla 6 dodatkowych kafelków z danymi kontaktowymi, rejestrowymi i operacyjnymi."""
    st.markdown(
        """
        <div class="kontakt-naglowek">
            <h3 class="kontakt-tytul">Kontakt i dane Centrum Logistycznego</h3>
            <span class="kontakt-znacznik">Strefa logistyczna A1 / A2 • Dane przykładowe</span>
        </div>
        <div class="kontakt-grid">
            <div class="kontakt-karta">
                <div class="kontakt-karta-naglowek"><span>📍</span><span>Adres Centrum Logistycznego</span></div>
                <p class="kontakt-linia"><strong>ul. Logistyczna 18, Hala B2</strong></p>
                <p class="kontakt-linia">95-010 Stryków, woj. łódzkie</p>
                <p class="kontakt-linia">Wjazd dla dostaw: <strong>Brama Północna (doki 1–16)</strong></p>
            </div>
            <div class="kontakt-karta akcent-zielony">
                <div class="kontakt-karta-naglowek"><span>🧾</span><span>NIP i REGON</span></div>
                <p class="kontakt-linia">NIP: <span class="kontakt-kod">725-218-49-30</span></p>
                <p class="kontakt-linia">REGON: <span class="kontakt-kod">384910527</span></p>
                <p class="kontakt-linia">VAT UE: <span class="kontakt-kod">PL7252184930</span></p>
            </div>
            <div class="kontakt-karta">
                <div class="kontakt-karta-naglowek"><span>🏢</span><span>Dane rejestrowe spółki</span></div>
                <p class="kontakt-linia"><strong>Elektromarket Logistyka Sp. z o.o.</strong></p>
                <p class="kontakt-linia">KRS: <span class="kontakt-kod">0000819462</span></p>
                <p class="kontakt-linia">BDO: <span class="kontakt-kod">000512849</span> • Kapitał: 2 500 000 zł</p>
            </div>
            <div class="kontakt-karta akcent-zielony">
                <div class="kontakt-karta-naglowek"><span>📞</span><span>Telefony i dyspozytornia</span></div>
                <p class="kontakt-linia">Biuro magazynu: <strong>+48 42 710 48 20</strong></p>
                <p class="kontakt-linia">Dyspozytornia ramp: <strong>+48 602 419 830</strong></p>
                <p class="kontakt-linia">Zgłoszenia reklamacyjne: <strong>+48 42 710 48 25</strong></p>
            </div>
            <div class="kontakt-karta">
                <div class="kontakt-karta-naglowek"><span>✉️</span><span>Kontakt elektroniczny</span></div>
                <p class="kontakt-linia">Ogólny: <strong>kontakt@elektromarket-hub.pl</strong></p>
                <p class="kontakt-linia">Awizacje dostaw: <strong>awizacje@elektromarket-hub.pl</strong></p>
                <p class="kontakt-linia">Faktury: <strong>faktury@elektromarket-hub.pl</strong></p>
            </div>
            <div class="kontakt-karta akcent-zielony">
                <div class="kontakt-karta-naglowek"><span>🕒</span><span>Godziny pracy i okna dostaw</span></div>
                <p class="kontakt-linia">Poniedziałek – Piątek: <strong>06:00 – 22:00</strong></p>
                <p class="kontakt-linia">Sobota: <strong>07:00 – 15:00</strong></p>
                <p class="kontakt-linia">Rozładunek TIR po awizacji: <strong>całodobowo (24/7)</strong></p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def svg_na_obraz(
    tytul: str,
    podtytul: str,
    ikona: str,
    kolor_tla: str,
    kolor_akcentu: str,
) -> str:
    """Tworzy obrazek podglądowy (SVG) spójny z paletą biało-czarno-niebiesko-zieloną."""
    bezpieczny_tytul = html.escape(tytul)
    bezpieczny_podtytul = html.escape(podtytul)
    svg = f"""
    <svg xmlns="http://www.w3.org/2000/svg" width="420" height="240" viewBox="0 0 420 240">
        <rect width="420" height="240" rx="16" fill="{kolor_tla}" />
        <rect x="12" y="12" width="396" height="216" rx="12" fill="none" stroke="{kolor_akcentu}" stroke-width="2.5" />
        <rect x="12" y="12" width="396" height="8" rx="4" fill="{kolor_akcentu}" />
        <text x="210" y="108" font-size="62" text-anchor="middle">{ikona}</text>
        <text x="210" y="162" font-family="Arial, sans-serif" font-size="18" font-weight="bold"
              fill="#0B0F17" text-anchor="middle">{bezpieczny_tytul}</text>
        <text x="210" y="190" font-family="Arial, sans-serif" font-size="13"
              fill="#374151" text-anchor="middle">{bezpieczny_podtytul}</text>
    </svg>
    """.strip()
    zakodowany = base64.b64encode(svg.encode("utf-8")).decode("utf-8")
    return f"data:image/svg+xml;base64,{zakodowany}"


# Podglądy dopasowane kolorystycznie: produkty w akcencie niebieskim, opakowania w zielonym
PODGLADY = {
    "Smartfon Samsung Galaxy S25": {
        "produkt": svg_na_obraz("Smartfon Galaxy S25", "Podgląd produktu", "📱", "#FFFFFF", "#1D4ED8"),
        "opakowanie": svg_na_obraz("Pudełko detaliczne", "Karton plombowany • 0,4 kg", "📦", "#F0FDF4", "#16A34A"),
    },
    "Laptop Lenovo ThinkPad 14": {
        "produkt": svg_na_obraz("Laptop ThinkPad 14", "Podgląd produktu", "💻", "#FFFFFF", "#1D4ED8"),
        "opakowanie": svg_na_obraz("Karton transportowy", "Wkładka piankowa • 2,3 kg", "📦", "#F0FDF4", "#16A34A"),
    },
    "Telewizor LG OLED 55 cali": {
        "produkt": svg_na_obraz("Telewizor LG OLED 55\"", "Podgląd produktu", "📺", "#FFFFFF", "#1D4ED8"),
        "opakowanie": svg_na_obraz("Opakowanie pionowe", "Ostrożnie szkło • 19 kg", "📦", "#F0FDF4", "#16A34A"),
    },
    "Słuchawki Sony WH-1000XM5": {
        "produkt": svg_na_obraz("Sony WH-1000XM5", "Podgląd produktu", "🎧", "#FFFFFF", "#1D4ED8"),
        "opakowanie": svg_na_obraz("Etui + kartonik", "Opakowanie zbiorcze • 0,6 kg", "📦", "#F0FDF4", "#16A34A"),
    },
    "Pralka Bosch Serie 6": {
        "produkt": svg_na_obraz("Pralka Bosch Serie 6", "Podgląd produktu", "🧺", "#FFFFFF", "#1D4ED8"),
        "opakowanie": svg_na_obraz("Folia + styropian + paleta", "Transport na palecie • 72 kg", "📦", "#F0FDF4", "#16A34A"),
    },
    "Ekspres do kawy DeLonghi": {
        "produkt": svg_na_obraz("Ekspres DeLonghi", "Podgląd produktu", "☕", "#FFFFFF", "#1D4ED8"),
        "opakowanie": svg_na_obraz("Karton z wypełnieniem", "Góra/dół oznaczone • 10 kg", "📦", "#F0FDF4", "#16A34A"),
    },
    "Monitor Dell 27 cali 4K": {
        "produkt": svg_na_obraz("Monitor Dell 27\" 4K", "Podgląd produktu", "🖥️", "#FFFFFF", "#1D4ED8"),
        "opakowanie": svg_na_obraz("Karton płaski", "Ostrożnie matryca • 7,5 kg", "📦", "#F0FDF4", "#16A34A"),
    },
}


def pobierz_podglad(nazwa_towaru: str) -> dict[str, str]:
    """Zwraca zdjęcia produktu i opakowania (lub domyślny podgląd dla nowo dodanych towarów)."""
    if nazwa_towaru in PODGLADY:
        return PODGLADY[nazwa_towaru]
    return {
        "produkt": svg_na_obraz(nazwa_towaru[:28], "Nowy produkt w magazynie", "🔌", "#FFFFFF", "#1D4ED8"),
        "opakowanie": svg_na_obraz("Opakowanie standardowe", "Brak zdjęcia katalogowego", "📦", "#F0FDF4", "#16A34A"),
    }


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

# Na PC: 3 kolumny wypełniające całą szerokość ekranu (Formularz | Wykres | Podgląd).
# Na smartfonach 9:16: Streamlit automatycznie układa kolumny pionowo jedna pod drugą.
kol_formularz, kol_wykres, kol_podglad = st.columns([1, 1.45, 1.25], gap="large")

with kol_formularz:
    with st.form("formularz_magazynowy", clear_on_submit=True):
        st.subheader("Nowa operacja")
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
        st.warning(f"Niski stan (≤ 5 szt.): {lista_niskich}")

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
            color="#1D4ED8",
            x_label="Towar",
            y_label="Liczba sztuk",
            height=360,
        )

with kol_podglad:
    st.subheader("Podgląd produktu i opakowania")
    if df_widok.empty:
        st.info("Wyczyść filtr, aby zobaczyć podgląd.")
    else:
        wybrany_towar = st.selectbox(
            "Wybierz towar",
            options=df_widok["nazwa"].tolist(),
        )
        stan_wybranego = int(
            df_widok.loc[df_widok["nazwa"] == wybrany_towar, "liczba"].iloc[0]
        )
        st.metric(label="Aktualny stan magazynowy", value=f"{stan_wybranego} szt.")

        podglad = pobierz_podglad(wybrany_towar)
        kol_produkt, kol_opakowanie = st.columns(2, gap="small")

        with kol_produkt:
            st.image(
                podglad["produkt"],
                caption="Produkt",
                use_container_width=True,
            )

        with kol_opakowanie:
            st.image(
                podglad["opakowanie"],
                caption="Opakowanie",
                use_container_width=True,
            )

st.divider()
pokaz_sekcje_kontaktowa()
