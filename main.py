import streamlit as st
import streamlit.components.v1 as components
import json
import html

st.set_page_config(page_title="Adventskalender — Liste mit Popup", layout="wide")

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
# CSS: Layout & grüne Öffnen-Buttons
# -------------------------
st.markdown(
    """
    <style>
    /* Row layout: datum + button inline, vertikal zentriert */
    .row { display:flex; align-items:center; gap:10px; padding:8px 0; border-bottom:1px solid #eee; }
    .day { min-width:72px; width:72px; font-weight:700; text-align:left; }
    /* Streamlit buttons: style all primary buttons to green */
    .stButton>button {
        background-color: #28a745 !important;
        border-color: #28a745 !important;
        color: white !important;
    }
    .stButton>button:active { transform: translateY(1px); }
    .stButton>button:hover { filter: brightness(0.95); }
    /* Make the popup headline not wrap on larger screens, but allow wrap on small */
    .st-popup-h3 { font-size:1.15rem; font-weight:700; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
    @media (max-width: 480px) {
        .st-popup-h3 { white-space:normal; }
        .day { width:64px; min-width:64px; }
        .stButton>button { padding:6px 10px !important; font-size:0.95rem !important; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# -------------------------
# inject_popup: robust, uses json.dumps for safe string embedding
# - First tries to set parent.frameElement fixed and render overlay inside iframe (no gap)
# - Then tries parent.document injection
# - Fallback: overlay inside iframe
# -------------------------
def inject_popup(day: int, title: str, url: str, note: str):
    js_title = json.dumps(title)
    js_note = json.dumps(note if note else "Keine Zusatzinfo.")
    js_url = json.dumps(url)

    js = f"""
    <script>
    (function() {{
        const titleVar = {js_title};
        const noteVar = {js_note};
        const urlVar = {js_url};

        const htmlContent = `
            <div class="st-popup-box" style="
                background:white;color:#111;padding:20px;border-radius:12px;
                max-width:720px;width:90%;box-shadow:0 12px 36px rgba(0,0,0,0.35);text-align:center;">
                <h3 class="st-popup-h3">Tür {day} — ${'{'}titleVar{'}'}</h3>
                <div style="color:#333;margin-bottom:14px;">${'{'}noteVar{'}'}</div>
                <div style="display:flex;gap:12px;justify-content:center;margin-top:8px;">
                    <a href="${'{'}urlVar{'}'}" target="_blank" rel="noopener noreferrer"
                       style="text-decoration:none;padding:10px 16px;border-radius:8px;background:#2b6cb0;color:white;font-weight:700;">
                       Song öffnen
                    </a>
                    <button id="st_popup_close" style="padding:10px 16px;border-radius:8px;background:#eee;border:1px solid #bbb;font-weight:600;cursor:pointer;">
                       Schließen
                    </button>
                </div>
            </div>
        `;

        function createOverlay(doc) {{
            try {{
                const existing = doc.getElementById('st_popup_overlay');
                if (existing) existing.remove();

                const overlay = doc.createElement('div');
                overlay.id = 'st_popup_overlay';
                Object.assign(overlay.style, {{
                    position: 'fixed', inset: '0', display: 'flex', alignItems: 'center',
                    justifyContent: 'center', background: 'rgba(0,0,0,0.55)', zIndex: '2147483647'
                }});

                const container = doc.createElement('div');
                container.innerHTML = htmlContent;
                overlay.appendChild(container);
                doc.body.appendChild(overlay);

                overlay.addEventListener('click', function(e) {{
                    if (e.target === overlay) overlay.remove();
                }}, true);

                const closeBtn = doc.getElementById('st_popup_close');
                if (closeBtn) closeBtn.addEventListener('click', function(e) {{
                    e.preventDefault();
                    overlay.remove();
                }});
                return true;
            }} catch (err) {{
                return false;
            }}
        }}

        // 1) Try to make the iframe element fixed (so it covers viewport, no gap)
        try {{
            if (parent && parent.frameElement) {{
                try {{
                    const fe = parent.frameElement;
                    fe.style.position = 'fixed';
                    fe.style.inset = '0';
                    fe.style.width = '100vw';
                    fe.style.height = '100vh';
                    fe.style.zIndex = '2147483646';
                    fe.style.border = 'none';
                    fe.style.margin = '0';
                    fe.style.padding = '0';
                    // create overlay inside this iframe's document
                    const ok = createOverlay(window.document);
                    if (ok) return;
                }} catch (errInner) {{
                    // fall through
                }}
            }}
        }} catch(e){{ }}

        // 2) Try to inject into parent.document
        try {{
            if (parent && parent.document) {{
                const ok2 = createOverlay(parent.document);
                if (ok2) return;
            }}
        }} catch(e2){{ }}

        // 3) Fallback: create overlay inside iframe document
        try {{
            createOverlay(window.document);
            return;
        }} catch(e3){{ console.error('Popup fallback failed', e3); }}
    }})();
    </script>
    """

    # Use minimal height to avoid layout gap. parent.frameElement styling ensures iframe covers viewport in most browsers.
    components.html(js, height=1, scrolling=False)


# -------------------------
# Hauptliste: Datum als 01.12. + Öffnen-Button linksbündig & mittig
# -------------------------
st.title("Adventskalender — Liste")
st.markdown("<div style='margin-bottom:8px; color:#555;'>Klicke 'Öffnen', um Details im Popup zu sehen.</div>", unsafe_allow_html=True)

for day in range(1, 25):
    title, url, note = SONGS.get(day, (f"(kein Titel {day})", "", ""))
    date_str = f"{day:02d}.12."

    # Layout: zwei Spalten, links Datum, rechts Button (both left-aligned visually)
    c1, c2, c3 = st.columns([0.12, 0.18, 0.70])
    c1.markdown(f"<div class='day'>{date_str}</div>", unsafe_allow_html=True)

    # The Streamlit button triggers server-side injection reliably on all browsers
    if c2.button("Öffnen", key=f"open_{day}"):
        inject_popup(day, title, url, note)

    c3.markdown("", unsafe_allow_html=True)

# spacer
st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
