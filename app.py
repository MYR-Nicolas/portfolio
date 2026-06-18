from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Optional

import streamlit as st


# =========================
# CONFIG
# =========================
st.set_page_config(
    page_title="Nicolas Mayeur - Mainframe Developer | Modernization, Data & Information Systems",
    layout="wide",
)

PRESENTATION_TEXT = """Mainframe Developer oriented toward modernization, data and information systems. My background combines academic training in Economic and Financial Information Systems with hands-on experience in data solutions, process automation and analytics.

I am currently developing expertise in IBM Z technologies, with a focus on COBOL, JCL, z/OS, DB2, VSAM, sequential files, batch processing and structured program design.

My ambition is to contribute to reliable and critical information systems while bringing a modern engineering culture through Python, SQL, GCP, PostgreSQL, Docker, Power BI and automation practices.
"""

CV_FR_PATH = Path("assets/cv/CV_MAYEUR_Nicolas.pdf")
CV_EN_PATH = Path("assets/cv/cv_en.pdf")


PROJECT_IMAGES: Dict[str, List[Path]] = {
    "project_4": [
        Path("assets/cv/slide/project4/project4slide1.png"),
        Path("assets/cv/slide/project4/project4slide2.png"),
        Path("assets/cv/slide/project4/project4slide3.png"),
    ],
    "project_1": [
        Path("assets/cv/slide/project2/projet2slide1.png"),
        Path("assets/cv/slide/project2/projet2slide2.png"),
        Path("assets/cv/slide/project2/projet2slide3.png"),
        Path("assets/cv/slide/project2/projet2slide4.png"),
        Path("assets/cv/slide/project2/projet2slide5.png"),
        Path("assets/cv/slide/project2/projet2slide6.png"),
        Path("assets/cv/slide/project2/projet2slide7.png"),
        Path("assets/cv/slide/project2/projet2slide8.png"),
        Path("assets/cv/slide/project2/projet2slide9.png"),
        Path("assets/cv/slide/project2/projet2slide10.png"),
    ],
    "project_2": [
        Path("assets/cv/slide/projet1/projet1slide1.png"),
        Path("assets/cv/slide/projet1/projet1slide2.png"),
        Path("assets/cv/slide/projet1/projet1slide3.png"),
        Path("assets/cv/slide/projet1/projet1slide4.png"),
        Path("assets/cv/slide/projet1/projet1slide5.png"),
        Path("assets/cv/slide/projet1/projet1slide6.png"),
        Path("assets/cv/slide/projet1/projet1slide7.png"),
        Path("assets/cv/slide/projet1/projet1slide8.png"),
        Path("assets/cv/slide/projet1/projet1slide9.png"),
    ],

}

PROJECT_LINKS = {
    "project_4": "https://cobol-banking-system-dn4c9katgkfmmn9nb2qyl8.streamlit.app/",
    "project_1": "https://featurestore-ddtx8txqfrtjrnlozeybu5.streamlit.app/Pipeline_Monitoring",
    "project_2": "https://mlpricingoptimization-kxjlxkbc2fllxyyh46ndaj.streamlit.app/",
}

PROJECT_TITLES = {
    "project_4": "COBOL Core Banking System",
    "project_1": "GCP Feature Store (Lakehouse)",
    "project_2": "ML Pricing Optimisation",
}

PROJECT_NUMS = {
    "project_4": "01",
    "project_1": "02",
    "project_2": "03",
}

PROJECT_BADGE_GROUPS: Dict[str, List[tuple]] = {
    "project_4": [
        ("Mainframe", "violet", ["COBOL", "JCL", "z/OS", "Sequential Files"]),
        ("Information Systems", "blue", ["Banking System", "Account Management", "Data Processing"]),
        ("Software Engineering", "teal", ["Modular Programs", "Copybooks", "File Handling"]),
    ],
    "project_1": [
        ("Data Engineering", "blue", ["BigQuery", "dbt", "Lakehouse", "GCS", "Data Modeling"]),
        ("ML Systems", "teal", ["Feature Store", "Time Series ML", "Feature Engineering", "Monitoring"]),
        ("Cloud & MLOps", "violet", ["Cloud Run", "CI/CD", "Docker", "GitHub Actions"]),
    ],
    "project_2": [
        ("ML Systems", "teal", ["Random Forest", "SHAP", "ML Pipelines", "Feature Engineering"]),
        ("Cloud & MLOps", "violet", ["FastAPI", "Docker", "Streamlit"]),
    ],
    
}

IMAGE_DISPLAY_WIDTH = 1100


# =========================
# HELPERS
# =========================
def inject_css(css: str) -> None:
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


@st.cache_data(show_spinner=False)
def read_bytes(path: Path) -> bytes:
    return path.read_bytes()


def truncate_text(text: str, max_chars: int = 320) -> str:
    text = text.strip()
    if len(text) <= max_chars:
        return text
    cut = text[:max_chars]
    if " " in cut:
        cut = cut.rsplit(" ", 1)[0]
    return cut + "\u2026"


def toggle_presentation() -> None:
    st.session_state.presentation_expanded = not st.session_state.presentation_expanded


def render_section_label(label: str, num: str = "") -> None:
    num_html = f'<span class="section-num">{num}</span>' if num else ""
    st.markdown(
        f'<div class="section-label">{num_html}'
        f'<span class="section-text">{label}</span>'
        f'<span class="section-line"></span></div>',
        unsafe_allow_html=True,
    )


def render_badge_groups(groups: List[tuple]) -> str:
    html = '<div class="badge-groups">'
    for category, color, tags in groups:
        badges = "".join(
            f'<span class="badge badge-{color}">{tag}</span>'
            for tag in tags
        )
        html += (
            f'<div class="badge-group">'
            f'<span class="badge-category">{category}</span>'
            f'<div class="badge-row">{badges}</div>'
            f'</div>'
        )
    html += "</div>"
    return html


def render_image_frame(image_path: Path, caption: Optional[str] = None) -> None:
    st.markdown('<div class="image-frame">', unsafe_allow_html=True)
    st.image(str(image_path), width=IMAGE_DISPLAY_WIDTH)
    if caption:
        st.markdown(
            f'<div class="carousel-counter">{caption}</div>',
            unsafe_allow_html=True,
        )
    st.markdown("</div>", unsafe_allow_html=True)


def render_project_carousel(
    container_key: str,
    title: str,
    num: str,
    images: List[Path],
    key_prefix: str,
    url: Optional[str] = None,
    badge_groups: Optional[List[tuple]] = None,
) -> None:
    with st.container(key=container_key):
        badges_html = render_badge_groups(badge_groups) if badge_groups else ""
        st.markdown(
            f'<div class="project-header">'
            f'<span class="project-num">{num}</span>'
            f'<div class="project-title">{title}</div>'
            f'</div>'
            f'{badges_html}',
            unsafe_allow_html=True,
        )

        if url:
            _, col, _ = st.columns([2, 1.5, 2])
            with col:
                st.link_button("View Demo", url, use_container_width=True, type="primary")

        valid_images = [image for image in images if image.exists()]

        if not valid_images:
            st.markdown(
                '<div class="empty-box">Project in progress</div>',
                unsafe_allow_html=True,
            )
            return

        if len(valid_images) == 1:
            render_image_frame(valid_images[0])
            return

        state_key = f"{key_prefix}_idx"
        if state_key not in st.session_state:
            st.session_state[state_key] = 0

        left, center, right = st.columns([1, 10, 1])
        with left:
            if st.button("←", key=f"{key_prefix}_prev"):
                st.session_state[state_key] = (st.session_state[state_key] - 1) % len(valid_images)
        with right:
            if st.button("→", key=f"{key_prefix}_next"):
                st.session_state[state_key] = (st.session_state[state_key] + 1) % len(valid_images)
        with center:
            idx = st.session_state[state_key]
            render_image_frame(valid_images[idx], f"{idx + 1} / {len(valid_images)}")


# =========================
# SESSION STATE
# =========================
if "presentation_expanded" not in st.session_state:
    st.session_state.presentation_expanded = False


# =========================
# CSS — thème app.py
# =========================
CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;700&display=swap');

:root {
    --ink: #0f172a;
    --muted: #64748b;
    --soft: #94a3b8;
    --line: rgba(226,232,240,0.95);
    --card: rgba(255,255,255,0.94);
    --blue: #2563eb;
    --blue-dark: #1e3a8a;
    --violet: #6366f1;
    --green: #059669;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    color: var(--ink);
    -webkit-font-smoothing: antialiased;
}

.stApp {
    background:
        radial-gradient(circle at top left, rgba(59,130,246,0.10), transparent 28%),
        radial-gradient(circle at top right, rgba(99,102,241,0.10), transparent 24%),
        linear-gradient(180deg, #f8fbff 0%, #f6f8fc 45%, #f8fafc 100%);
    color: var(--ink);
}

div.block-container {
    max-width: 1120px;
    padding: 1.4rem 2.5rem 5rem;
}

header[data-testid="stHeader"] { background: transparent; }
#MainMenu, footer { visibility: hidden; }
[data-testid="stToolbar"] { display: none; }

h1, h2, h3 {
    color: var(--ink);
    letter-spacing: -0.02em;
    font-family: 'Inter', sans-serif;
}

/* HERO — inspired by main.py, without changing project content */
.st-key-hero_box {
    background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 54%, #2563eb 100%);
    color: #ffffff;
    border-radius: 24px;
    padding: 2.4rem 2.2rem 2.1rem;
    margin: 0 0 1.8rem;
    position: relative;
    overflow: hidden;
    box-shadow: 0 18px 45px rgba(30,58,138,0.22);
}

.st-key-hero_box::before {
    content: "";
    position: absolute;
    inset: -35% -20% auto auto;
    width: 420px;
    height: 420px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(255,255,255,0.16), transparent 62%);
    pointer-events: none;
}

.hero-eyebrow {
    font-family: 'Inter', sans-serif;
    font-size: 0.78rem;
    font-weight: 800;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: rgba(255,255,255,0.72);
    margin-bottom: 0.55rem;
}

.hero-name {
    font-size: clamp(2.15rem, 5vw, 3.25rem);
    font-weight: 900;
    color: #ffffff;
    letter-spacing: -0.045em;
    line-height: 1.06;
    margin-bottom: 1.25rem;
}

/* SECTION LABELS — stronger visual separators */
.section-label {
    display: flex;
    align-items: center;
    gap: 1rem;
    margin: 3rem 0 1.25rem;
    padding-bottom: 1rem;
}

.section-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    font-weight: 800;
    letter-spacing: 0.12em;
    background: linear-gradient(135deg, var(--blue-dark), var(--blue));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.section-text {
    font-size: 0.82rem;
    font-weight: 850;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: var(--ink);
    white-space: nowrap;
}

.section-line {
    flex: 1;
    height: 3px;
    border-radius: 999px;
    background: linear-gradient(
        90deg,
        var(--blue-dark) 0%,
        var(--blue) 52%,
        rgba(37,99,235,0.16) 100%
    );
    box-shadow: 0 0 12px rgba(37,99,235,0.18);
}

/* CARDS */
.st-key-about_box,
.st-key-cv_box {
    background: var(--card);
    border: 1px solid var(--line);
    border-radius: 18px;
    padding: 1.55rem 1.65rem;
    margin-bottom: 1.25rem;
    box-shadow: 0 8px 24px rgba(15,23,42,0.05);
    transition: box-shadow 0.2s ease, transform 0.15s ease;
}

.st-key-about_box:hover,
.st-key-cv_box:hover {
    box-shadow: 0 14px 36px rgba(37,99,235,0.10);
}

/* PROJECT CARDS — sober framing, no blue side bar */
.st-key-project_1_box,
.st-key-project_2_box,
.st-key-project_3_box,
.st-key-project_4_box {
    background: rgba(255,255,255,0.95);
    border: 1px solid rgba(226,232,240,0.95);
    border-radius: 18px;
    padding: 1.55rem 1.65rem;
    margin-bottom: 1.25rem;
    box-shadow: 0 8px 24px rgba(15,23,42,0.05);
    overflow: hidden;
    position: relative;
    transition:
        box-shadow 0.2s ease,
        transform 0.15s ease,
        border-color 0.2s ease;
}

.st-key-project_1_box:hover,
.st-key-project_2_box:hover,
.st-key-project_3_box:hover,
.st-key-project_4_box:hover {
    border-color: #BFDBFE;
    box-shadow: 0 14px 36px rgba(37,99,235,0.10);
    transform: translateY(-2px);
}

.presentation-text {
    font-size: 0.98rem;
    font-weight: 400;
    line-height: 1.82;
    color: #374151;
    margin-bottom: 1.2rem;
    max-width: 78ch;
}

.project-header {
    display: flex;
    align-items: baseline;
    gap: 0.9rem;
    margin-bottom: 0.9rem;
}

.project-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.78rem;
    font-weight: 700;
    color: #475569;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 999px;
    padding: 0.22rem 0.62rem;
}

.project-title {
    position: relative;
    display: inline-block;
    width: fit-content;
    font-size: 1.16rem;
    font-weight: 850;
    color: var(--ink);
    letter-spacing: -0.025em;
    padding-bottom: 0.42rem;
}

.project-title::after {
    content: "";
    position: absolute;
    left: 0;
    bottom: 0;
    width: 100%;
    height: 3px;
    border-radius: 999px;
    background: linear-gradient(
        90deg,
        var(--blue-dark) 0%,
        var(--blue) 62%,
        rgba(37,99,235,0.18) 100%
    );
    box-shadow: 0 0 10px rgba(37,99,235,0.15);
}

/* BADGES / PILLS */
.badge-groups {
    display: flex;
    flex-direction: column;
    gap: 0.55rem;
    margin-bottom: 1.15rem;
}

.badge-group {
    display: flex;
    align-items: center;
    gap: 0.65rem;
    flex-wrap: wrap;
}

.badge-category {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.63rem;
    font-weight: 700;
    letter-spacing: 0.09em;
    text-transform: uppercase;
    color: var(--soft);
    min-width: 122px;
}

.badge-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.4rem;
}

.badge {
    display: inline-block;
    font-family: 'Inter', sans-serif;
    font-size: 0.75rem;
    font-weight: 650;
    border-radius: 999px;
    padding: 0.28rem 0.68rem;
    border: 1px solid;
}

.badge-blue   { color: #1e40af; background: #eff6ff; border-color: #bfdbfe; }
.badge-teal   { color: #047857; background: #ecfdf5; border-color: #a7f3d0; }
.badge-violet { color: #3730a3; background: #eef2ff; border-color: #c7d2fe; }

.st-key-hero_box .badge-category { color: rgba(255,255,255,0.55); }
.st-key-hero_box .badge {
    color: #ffffff;
    background: rgba(255,255,255,0.13);
    border-color: rgba(255,255,255,0.28);
}
.st-key-hero_box .badge-teal { color: #bbf7d0; }
.st-key-hero_box .badge-violet { color: #ddd6fe; }

/* IMAGES / CAROUSEL */
.image-frame {
    margin: 1rem 0 0.5rem;
    border-radius: 14px;
    overflow: hidden;
    border: 1px solid var(--line);
    background: #ffffff;
    box-shadow: 0 4px 14px rgba(15,23,42,0.06);
}

.image-frame img {
    display: block;
    border-radius: 14px;
}

.carousel-counter {
    text-align: center;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    letter-spacing: 0.12em;
    color: var(--soft);
    margin-top: 0.85rem;
}

.empty-box {
    border: 1px dashed #cbd5e1;
    border-radius: 14px;
    padding: 2.2rem;
    text-align: center;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.12em;
    color: var(--soft);
    background: rgba(248,250,252,0.9);
}

/* BUTTONS */
.stButton > button {
    min-height: 42px;
    border-radius: 8px !important;
    border: 1px solid var(--line) !important;
    background: rgba(255,255,255,0.92) !important;
    color: var(--blue-dark) !important;
    font-size: 1rem !important;
    font-weight: 700 !important;
    width: 100%;
    box-shadow: 0 2px 6px rgba(15,23,42,0.06) !important;
}

.stButton > button:hover {
    border-color: #bfdbfe !important;
    box-shadow: 0 4px 14px rgba(37,99,235,0.12) !important;
}

.stDownloadButton > button {
    width: 100%;
    min-height: 52px;
    border-radius: 10px !important;
    border: none !important;
    background: linear-gradient(135deg, var(--blue-dark), var(--blue)) !important;
    color: #ffffff !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.86rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    box-shadow: 0 4px 14px rgba(37,99,235,0.28) !important;
}

.stDownloadButton > button:hover {
    opacity: 0.94 !important;
    box-shadow: 0 8px 22px rgba(37,99,235,0.38) !important;
}

/* Link buttons — same visual style as Download CV buttons.
   Streamlit versions may render link buttons either as a[data-testid="stLinkButton"]
   or as div[data-testid="stLinkButton"] > a, so both selectors are targeted. */
a[data-testid="stLinkButton"],
div[data-testid="stLinkButton"] > a,
div[data-testid="stLinkButton"] a,
.stLinkButton a {
    display: inline-flex !important;
    justify-content: center !important;
    align-items: center !important;
    width: 100% !important;
    min-height: 52px !important;
    border-radius: 10px !important;
    border: none !important;
    background: linear-gradient(135deg, var(--blue-dark), var(--blue)) !important;
    background-color: var(--blue) !important;
    color: #ffffff !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.86rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.06em !important;
    text-transform: uppercase !important;
    text-decoration: none !important;
    box-shadow: 0 4px 14px rgba(37,99,235,0.28) !important;
    transition: opacity 0.2s ease, box-shadow 0.2s ease, transform 0.15s ease !important;
}

a[data-testid="stLinkButton"]:hover,
div[data-testid="stLinkButton"] > a:hover,
div[data-testid="stLinkButton"] a:hover,
.stLinkButton a:hover {
    opacity: 0.94 !important;
    box-shadow: 0 8px 22px rgba(37,99,235,0.38) !important;
    transform: translateY(-1px) !important;
}

a[data-testid="stLinkButton"] *,
div[data-testid="stLinkButton"] a *,
a[data-testid="stLinkButton"]:visited,
a[data-testid="stLinkButton"]:active,
div[data-testid="stLinkButton"] a:visited,
div[data-testid="stLinkButton"] a:active {
    color: #ffffff !important;
}


/* Footer / caption harmonisation */
.stCaptionContainer, .stMarkdown p {
    color: var(--muted);
}
"""

inject_css(CSS)


# =========================
# HERO
# =========================
with st.container(key="hero_box"):
    hero_badge_groups = [
        ("Mainframe Stack", "violet", ["COBOL", "JCL", "z/OS", "DB2", "VSAM", "CICS"]),
        ("Modern Stack", "blue", ["Python", "SQL", "PostgreSQL", "GCP", "Docker", "GitHub"]),
    ]

    st.markdown(
        '<div class="hero-eyebrow">Portfolio — Nicolas Mayeur</div>'
        '<div class="hero-name">Mainframe Developer<br>Critical Information Systems & Modernization</div>'
        f'{render_badge_groups(hero_badge_groups)}',
        unsafe_allow_html=True,
    )

    st.link_button("View GitHub repos →", "https://github.com/MYR-Nicolas", type="primary")


# =========================
# ABOUT
# =========================
_, col, _ = st.columns([0.3, 9, 0.3])

with col:
    render_section_label("Professional Profile", "00 —")

    with st.container(key="about_box"):
        text = (
            PRESENTATION_TEXT
            if st.session_state.presentation_expanded
            else truncate_text(PRESENTATION_TEXT)
        )

        st.markdown(
            f'<div class="presentation-text">{text}</div>',
            unsafe_allow_html=True,
        )

        label = "Show less" if st.session_state.presentation_expanded else "Read more"
        st.button(label, key="presentation_toggle", on_click=toggle_presentation)


# =========================
# CV
# =========================
_, col, _ = st.columns([0.3, 9, 0.3])

with col:
    render_section_label("Curriculum Vitæ", "01 —")

    with st.container(key="cv_box"):
        c1, c2 = st.columns(2)

        with c1:
            if CV_FR_PATH.exists():
                st.download_button(
                    "Download CV — FR",
                    read_bytes(CV_FR_PATH),
                    "CV_MAYEUR_Nicolas.pdf",
                    mime="application/pdf",
                )
            else:
                st.caption("Coming soon")

        with c2:
            if CV_EN_PATH.exists():
                st.download_button(
                    "Download CV — EN",
                    read_bytes(CV_EN_PATH),
                    "CV_MAYEUR_Nicolas_EN.pdf",
                    mime="application/pdf",
                )
            else:
                st.caption("Coming soon")


# =========================
# PROJECTS
# =========================
_, col, _ = st.columns([0.3, 9, 0.3])

with col:
    render_section_label("Featured Projects", "02 —")

    project_order = ["project_4", "project_1", "project_2"]

    for project_key in project_order:
        render_project_carousel(
            container_key=f"{project_key}_box",
            title=PROJECT_TITLES[project_key],
            num=PROJECT_NUMS[project_key],
            images=PROJECT_IMAGES[project_key],
            key_prefix=project_key,
            url=PROJECT_LINKS[project_key],
            badge_groups=PROJECT_BADGE_GROUPS[project_key],
        )