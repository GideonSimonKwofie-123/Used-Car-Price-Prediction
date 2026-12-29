import base64
import html
import inspect
from pathlib import Path

import streamlit as st

APP_NAME = "Used Car Price Estimator"
PROJECT_TITLE = ("Predictive Modeling of Used Car Prices Using "
                 "Multiple Regression and Ensemble Regressors")
GROUP_NAME = "Group 2B"
INSTITUTION = "University of Mines and Technology (UMaT)"
TEAM_MEMBERS = [
    "Gideon Simon Kwofie",
    "Kenneth Osei Antwi",
    "Kombat Emmanuel Gyakper",
    "Asinyo Doreen Akorfa",
]   # e.g. ["Name One", "Name Two"]

TEAL = "#14A3B3"
GOLD = "#C9A24B"
NAVY = "#0F2A4A"

BASE_DIR = Path(__file__).parent

CAR_SVG = (
    '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" '
    'stroke="#2DC4CE" stroke-width="1.7" stroke-linecap="round" '
    'stroke-linejoin="round">'
    '<path d="M5 11l1.6-4.2A2 2 0 0 1 8.5 5.5h7a2 2 0 0 1 1.9 1.3L19 11"/>'
    '<rect x="3" y="11" width="18" height="6" rx="2"/>'
    '<circle cx="7.5" cy="14" r="0.6"/><circle cx="16.5" cy="14" r="0.6"/>'
    '<path d="M6 17v2M18 17v2"/></svg>'
)

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
html, body, .stApp, [data-testid="stMarkdownContainer"] {
    font-family: 'Inter', 'Segoe UI', system-ui, sans-serif;
}
.stApp {background: #F4F6FA;}
[data-testid="stHeader"] {background: transparent;}
.block-container {max-width: 1240px; padding-top: 2rem; padding-bottom: 3rem;}

[data-testid="stSidebar"] {background: linear-gradient(180deg, #12315A 0%, #0B2140 100%);}
[data-testid="stSidebar"] * {color: #DCE6F2;}
[data-testid="stSidebar"] .sb-brand {display: flex; align-items: center; gap: 0.7rem;
    font-weight: 700; font-size: 1.05rem; padding: 0.7rem 0.4rem 1.2rem 0.4rem;}
[data-testid="stSidebar"] .sb-brand span {color: #FFFFFF;}
[data-testid="stSidebar"] .sb-label {color: #2DC4CE; font-size: 0.74rem; font-weight: 700;
    letter-spacing: 0.1em; text-transform: uppercase; margin: 0.2rem 0.4rem 0.6rem 0.4rem;}
[data-testid="stSidebar"] .sb-foot {color: #8FA3BC; font-size: 0.76rem; line-height: 1.5;
    border-top: 1px solid rgba(255,255,255,0.1); margin-top: 1.5rem;
    padding: 1rem 0.4rem 0 0.4rem;}
[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"] {border-radius: 10px;
    padding: 0.6rem 0.8rem; margin-bottom: 0.2rem;}
[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"]:hover {background: rgba(255,255,255,0.08);}
[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"][aria-current="page"] {background: rgba(45,196,206,0.18);}
[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"][aria-current="page"] * {color: #8FEAF0;}

[class*="st-key-card_"] {background: #FFFFFF; border: 1px solid #E3E8EF; border-radius: 14px;
    box-shadow: 0 1px 4px rgba(15,42,74,0.06); padding: 0.5rem 0.7rem;}
.st-key-cta a[data-testid="stPageLink-NavLink"] {display: inline-flex; border: 1px solid #C9A24B;
    border-radius: 8px; padding: 0.55rem 1.3rem; background: #FFFFFF;}
.st-key-cta a[data-testid="stPageLink-NavLink"] * {color: #8A6A1E; font-weight: 600;}
.st-key-cta a[data-testid="stPageLink-NavLink"]:hover {background: #FBF3DE;}

.hero {position: relative; overflow: hidden; border-radius: 18px; padding: 2.4rem 2.4rem 0 2.4rem;
    margin-bottom: 1rem; background: linear-gradient(120deg, #08142A 0%, #0F2A4A 60%, #08142A 100%);
    border: 1px solid #1D3A63;}
.hero:before {content: ""; position: absolute; right: -70px; top: -80px; width: 360px; height: 360px;
    border: 2px solid rgba(201,162,75,0.55); border-radius: 36px; transform: rotate(35deg);}
.hero:after {content: ""; position: absolute; right: 40px; top: -30px; width: 240px; height: 240px;
    border: 1px solid rgba(201,162,75,0.3); border-radius: 28px; transform: rotate(35deg);}
.hero-eyebrow {position: relative; color: #C9A24B; font-size: 0.78rem; letter-spacing: 0.16em;
    text-transform: uppercase; font-weight: 600;}
.hero-title {position: relative; color: #FFFFFF; font-size: 2.8rem; font-weight: 700;
    line-height: 1.1; margin: 0.55rem 0 0.8rem 0;}
.hero-sub {position: relative; color: #B9C7D9; max-width: 640px; font-size: 1.02rem;}
.hero-stats {position: relative; display: flex; flex-wrap: wrap; margin-top: 2.2rem;
    border-top: 1px solid rgba(255,255,255,0.14);}
.hero-stat {flex: 1 1 150px; padding: 1.1rem 1rem 1.3rem 0;}
.hero-stat-v {color: #FFFFFF; font-size: 1.35rem; font-weight: 700;}
.hero-stat-l {color: #8FA3BC; font-size: 0.78rem;}

.page-head {margin-bottom: 1.2rem;}
.eyebrow {font-size: 0.74rem; font-weight: 600; letter-spacing: 0.12em; text-transform: uppercase; color: #C9A24B;}
.page-title {font-size: 1.9rem; font-weight: 700; color: #0F2A4A; line-height: 1.2; margin: 0.2rem 0 0.3rem 0;}
.page-sub {color: #5B6776; font-size: 0.97rem; margin: 0;}
.section-title {display: flex; align-items: center; gap: 0.6rem; font-size: 1.05rem;
    font-weight: 700; color: #0F2A4A; margin: 1.6rem 0 0.8rem 0;}
.section-title:before {content: ""; width: 4px; height: 1.1rem; background: #C9A24B; border-radius: 2px;}
.section-title:after {content: ""; flex: 1; height: 1px; background: #E3E8EF;}
.card-title {font-size: 0.76rem; font-weight: 600; letter-spacing: 0.07em; text-transform: uppercase;
    color: #5B6776; margin-bottom: 0.5rem;}

.strip {display: flex; align-items: center; gap: 0.65rem; margin: 0.6rem 0 1.2rem 0;}
.strip-text {color: #5B6776; font-size: 0.87rem;}
.chip {font-size: 0.76rem; font-weight: 500; padding: 0.22rem 0.65rem; border-radius: 999px; display: inline-block;}
.chip-ok {background: #E3F6EA; color: #15803D;}
.chip-warn {background: #FEF3E2; color: #B45309;}
.chip-info {background: #DDF4F7; color: #0E7C86;}
.chip-gold {background: #FBF3DE; color: #8A6A1E;}
.chip-muted {background: #EEF1F5; color: #5B6776;}
.chips {display: flex; flex-wrap: wrap; gap: 0.4rem; margin: 1rem 0 0.9rem 0;}

.plain-card {background: #FFFFFF; border: 1px solid #E3E8EF; border-radius: 14px;
    padding: 1.1rem 1.3rem; margin-bottom: 1rem; box-shadow: 0 1px 4px rgba(15,42,74,0.05);}
.tile-title {font-weight: 700; color: #0F2A4A; margin-bottom: 0.3rem;}
.tile-text {color: #5B6776; font-size: 0.9rem;}
.stat {background: #FFFFFF; border: 1px solid #E3E8EF; border-left: 4px solid #C9A24B;
    border-radius: 12px; padding: 0.95rem 1.1rem; box-shadow: 0 1px 4px rgba(15,42,74,0.05);}
.stat-label {font-size: 0.72rem; font-weight: 600; letter-spacing: 0.07em; text-transform: uppercase; color: #5B6776;}
.stat-value {font-size: 1.45rem; font-weight: 700; color: #0F2A4A; margin-top: 0.25rem;}
.stat-note {font-size: 0.8rem; color: #7A8594; margin-top: 0.1rem;}
.note {background: #FFFFFF; border: 1px solid #E3E8EF; border-left: 3px solid #14A3B3;
    border-radius: 8px; padding: 0.75rem 1rem; color: #34495E; font-size: 0.9rem; margin: 0.4rem 0 1rem 0;}
.empty-card {background: #FFFFFF; border: 1px dashed #C9D3E0; border-radius: 14px;
    padding: 2.2rem 1.6rem; text-align: center;}
.empty-title {font-size: 1.1rem; font-weight: 600; color: #0F2A4A; margin-bottom: 0.4rem;}
.empty-text {color: #5B6776; font-size: 0.93rem;}

.kv {width: 100%; border-collapse: collapse;}
.kv td {padding: 0.45rem 0; border-bottom: 1px solid #EEF1F5; font-size: 0.9rem;}
.kv tr:last-child td {border-bottom: none;}
.kv td:first-child {color: #5B6776; padding-right: 1rem;}
.kv td:last-child {text-align: right; color: #0F2A4A; font-weight: 500;}

.result-card {background: #FFFFFF; border: 1px solid #E3E8EF; border-top: 3px solid #C9A24B;
    border-radius: 16px; padding: 1.5rem 1.6rem; box-shadow: 0 4px 14px rgba(15,42,74,0.08);}
.result-label {font-size: 0.76rem; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: #5B6776;}
.result-value {font-size: 3rem; font-weight: 700; color: #0F2A4A; line-height: 1.1; margin: 0.35rem 0 0.2rem 0;}
.result-range {color: #5B6776; font-size: 0.95rem;}
.range-track {position: relative; height: 8px; background: #E3E8EF; border-radius: 999px; margin: 1.2rem 0 0.45rem 0;}
.range-fill {position: absolute; top: 0; bottom: 0; left: 16.7%; right: 16.7%; background: #EBD9A8; border-radius: 999px;}
.range-dot {position: absolute; top: -4px; left: 50%; width: 16px; height: 16px; margin-left: -8px;
    background: #14A3B3; border: 3px solid #FFFFFF; border-radius: 50%; box-shadow: 0 0 0 1px #14A3B3;}
.range-ends {display: flex; justify-content: space-between; font-size: 0.78rem; color: #7A8594;}

.flow {display: flex; flex-wrap: wrap; gap: 0.7rem;}
.flow-step {flex: 1 1 150px; background: #FFFFFF; border: 1px solid #E3E8EF; border-radius: 12px; padding: 0.9rem 1rem;}
.flow-n {color: #C9A24B; font-weight: 700; font-size: 0.8rem;}
.flow-t {font-weight: 600; color: #0F2A4A;}
.flow-d {color: #5B6776; font-size: 0.82rem;}
.step {display: flex; gap: 1rem; padding: 0.85rem 0; border-bottom: 1px solid #E3E8EF;}
.step-n {flex: 0 0 2rem; height: 2rem; border-radius: 50%; background: #FBF3DE; color: #8A6A1E;
    font-weight: 700; font-size: 0.9rem; display: flex; align-items: center; justify-content: center;}
.step-title {font-weight: 600; color: #0F2A4A;}
.step-text {color: #5B6776; font-size: 0.92rem;}
.site-footer {margin-top: 2.5rem; padding-top: 1rem; border-top: 1px solid #E3E8EF; color: #7A8594; font-size: 0.8rem;}
</style>
"""


def esc(text):
    """Escape text for HTML. Dollar signs are escaped so Markdown does not
    treat pairs of them as maths."""
    return html.escape(str(text)).replace("$", "&#36;")


def html_block(markup):
    st.markdown(markup, unsafe_allow_html=True)


def stretch_for(func):
    params = inspect.signature(func).parameters
    if "width" in params:
        return {"width": "stretch"}
    if "use_container_width" in params:
        return {"use_container_width": True}
    return {}


def configure():
    st.set_page_config(page_title=APP_NAME, page_icon="🚗", layout="wide",
                       initial_sidebar_state="expanded")
    html_block(CSS)


def keyed(key):
    try:
        return st.container(key=key)
    except TypeError:
        return st.container()


def card(key):
    try:
        return st.container(border=True, key=f"card_{key}")
    except TypeError:
        return st.container(border=True)


def sidebar_brand():
    html_block(f'<div class="sb-brand">{CAR_SVG}<span>{esc(APP_NAME)}</span></div>')


def sidebar_label(text):
    html_block(f'<div class="sb-label">{esc(text)}</div>')


def sidebar_footer():
    html_block(f'<div class="sb-foot">{esc(GROUP_NAME)} · {esc(INSTITUTION)}'
               f'<br>{esc(PROJECT_TITLE)}</div>')


def _hero_background():
    for name in ["hero.jpg", "hero.jpeg", "hero.png", "hero.webp"]:
        path = BASE_DIR / "assets" / name
        if path.exists():
            kind = "jpeg" if name.endswith(("jpg", "jpeg")) else name.split(".")[-1]
            data = base64.b64encode(path.read_bytes()).decode("ascii")
            return ("background-image: linear-gradient(90deg, rgba(8,20,40,0.94) 30%, "
                    f"rgba(8,20,40,0.5) 100%), url(data:image/{kind};base64,{data}); "
                    "background-size: cover; background-position: center;")
    return ""


def hero(eyebrow, title, subtitle, stats=None):
    stat_html = ""
    if stats:
        cells = "".join(
            f'<div class="hero-stat"><div class="hero-stat-v">{esc(v)}</div>'
            f'<div class="hero-stat-l">{esc(label)}</div></div>'
            for v, label in stats)
        stat_html = f'<div class="hero-stats">{cells}</div>'
    html_block("".join([
        f'<div class="hero" style="{_hero_background()}">',
        f'<div class="hero-eyebrow">{esc(eyebrow)}</div>',
        f'<div class="hero-title">{esc(title)}</div>',
        f'<div class="hero-sub">{esc(subtitle)}</div>',
        stat_html,
        '</div>',
    ]))


def page_header(title, subtitle="", eyebrow=None):
    sub = f'<p class="page-sub">{esc(subtitle)}</p>' if subtitle else ""
    html_block("".join([
        '<div class="page-head">',
        f'<div class="eyebrow">{esc(eyebrow or APP_NAME)}</div>',
        f'<div class="page-title">{esc(title)}</div>', sub, '</div>',
    ]))


def section_title(text):
    html_block(f'<div class="section-title">{esc(text)}</div>')


def card_title(text):
    html_block(f'<div class="card-title">{esc(text)}</div>')


def spacer(px=14):
    html_block(f'<div style="height:{int(px)}px"></div>')


def pick(label, options, default, key):
    if hasattr(st, "segmented_control"):
        choice = st.segmented_control(label, options, default=default,
                                      key=key, label_visibility="collapsed")
    elif hasattr(st, "pills"):
        choice = st.pills(label, options, default=default, key=key,
                          label_visibility="collapsed")
    else:
        choice = st.selectbox(label, options, index=options.index(default),
                              key=key, label_visibility="collapsed")
    return choice or default


def chip(text, kind="muted"):
    return f'<span class="chip chip-{kind}">{esc(text)}</span>'


def note(text):
    html_block(f'<div class="note">{esc(text)}</div>')


def kv_rows(rows):
    body = "".join(f"<tr><td>{esc(k)}</td><td>{esc(v)}</td></tr>"
                   for k, v in rows)
    return f'<table class="kv">{body}</table>'


def info_card(title, rows, badge=None):
    kind = {"Live": "ok", "In development": "info"}.get(badge, "muted")
    badge_html = " " + chip(badge, kind) if badge else ""
    html_block("".join([
        '<div class="plain-card">',
        f'<div class="card-title">{esc(title)}{badge_html}</div>',
        kv_rows(rows), '</div>',
    ]))


def tile(title, text):
    html_block("".join([
        '<div class="plain-card">',
        f'<div class="tile-title">{esc(title)}</div>',
        f'<div class="tile-text">{esc(text)}</div></div>',
    ]))


def stat_card(label, value, note_text=""):
    extra = f'<div class="stat-note">{esc(note_text)}</div>' if note_text else ""
    html_block("".join([
        '<div class="stat">',
        f'<div class="stat-label">{esc(label)}</div>',
        f'<div class="stat-value">{esc(value)}</div>', extra, '</div>',
    ]))


def empty_state(title, text):
    html_block("".join([
        '<div class="empty-card">',
        f'<div class="empty-title">{esc(title)}</div>',
        f'<div class="empty-text">{esc(text)}</div></div>',
    ]))


def step(number, title, text):
    html_block("".join([
        '<div class="step">',
        f'<div class="step-n">{int(number)}</div>',
        f'<div><div class="step-title">{esc(title)}</div>',
        f'<div class="step-text">{esc(text)}</div></div></div>',
    ]))


def flow(items):
    cells = "".join(
        f'<div class="flow-step"><div class="flow-n">STEP {i}</div>'
        f'<div class="flow-t">{esc(t)}</div><div class="flow-d">{esc(d)}</div></div>'
        for i, (t, d) in enumerate(items, start=1))
    html_block(f'<div class="flow">{cells}</div>')


def result_card(label, value_text, range_text, ends, chips_html, rows):
    html_block("".join([
        '<div class="result-card">',
        f'<div class="result-label">{esc(label)}</div>',
        f'<div class="result-value">{esc(value_text)}</div>',
        f'<div class="result-range">{esc(range_text)}</div>',
        '<div class="range-track"><div class="range-fill"></div>'
        '<div class="range-dot"></div></div>',
        f'<div class="range-ends"><span>{esc(ends[0])}</span>'
        f'<span>{esc(ends[1])}</span></div>',
        f'<div class="chips">{chips_html}</div>',
        kv_rows(rows), '</div>',
    ]))


def footer():
    html_block(
        f'<div class="site-footer">{esc(APP_NAME)} · {esc(PROJECT_TITLE)} · '
        f'{esc(GROUP_NAME)}, {esc(INSTITUTION)}. Estimates are for '
        'educational use and are based on advertised listing prices, not '
        'verified sale prices.</div>')


def bar_h(df, label, value, title="", color=TEAL, sort="-x", fmt=",.0f"):
    import altair as alt
    chart = (
        alt.Chart(df)
        .mark_bar(color=color, cornerRadiusEnd=4)
        .encode(
            x=alt.X(f"{value}:Q", title=title),
            y=alt.Y(f"{label}:N", sort=sort, title=None,
                    axis=alt.Axis(labelLimit=260)),
            tooltip=[label, alt.Tooltip(f"{value}:Q", format=fmt)])
        .properties(height=max(150, 34 * len(df))))
    st.altair_chart(chart, **stretch_for(st.altair_chart))


def bar_v(df, label, value, title="", color=TEAL, order=None, fmt=",.0f"):
    import altair as alt
    chart = (
        alt.Chart(df)
        .mark_bar(color=color, cornerRadiusTopLeft=4, cornerRadiusTopRight=4)
        .encode(
            x=alt.X(f"{label}:N", sort=order, title=None,
                    axis=alt.Axis(labelAngle=-30, labelLimit=140)),
            y=alt.Y(f"{value}:Q", title=title),
            tooltip=[label, alt.Tooltip(f"{value}:Q", format=fmt)])
        .properties(height=300))
    st.altair_chart(chart, **stretch_for(st.altair_chart))


def line(df, x, y, title="", color=GOLD, fmt=",.0f"):
    import altair as alt
    chart = (
        alt.Chart(df)
        .mark_line(color=color, point=alt.OverlayMarkDef(color=color))
        .encode(
            x=alt.X(f"{x}:Q", title=None, axis=alt.Axis(format="d"),
                    scale=alt.Scale(zero=False)),
            y=alt.Y(f"{y}:Q", title=title),
            tooltip=[x, alt.Tooltip(f"{y}:Q", format=fmt)])
        .properties(height=300))
    st.altair_chart(chart, **stretch_for(st.altair_chart))
