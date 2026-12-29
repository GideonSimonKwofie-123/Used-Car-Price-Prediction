import base64
import io
from pathlib import Path

import streamlit as st

import registry
import ui

ASSETS = Path(__file__).parent / "assets"

CSS = """<style>
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"], [data-testid="collapsedControl"] {display: none !important;}
[data-testid="stHeader"] {display: none;}
.block-container {max-width: 1240px; padding-top: 1.2rem;}
.lc-hero {position: relative; overflow: hidden; border-radius: 20px; height: 78vh; min-height: 600px; background: #07122A; border: 1px solid #1D3A63;}
.lc-row {position: absolute; left: 0; right: 0; height: 33.4%; overflow: hidden; border-bottom: 2px solid rgba(201,162,75,0.55);}
.lc-r0 {top: 0;} .lc-r1 {top: 33.3%;} .lc-r2 {top: 66.6%; border-bottom: none;}
.lc-track {display: flex; height: 100%; width: max-content; will-change: transform; animation: lc-row linear infinite;}
.lc-c {flex: none; height: 100%; box-sizing: border-box; border-right: 3px solid #0F2A4A; background-size: 100% 300%;}
.lc-p0 {background-position: 0 0;} .lc-p1 {background-position: 0 50%;} .lc-p2 {background-position: 0 100%;}
.lc-shade {position: absolute; inset: 0; z-index: 1; background: radial-gradient(ellipse at 50% 40%, rgba(5,14,32,0.82) 0%, rgba(5,14,32,0.55) 50%, rgba(5,14,32,0.25) 100%);}
.lc-sweep {position: absolute; inset: 0; z-index: 2; pointer-events: none; background: linear-gradient(105deg, transparent 42%, rgba(255,233,168,0.16) 50%, transparent 58%); background-size: 260% 100%; animation: lc-sweep 8s ease-in-out infinite;}
.lc-content {position: relative; z-index: 3; text-align: center; padding: 3rem 2rem 0 2rem; max-width: 900px; margin: 0 auto;}
.lc-eyebrow {color: #C9A24B; font-size: 0.8rem; letter-spacing: 0.18em; text-transform: uppercase; font-weight: 600;}
.lc-title {color: #FFFFFF; font-weight: 700; line-height: 1.12; font-size: clamp(2rem, 4.4vw, 3.4rem); margin: 0.8rem 0 1rem 0;}
.lc-title span {color: #D9B455;}
.lc-sub {color: #E1E8F2; font-size: 1.02rem; max-width: 640px; margin: 0 auto;}
.lc-chips {display: flex; flex-wrap: wrap; justify-content: center; gap: 0.5rem; margin-top: 1.3rem;}
.lc-chip {border: 1px solid rgba(201,162,75,0.7); color: #F3E3B5; background: rgba(5,14,32,0.55); border-radius: 999px; padding: 0.25rem 0.85rem; font-size: 0.82rem;}
.lc-fade {opacity: 0; animation: lc-up 0.9s ease forwards;}
.lc-note {text-align: center; color: #7A8594; font-size: 0.8rem; margin-top: 0.4rem;}
.lc-err {background: #FEF3E2; border: 1px solid #E8B56B; color: #7A4A0B; border-radius: 10px; padding: 0.8rem 1rem; margin-bottom: 0.8rem;}
.st-key-proceed {display: flex; flex-direction: column; align-items: center; margin: 1.6rem 0 0.4rem 0;}
.st-key-proceed button {background: #C9A24B; border: none; border-radius: 999px; padding: 0.75rem 2.8rem; animation: lc-pulse 2.2s ease-in-out infinite;}
.st-key-proceed button, .st-key-proceed button * {color: #0F2A4A !important; font-size: 1.05rem; font-weight: 700;}
@keyframes lc-row {from {transform: translateX(0);} to {transform: translateX(-50%);}}
@keyframes lc-sweep {from {background-position: 130% 0;} to {background-position: -30% 0;}}
@keyframes lc-up {from {opacity: 0; transform: translateY(18px);} to {opacity: 1; transform: translateY(0);}}
@keyframes lc-pulse {0% {box-shadow: 0 0 0 0 rgba(201,162,75,0.55);} 70% {box-shadow: 0 0 0 18px rgba(201,162,75,0);} 100% {box-shadow: 0 0 0 0 rgba(201,162,75,0);}}
</style>"""


def _find_image():
    for ext in ("jpg", "jpeg", "png", "webp"):
        f = ASSETS / f"hero_cars.{ext}"
        if f.exists():
            return f
    return None


@st.cache_data(show_spinner=False)
def _load(path, stamp):
    from PIL import Image
    img = Image.open(path).convert("RGB")
    w, h = img.size
    img.thumbnail((2000, 2000))
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=88, optimize=True)
    return base64.b64encode(buf.getvalue()).decode("ascii"), w, h


def _text_block():
    chips = "".join(f'<span class="lc-chip">{ui.esc(n)}</span>'
                    for n in registry.COUNTRIES)
    return "".join([
        '<div class="lc-content">',
        '<div class="lc-eyebrow lc-fade" style="animation-delay:0.2s">'
        f'Machine learning project · {ui.esc(ui.GROUP_NAME)}</div>',
        '<div class="lc-title lc-fade" style="animation-delay:0.5s">'
        'Welcome to the <span>Used Car Price Predictor</span> Platform</div>',
        '<div class="lc-sub lc-fade" style="animation-delay:0.9s">'
        'Estimate used-car prices with multiple regression and ensemble '
        'models trained on real listings.</div>',
        f'<div class="lc-chips lc-fade" style="animation-delay:1.3s">{chips}</div>',
        '</div>'])


def _collage(b64, w, h):
    ratio = 3.0 * w / h
    dyn = ("<style>.lc-c{background-image:url(data:image/jpeg;base64," + b64
           + ");aspect-ratio:" + f"{ratio:.4f}" + ";}</style>")
    rows = []
    for i, (dur, d) in enumerate([(80, "normal"), (95, "reverse"), (70, "normal")]):
        tiles = "".join(f'<div class="lc-c lc-p{i}"></div>' for _ in range(3))
        rows.append(f'<div class="lc-row lc-r{i}"><div class="lc-track" '
                    f'style="animation-duration:{dur}s;animation-direction:{d}">'
                    f'{tiles}{tiles}</div></div>')
    return "".join([dyn, '<div class="lc-hero">', "".join(rows),
                    '<div class="lc-shade"></div><div class="lc-sweep"></div>',
                    _text_block(), '</div>'])


def _enter():
    st.session_state["entered"] = True


def render():
    ui.html_block(CSS)
    path = _find_image()
    if path is None:
        ui.html_block('<div class="lc-err">Image not found in the assets folder.</div>')
        ui.html_block('<div class="lc-hero">' + _text_block() + '</div>')
    else:
        try:
            b64, w, h = _load(str(path), path.stat().st_mtime)
            ui.html_block(_collage(b64, w, h))
        except Exception as error:
            ui.html_block(f'<div class="lc-err">Could not load image: {ui.esc(error)}</div>')
            ui.html_block('<div class="lc-hero">' + _text_block() + '</div>')
    with ui.keyed("proceed"):
        st.button("Proceed  →", key="proceed_btn", on_click=_enter)
    ui.html_block('<div class="lc-note">Estimates are for educational use '
                  'and are based on advertised listing prices.</div>')
