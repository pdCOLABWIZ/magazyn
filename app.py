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
        <div class="
