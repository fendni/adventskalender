import html
from datetime import date, datetime
from zoneinfo import ZoneInfo

import streamlit as st

st.set_page_config(page_title="Nikos Adventskalender", page_icon="", layout="centered")

# -------------------------
# SPERRE: Jedes Türchen öffnet sich erst an seinem Tag (deutsche Zeit)
# -------------------------
JAHR = 2026
ZEITZONE = ZoneInfo("Europe/Berlin")


def ist_offen(day: int) -> bool:
    heute = datetime.now(ZEITZONE).date()
    return heute >= date(JAHR, 12, day)


# -------------------------
# DATEN (Tag -> (Titel, song.link, Notiz))
# -------------------------
SONGS = {
    1: ("A Tune for Us", "https://song.link/s/41Y0ch6R3jzpJOZv6nhf9Z", ""),
    2: ("Glow Worms", "https://song.link/s/1Fnef4CPXOAWbWERg7f1Mz", ""),
    3: ("Tema Em Harmônicos", "https://song.link/s/0XAE68MXSExTol52J2C32P", ""),
    4: ("Days Go By", "https://song.link/s/4ce1uhVFAi5afo7ZvXhG3F", ""),
    5: ("Anyone In Love", "https://song.link/s/0af0VKVw4DVGrUxHR5a4I5", ""),
    6: ("music for indigo", "https://song.link/s/1OzuAHfmr8Vg3eVvEbAR0p", ""),
    7: ("Caught In A Jam", "https://song.link/s/7dxizz58rFUUPFSnnpNN1C", ""),
    8: ("Microscopic", "https://song.link/s/3B067fW6z1fLwpO2CSaNtA", ""),
    9: ("Yanantin", "https://song.link/s/2DNTyJLzpmpqO4UoKCvYPt", ""),
    10: ("Movement 8 - Falling to Earth", "https://song.link/s/6HJw6fRlxXVrzVCgGIxMbI", ""),
    11: ("providencia 337", "https://song.link/s/7ozMZH2RpA8A7CwLqn0eRa", ""),
    12: ("Beginningless", "https://song.link/s/36Ggo7GzPALKyXzC5bZOK5", ""),
    13: ("Alia's Abandon", "https://song.link/s/4uHs6lzwhomDJd7yEWUJXW", ""),
    14: ("fajas", "https://song.link/s/1h9YFTmgZ6Tj5BVDS1Pvuz", ""),
    15: ("K2 Central", "https://song.link/s/3seui1GIXrrUalvyeMD4SQ", ""),
    16: ("Mona Ki Ngi Xica", "https://song.link/s/7rPT4x7DXgKz4oy9avqct4", ""),
    17: ("Phuthai JP", "https://song.link/s/5f66ULanXfCG9lVPG265HH", ""),
    18: ("Bocanada", "https://song.link/s/12uaDRCVrgu4O6AyOZLrxG", ""),
    19: ("mirrors", "https://song.link/s/1tha6qE1Y2kWoFYusq8eF8", ""),
    20: ("Do Dekor", "https://song.link/s/6wrq6q4b4OL0Ry5zfPLaOJ", ""),
    21: ("Worms", "https://song.link/s/0I3cVuHuONIPRXZP7Ee14Z", ""),
    22: ("Conversation 6", "https://song.link/s/5jG6heD4NDRpvtK9ieYNKX", ""),
    23: ("We Have A Map Of The Piano", "https://song.link/s/5NFZLpFoP4fVWjmc007A5k", ""),
    24: ("Rapid Eye Movement", "https://song.link/s/56RCezmeTcSCIqfIaSD1cr", ""),
}

# -------------------------
# DESIGN
# Farben sind so gewählt, dass sie im hellen und dunklen Theme funktionieren.
# -------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&display=swap');

    :root {
        --akzent: #3f6f55;
        --linie: rgba(128, 128, 128, 0.22);
    }

    .block-container { max-width: 520px; padding-top: 4rem; padding-bottom: 4rem; }

    /* Kopfbereich */
    .kopf { text-align: center; margin-bottom: 1.5rem; }
    .kopf .titel {
        font-family: 'Cormorant Garamond', Georgia, serif;
        font-size: 2.8rem; font-weight: 600; line-height: 1.1;
    }
    .kopf .untertitel {
        margin-top: .6rem; font-size: .75rem; opacity: .6;
        letter-spacing: .22em; text-transform: uppercase;
    }
    .kopf .strich { width: 40px; height: 2px; margin: 1.4rem auto 0; background: var(--akzent); }

    /* Zeilen */
    [class*="st-key-tag_"] { border-bottom: 1px solid var(--linie); padding: .75rem .25rem; margin-top: -1rem; }
    .st-key-tag_1 { margin-top: 0; }
    [class*="st-key-tag_"] [data-testid="stMarkdownContainer"] { margin-bottom: 0; }

    .datum {
        font-family: 'Cormorant Garamond', Georgia, serif;
        font-size: 1.55rem; font-weight: 500; line-height: 1.4; font-variant-numeric: lining-nums tabular-nums;
    }

    /* Dezente Outline-Buttons */
    [class*="st-key-open_"] button {
        background: transparent; color: inherit;
        border: 1px solid var(--akzent); border-radius: 999px;
        padding: .3rem 1.4rem; min-height: 0;
        transition: background .2s ease, color .2s ease;
    }
    [class*="st-key-open_"] button:hover,
    [class*="st-key-open_"] button:focus-visible {
        background: var(--akzent); color: #fff; border-color: var(--akzent);
    }

    /* Gesperrte Türchen */
    [class*="st-key-open_"] button:disabled,
    [class*="st-key-open_"] button:disabled:hover {
        background: transparent; color: inherit;
        border: 1px dashed var(--linie); opacity: .45; cursor: not-allowed;
    }

    /* Popup */
    .song { text-align: center; padding: .25rem 0 1rem; }
    .song .tag {
        font-size: .75rem; letter-spacing: .22em; text-transform: uppercase; opacity: .6;
    }
    .song .name {
        font-family: 'Cormorant Garamond', Georgia, serif;
        font-size: 2rem; font-weight: 600; line-height: 1.2; margin-top: .5rem;
    }
    .song .notiz { margin-top: .75rem; opacity: .75; }
    [data-testid="stDialog"] [data-testid="stLinkButton"] a {
        background: var(--akzent); border-color: var(--akzent);
        color: #fff; border-radius: 999px;
    }
    [data-testid="stDialog"] [data-testid="stLinkButton"] a:hover { filter: brightness(1.12); }
    </style>
    """,
    unsafe_allow_html=True,
)


# -------------------------
# POPUP (natives Streamlit-Dialogfenster)
# -------------------------
@st.dialog(" ")
def zeige_song(day: int):
    title, url, note = SONGS[day]
    notiz = f"<div class='notiz'>{html.escape(note)}</div>" if note else ""
    st.markdown(
        f"<div class='song'>"
        f"<div class='tag'>Tür {day}</div>"
        f"<div class='name'>{html.escape(title)}</div>"
        f"{notiz}</div>",
        unsafe_allow_html=True,
    )
    st.link_button("Song öffnen", url, width="stretch")


# -------------------------
# HAUPTLISTE
# -------------------------
st.markdown(
    "<div class='kopf'>"
    "<div class='titel'>Nikos Adventskalender</div>"
    "<div class='untertitel'>Viel Spaß mit der Musik:)</div>"
    "<div class=''></div>"
    "</div>",
    unsafe_allow_html=True,
)

for day in SONGS:
    # Horizontaler Container: Datum links, Button rechts, auch auf dem Handy
    with st.container(
        key=f"tag_{day}",
        horizontal=True,
        horizontal_alignment="distribute",
        vertical_alignment="center",
    ):
        st.markdown(f"<div class='datum'>{day:02d}.12.</div>", unsafe_allow_html=True, width="content")
        offen = ist_offen(day)
        if st.button(
            "Öffnen" if offen else "Öffnen",
            key=f"open_{day}",
            disabled=not offen,
        ):
            zeige_song(day)
