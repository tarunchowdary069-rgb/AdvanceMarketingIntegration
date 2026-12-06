"""Interactive Streamlit portal for Advanced Marketing Integration."""

from __future__ import annotations

import base64
import mimetypes
from datetime import datetime
from pathlib import Path
from textwrap import dedent
from typing import TypedDict

import streamlit as st


st.set_page_config(
    page_title="Advanced Marketing Integration",
    page_icon=":material/insights:",
    layout="wide",
    initial_sidebar_state="collapsed",
)

PROJECT_ROOT = Path(__file__).resolve().parent
IMAGE_DIRECTORY = PROJECT_ROOT / "images" / "images"
QUANTUM_BACKGROUND_IMAGE = IMAGE_DIRECTORY / "quantum-background.png"

BASE_URL = "https://tarunchowdary069-rgb.github.io/AdvanceMarketingIntegration"
MAIN_SITE_URL = f"{BASE_URL}/index.html"
AGRICULTURE_URL = f"{BASE_URL}/quantum-enabled-agriculture.html"
HEALTHCARE_URL = f"{BASE_URL}/quantum-technologies-healthcare-systems.html"
ROBOTICS_URL = f"{BASE_URL}/future-of-search-marketing.html"
VERIFIABILITY_URL = f"{BASE_URL}/verifiability-revolution.html"


@st.cache_data(show_spinner=False)
def image_to_data_uri(path: Path) -> str | None:
    if not path.is_file():
        return None

    mime_types = {
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".webp": "image/webp",
    }
    mime_type = mime_types.get(path.suffix.lower())
    if mime_type is None:
        mime_type, _ = mimetypes.guess_type(path.name)
    if mime_type is None:
        return None

    image_data = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime_type};base64,{image_data}"


BACKGROUND_IMAGE_DATA_URI = image_to_data_uri(QUANTUM_BACKGROUND_IMAGE)
if BACKGROUND_IMAGE_DATA_URI is None:
    HERO_BACKGROUND = "linear-gradient(135deg, #10233d, #071426)"
else:
    HERO_BACKGROUND = (
        "linear-gradient(90deg, rgba(2, 12, 27, 0.96) 0%, "
        "rgba(2, 12, 27, 0.82) 48%, rgba(2, 12, 27, 0.58) 100%), "
        f"url('{BACKGROUND_IMAGE_DATA_URI}')"
    )


class Publication(TypedDict):
    slug: str
    category: str
    publication_date: str
    date_iso: str
    title: str
    summary: str
    images: tuple[Path, ...]
    url: str
    keywords: tuple[str, ...]


AGRICULTURE_SUMMARY = (
    "Precision for the planet. Resilience for agriculture. Food security for all. "
    "Advancing quantum sensing, responsible AI and agricultural intelligence to "
    "create measurable value for farmers, communities and the global food system."
)
HEALTHCARE_SUMMARY = (
    "Reimagining global healthcare through quantum intelligence, precision "
    "innovation and resilient health systems for humanity."
)
ROBOTICS_SUMMARY = (
    "Advancing a human-centred future where quantum intelligence, autonomous "
    "systems and responsible robotics strengthen industries, societies and "
    "sustainable development."
)
VERIFIABILITY_SUMMARY = (
    "Building a new global standard of digital trust through verifiable "
    "intelligence, transparent evidence and accountable innovation."
)

PUBLICATIONS: tuple[Publication, ...] = (
    {
        "slug": "agriculture",
        "category": "Quantum Agriculture",
        "publication_date": "November 19, 2026",
        "date_iso": "2026-11-19",
        "title": "Quantum-Enabled Agriculture",
        "summary": AGRICULTURE_SUMMARY,
        "images": (
            IMAGE_DIRECTORY / "quantum-agriculture-featured.png",
            IMAGE_DIRECTORY / "quantum-agriculture-hero.webp",
        ),
        "url": AGRICULTURE_URL,
        "keywords": (
            "quantum",
            "agriculture",
            "farming",
            "sensing",
            "artificial intelligence",
            "food security",
            "sustainable development",
        ),
    },
    {
        "slug": "healthcare",
        "category": "Quantum Healthcare",
        "publication_date": "November 18, 2026",
        "date_iso": "2026-11-18",
        "title": "Quantum Technologies in Healthcare Systems",
        "summary": HEALTHCARE_SUMMARY,
        "images": (
            IMAGE_DIRECTORY
            / "quantum_healthcare_maximum_information_banner_1600x600.png",
            IMAGE_DIRECTORY / "quantum-healthcare-hero.webp",
        ),
        "url": HEALTHCARE_URL,
        "keywords": (
            "quantum",
            "healthcare",
            "health systems",
            "precision innovation",
            "medicine",
        ),
    },
    {
        "slug": "cyber-physical-systems",
        "category": "Quantum Systems",
        "publication_date": "October 13, 2026",
        "date_iso": "2026-10-13",
        "title": "Quantum Synergies in Cyber-Physical Systems",
        "summary": ROBOTICS_SUMMARY,
        "images": (
            IMAGE_DIRECTORY
            / "quantum_robotics_maximum_information_banner_1600x600.png",
            IMAGE_DIRECTORY / "quantum-robotics-hero.png",
        ),
        "url": ROBOTICS_URL,
        "keywords": (
            "quantum",
            "cyber-physical systems",
            "autonomous systems",
            "robotics",
            "sustainable development",
        ),
    },
    {
        "slug": "verifiability",
        "category": "Responsible AI",
        "publication_date": "October 13, 2026",
        "date_iso": "2026-10-13",
        "title": "The Verifiability Revolution",
        "summary": VERIFIABILITY_SUMMARY,
        "images": (
            IMAGE_DIRECTORY
            / "verifiability_maximum_information_banner_1600x600.png",
            IMAGE_DIRECTORY / "verifiability-ai-hero.png",
        ),
        "url": VERIFIABILITY_URL,
        "keywords": (
            "responsible AI",
            "verifiability",
            "digital trust",
            "transparent evidence",
            "accountability",
        ),
    },
)


def render_image(
    image_paths: tuple[Path, ...],
    alt_text: str,
    *,
    caption: str | None = None,
) -> None:
    for image_path in image_paths:
        if image_path.is_file():
            st.image(
                image_path,
                caption=caption,
                width="stretch",
                alt=alt_text,
            )
            return

    unavailable_images = ", ".join(path.name for path in image_paths)
    st.error(f"Image unavailable: {unavailable_images}")


def render_publication_card(publication: Publication) -> None:
    slug = publication["slug"]
    with st.container(border=True, key=f"publication-card-{slug}"):
        render_image(
            publication["images"],
            f"{publication['title']} publication artwork",
        )
        st.markdown(
            dedent(
                f"""
                <article class="publication-card-copy">
                    <div class="publication-meta">
                        <span class="publication-category">{publication["category"]}</span>
                        <time datetime="{publication["date_iso"]}">{publication["publication_date"]}</time>
                    </div>
                    <h3>{publication["title"]}</h3>
                    <p>{publication["summary"]}</p>
                </article>
                """
            ),
            unsafe_allow_html=True,
        )
        st.link_button(
            "Read article",
            publication["url"],
            key=f"read-article-{slug}",
            type="primary",
            width="stretch",
        )


def render_feature_section(
    publication: Publication,
    *,
    heading: str,
    button_label: str,
) -> None:
    slug = publication["slug"]
    with st.container(border=True, key=f"full-feature-{slug}"):
        render_image(
            publication["images"],
            f"{publication['title']} full-width research artwork",
        )
        st.markdown(
            dedent(
                f"""
                <section class="full-feature-copy">
                    <div class="publication-meta">
                        <span class="publication-category">{publication["category"]}</span>
                        <time datetime="{publication["date_iso"]}">{publication["publication_date"]}</time>
                    </div>
                    <h2>{heading}</h2>
                    <p>{publication["summary"]}</p>
                </section>
                """
            ),
            unsafe_allow_html=True,
        )
        st.link_button(
            button_label,
            publication["url"],
            key=f"open-research-{slug}",
            type="primary",
            width="stretch",
        )


st.markdown(
    dedent(
        """
        <style>
        :root {
            --ami-background: #071426;
            --ami-surface: #10233d;
            --ami-primary: #2563eb;
            --ami-primary-hover: #1d4ed8;
            --ami-cyan: #22d3ee;
            --ami-text: #f8fafc;
            --ami-muted: #cbd5e1;
            --ami-border: rgba(148, 163, 184, 0.30);
            --ami-shadow: rgba(0, 0, 0, 0.24);
        }

        *,
        *::before,
        *::after {
            box-sizing: border-box;
        }

        html,
        body,
        .stApp {
            background: var(--ami-background);
            color: var(--ami-text);
        }

        header[data-testid="stHeader"] {
            background: var(--ami-background);
        }

        .block-container {
            max-width: 1180px;
            padding: clamp(1.25rem, 4vw, 3rem) clamp(12px, 3vw, 24px) 3rem;
        }

        .ami-site-header {
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            justify-content: space-between;
            gap: 0.8rem 1.5rem;
            margin-bottom: 1.5rem;
            padding: 1rem clamp(0.9rem, 2.5vw, 1.5rem);
            border: 1px solid var(--ami-border);
            border-radius: 16px;
            background: var(--ami-surface);
            box-shadow: 0 8px 24px var(--ami-shadow);
        }

        .ami-brand {
            flex: 1 1 14rem;
            color: var(--ami-text);
            font-size: clamp(1rem, 2vw, 1.2rem);
            font-weight: 750;
            line-height: 1.35;
            text-decoration: none;
            overflow-wrap: anywhere;
        }

        .ami-navigation,
        .footer-links {
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            gap: 0.35rem 0.9rem;
        }

        .ami-navigation a,
        .footer-links a {
            color: var(--ami-muted);
            font-size: 0.875rem;
            font-weight: 650;
            line-height: 1.5;
            text-decoration: none;
            overflow-wrap: anywhere;
        }

        .ami-navigation a:hover,
        .footer-links a:hover {
            color: var(--ami-cyan);
        }

        .st-key-primary-hero {
            width: 100%;
            min-height: 620px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            padding: clamp(1.1rem, 3vw, 2rem);
            border: 1px solid var(--ami-border);
            border-radius: 24px;
            background-image: __HERO_BACKGROUND__;
            background-position: center;
            background-repeat: no-repeat;
            background-size: cover;
            box-shadow: 0 20px 56px var(--ami-shadow);
            overflow-wrap: anywhere;
        }

        .primary-hero-copy {
            padding: clamp(0.25rem, 1vw, 0.8rem);
        }

        .ami-eyebrow {
            margin: 0 0 0.75rem;
            color: var(--ami-cyan);
            font-size: 0.875rem;
            font-weight: 750;
            letter-spacing: 0.08em;
            line-height: 1.45;
            text-transform: uppercase;
        }

        .primary-hero-copy h1 {
            max-width: 18ch;
            margin: 0;
            color: #ffffff;
            font-size: clamp(2.1rem, 5.6vw, 4.25rem);
            letter-spacing: -0.04em;
            line-height: 1.06;
            overflow-wrap: anywhere;
        }

        .primary-hero-copy .ami-eyebrow,
        .latest-research-copy .ami-eyebrow {
            color: #7dd3fc;
        }

        .hero-description,
        .latest-research-copy p,
        .section-intro,
        .publication-card-copy p,
        .full-feature-copy p,
        .about-copy p,
        .collaboration-intro > p:last-child,
        .leadership-copy > p:last-child {
            color: var(--ami-muted);
            font-size: 1rem;
            line-height: 1.75;
        }

        .hero-description {
            max-width: 65ch;
            margin: 1rem 0 0;
            color: #d6e2f2;
        }

        .ami-badges {
            display: flex;
            flex-wrap: wrap;
            gap: 0.55rem;
            margin-top: 1.2rem;
        }

        .ami-badge {
            display: inline-flex;
            align-items: center;
            min-height: 2rem;
            padding: 0.35rem 0.75rem;
            border: 1px solid var(--ami-border);
            border-radius: 999px;
            background: rgba(7, 20, 38, 0.55);
            color: var(--ami-text);
            font-size: 0.875rem;
            line-height: 1.35;
        }

        .hero-actions {
            display: flex;
            flex-wrap: wrap;
            gap: 0.75rem;
            margin-top: 1.4rem;
        }

        .ami-button {
            display: inline-flex;
            min-height: 2.75rem;
            align-items: center;
            justify-content: center;
            padding: 0.7rem 1rem;
            border: 1px solid var(--ami-primary);
            border-radius: 10px;
            background: var(--ami-primary);
            color: var(--ami-text);
            font-size: 0.95rem;
            font-weight: 700;
            line-height: 1.35;
            text-align: center;
            text-decoration: none;
            overflow-wrap: anywhere;
        }

        .ami-button:hover {
            border-color: var(--ami-primary-hover);
            background: var(--ami-primary-hover);
            color: var(--ami-text);
        }

        .ami-button-secondary {
            border-color: var(--ami-border);
            background: transparent;
        }

        .ami-button-secondary:hover {
            border-color: var(--ami-cyan);
            background: rgba(34, 211, 238, 0.08);
        }

        .st-key-latest-research-panel,
        .st-key-about-card,
        .st-key-leadership-portrait,
        .st-key-leadership-profile,
        .st-key-full-feature-agriculture,
        .st-key-full-feature-healthcare,
        .st-key-publication-card-agriculture,
        .st-key-publication-card-healthcare,
        .st-key-publication-card-cyber-physical-systems,
        .st-key-publication-card-verifiability {
            height: 100%;
            padding: clamp(0.85rem, 2vw, 1.2rem);
            border-color: var(--ami-border);
            border-radius: 20px;
            background: var(--ami-surface);
            box-shadow: 0 12px 32px var(--ami-shadow);
            overflow-wrap: anywhere;
        }

        .st-key-latest-research-panel [data-testid="stImage"],
        .st-key-full-feature-agriculture [data-testid="stImage"],
        .st-key-full-feature-healthcare [data-testid="stImage"],
        .st-key-publication-card-agriculture [data-testid="stImage"],
        .st-key-publication-card-healthcare [data-testid="stImage"],
        .st-key-publication-card-cyber-physical-systems [data-testid="stImage"],
        .st-key-publication-card-verifiability [data-testid="stImage"],
        .st-key-leadership-portrait [data-testid="stImage"] {
            max-width: 100%;
            overflow: hidden;
            border: 1px solid var(--ami-border);
            border-radius: 14px;
            background: var(--ami-background);
        }

        [data-testid="stImage"] img[alt] {
            display: block;
            width: 100%;
            max-width: 100%;
            height: auto;
            object-fit: contain;
        }

        .st-key-latest-research-panel {
            border-color: rgba(125, 211, 252, 0.32);
            background: rgba(2, 12, 27, 0.94);
        }

        .latest-research-copy {
            padding: 0.9rem 0.15rem 0.25rem;
        }

        .latest-research-copy h2,
        .about-copy h2,
        .leadership-copy h2 {
            margin: 0.2rem 0 0.75rem;
            color: var(--ami-text);
            font-size: clamp(1.45rem, 3vw, 2rem);
            line-height: 1.25;
            overflow-wrap: anywhere;
        }

        .latest-research-copy p,
        .about-copy p,
        .leadership-copy > p:last-child {
            margin: 0 0 0.9rem;
        }

        [data-testid="stTextInput"] input {
            min-height: 2.8rem;
            border-color: var(--ami-border);
            background: var(--ami-surface);
            color: var(--ami-text);
            font-size: 1rem;
        }

        [data-testid="stTextInput"] input::placeholder {
            color: var(--ami-muted);
            opacity: 0.9;
        }

        .section-heading {
            margin: 2.8rem 0 1rem;
        }

        .ami-section-title {
            margin: 0.2rem 0 0.65rem;
            color: var(--ami-text);
            font-size: clamp(1.6rem, 3.5vw, 2.4rem);
            line-height: 1.2;
            overflow-wrap: anywhere;
        }

        .section-intro {
            max-width: 68ch;
            margin: 0;
        }

        .publication-card-copy {
            padding: 0.9rem 0.15rem 0.4rem;
        }

        .publication-meta {
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            gap: 0.55rem 0.8rem;
            color: var(--ami-muted);
            font-size: 0.875rem;
            line-height: 1.5;
        }

        .publication-category {
            display: inline-flex;
            padding: 0.3rem 0.65rem;
            border: 1px solid rgba(34, 211, 238, 0.45);
            border-radius: 999px;
            background: rgba(34, 211, 238, 0.08);
            color: var(--ami-cyan);
            font-weight: 700;
        }

        .publication-card-copy h3 {
            margin: 0.8rem 0 0.55rem;
            color: var(--ami-text);
            font-size: clamp(1.2rem, 2.4vw, 1.55rem);
            line-height: 1.3;
            overflow-wrap: anywhere;
        }

        .publication-card-copy p,
        .full-feature-copy p {
            margin: 0 0 1rem;
        }

        [data-testid="stLinkButton"] a {
            width: 100%;
            min-height: 2.75rem;
            border: 1px solid var(--ami-primary);
            border-radius: 10px;
            background: var(--ami-primary);
            color: var(--ami-text);
            font-size: 0.95rem;
            font-weight: 700;
            white-space: normal;
        }

        [data-testid="stLinkButton"] a:hover {
            border-color: var(--ami-primary-hover);
            background: var(--ami-primary-hover);
            color: var(--ami-text);
        }

        .feature-section-heading {
            margin-bottom: 1rem;
        }

        .full-feature-copy {
            padding: 1rem 0.15rem 0.25rem;
        }

        .full-feature-copy h2 {
            margin: 0.8rem 0 0.65rem;
            color: var(--ami-text);
            font-size: clamp(1.5rem, 3.4vw, 2.3rem);
            line-height: 1.2;
            overflow-wrap: anywhere;
        }

        .ami-publication-notice {
            margin: 1.8rem 0 0;
            padding: 1rem 1.15rem;
            border: 1px solid var(--ami-border);
            border-left: 4px solid var(--ami-cyan);
            border-radius: 12px;
            background: var(--ami-surface);
            color: var(--ami-muted);
            font-size: 0.95rem;
            line-height: 1.65;
            overflow-wrap: anywhere;
        }

        .ami-publication-notice a {
            color: var(--ami-cyan);
            font-weight: 700;
            text-decoration: underline;
            text-underline-offset: 0.2em;
        }

        .st-key-about-card {
            margin-top: 3rem;
            padding: clamp(1.2rem, 4vw, 2.4rem);
            border-left: 4px solid var(--ami-primary);
        }

        .about-copy h2 {
            max-width: 28ch;
            font-size: clamp(1.6rem, 3.8vw, 2.5rem);
        }

        .about-copy p:last-child {
            max-width: 75ch;
            margin-bottom: 0;
        }

        .collaboration-intro {
            margin: 3rem 0 1.3rem;
            padding: clamp(1.25rem, 4vw, 2.5rem);
            border: 1px solid var(--ami-border);
            border-radius: 22px;
            background:
                radial-gradient(circle at 90% 15%, rgba(34, 211, 238, 0.1), transparent 34%),
                var(--ami-surface);
            box-shadow: 0 16px 40px var(--ami-shadow);
        }

        .collaboration-intro h2 {
            max-width: 25ch;
            margin: 0;
            color: var(--ami-text);
            font-size: clamp(1.7rem, 4.5vw, 3rem);
            line-height: 1.15;
            overflow-wrap: anywhere;
        }

        .collaboration-intro > p:last-child {
            max-width: 72ch;
            margin: 1rem 0 0;
        }

        .st-key-leadership-portrait [data-testid="stImage"] {
            overflow: hidden;
            border-radius: 16px;
        }

        .st-key-leadership-portrait [data-testid="stCaptionContainer"] {
            color: var(--ami-muted);
            font-size: 0.875rem;
        }

        .leadership-copy {
            padding: clamp(0.25rem, 2vw, 1rem);
        }

        .leadership-copy h2 {
            font-size: clamp(1.7rem, 4vw, 2.6rem);
        }

        .leadership-copy p {
            color: var(--ami-muted);
            font-size: 1rem;
            line-height: 1.7;
            overflow-wrap: anywhere;
        }

        .leadership-copy .profile-role {
            margin: 0 0 0.35rem;
            color: var(--ami-text);
            font-size: 1.05rem;
            font-weight: 700;
        }

        .leadership-copy .profile-organisation {
            margin: 0 0 1rem;
            color: var(--ami-cyan);
            font-weight: 650;
        }

        .st-key-strategic-partnership-cta {
            margin-top: 3rem;
            padding: clamp(1.2rem, 4vw, 2.5rem);
            border: 1px solid rgba(34, 211, 238, 0.42);
            border-radius: 22px;
            background:
                radial-gradient(circle at 95% 0%, rgba(34, 211, 238, 0.24), transparent 38%),
                linear-gradient(120deg, #1d4ed8, #10233d 78%);
            box-shadow: 0 20px 52px rgba(0, 0, 0, 0.3);
        }

        .partnership-cta-copy h2 {
            max-width: 24ch;
            margin: 0;
            color: var(--ami-text);
            font-size: clamp(1.55rem, 3.8vw, 2.6rem);
            line-height: 1.2;
            overflow-wrap: anywhere;
        }

        .partnership-cta-copy .partnership-focus {
            margin: 0.8rem 0 0;
            color: var(--ami-muted);
            font-size: 1rem;
            font-weight: 650;
            line-height: 1.6;
        }

        .st-key-partnership-cta-action {
            display: flex;
            align-items: center;
        }

        .st-key-partnership-contact-link a {
            min-height: 3.1rem;
            border-color: var(--ami-cyan);
            background: var(--ami-cyan);
            color: #071426;
        }

        .st-key-partnership-contact-link a:hover {
            border-color: #67e8f9;
            background: #67e8f9;
            color: #071426;
        }

        .ami-footer {
            margin-top: 2.5rem;
            padding: 1.5rem 0.25rem 0;
            border-top: 1px solid var(--ami-border);
            color: var(--ami-muted);
            font-size: 0.9rem;
            line-height: 1.6;
        }

        .footer-brand p {
            margin: 0.2rem 0;
        }

        .footer-brand .footer-title {
            color: var(--ami-text);
            font-size: 1rem;
            font-weight: 750;
        }

        .footer-links {
            margin: 1rem 0;
            gap: 0.5rem 1rem;
        }

        .footer-copyright {
            margin: 0;
            font-size: 0.875rem;
            overflow-wrap: anywhere;
        }

        a:focus-visible,
        button:focus-visible,
        input:focus-visible {
            outline: 3px solid var(--ami-cyan);
            outline-offset: 3px;
        }

        @media (max-width: 759px) {
            .st-key-primary-hero {
                min-height: auto;
                padding: 16px;
                background-position: center;
            }

            .st-key-primary-hero [data-testid="stHorizontalBlock"] {
                flex-direction: column;
                gap: 1.5rem;
            }

            .st-key-primary-hero [data-testid="stColumn"] {
                width: 100% !important;
                max-width: 100% !important;
                min-width: 100% !important;
                flex: 1 1 100% !important;
            }

            .primary-hero-copy h1 {
                font-size: clamp(2.4rem, 12vw, 4rem);
            }

            .ami-site-header {
                align-items: flex-start;
                flex-direction: column;
            }

            .ami-brand {
                flex-basis: auto;
            }

            .ami-navigation {
                width: 100%;
                gap: 0.35rem 0.8rem;
            }

            .hero-actions {
                flex-direction: column;
            }

            .hero-actions .ami-button {
                width: 100%;
            }

            .ami-footer {
                margin-top: 2rem;
            }
        }
        </style>
        """
    ).replace("__HERO_BACKGROUND__", HERO_BACKGROUND),
    unsafe_allow_html=True,
)

st.markdown(
    dedent(
        f"""
        <header class="ami-site-header">
            <a class="ami-brand" href="#overview">Advanced Marketing Integration</a>
            <nav class="ami-navigation" aria-label="Primary navigation">
                <a href="#overview">Overview</a>
                <a href="#publications">Publications</a>
                <a href="#about">About</a>
                <a href="#collaboration">Collaboration</a>
                <a href="#contact">Contact</a>
                <a href="{MAIN_SITE_URL}">Full publication</a>
            </nav>
        </header>
        """
    ),
    unsafe_allow_html=True,
)

with st.container(key="primary-hero"):
    hero_copy_column, latest_article_column = st.columns(
        [1.5, 1],
        gap="large",
        vertical_alignment="center",
        wrap=True,
    )
    with hero_copy_column:
        with st.container(key="primary-hero-copy"):
            st.markdown(
                dedent(
                    """
                    <section
                        id="overview"
                        class="primary-hero-copy"
                        aria-label="Quantum technology background representing connected digital industries."
                    >
                        <p class="ami-eyebrow">MARKETING, TECHNOLOGY AND INDUSTRY</p>
                        <h1>Research for the next generation of digital industry.</h1>
                        <p class="hero-description">
                            Explore accessible, research-oriented articles connecting
                            marketing, artificial intelligence, quantum computing,
                            healthcare, VLSI, embedded systems and intelligent robotics.
                        </p>
                        <div class="ami-badges" aria-label="Research areas">
                            <span class="ami-badge">Quantum Technology</span>
                            <span class="ami-badge">Responsible AI</span>
                            <span class="ami-badge">Digital Marketing</span>
                            <span class="ami-badge">Sustainable Innovation</span>
                        </div>
                        <div class="hero-actions">
                            <a class="ami-button" href="#publications">Explore articles</a>
                            <a class="ami-button ami-button-secondary" href="#about">About this project</a>
                        </div>
                    </section>
                    """
                ),
                unsafe_allow_html=True,
            )

    latest_agriculture = PUBLICATIONS[0]
    with latest_article_column:
        with st.container(border=True, key="latest-research-panel"):
            render_image(
                latest_agriculture["images"],
                "Quantum-Enabled Agriculture publication artwork",
            )
            st.markdown(
                dedent(
                    f"""
                    <aside class="latest-research-copy" aria-labelledby="latest-research-title">
                        <p class="ami-eyebrow">LATEST ARTICLE</p>
                        <h2 id="latest-research-title">Quantum-Enabled Agriculture</h2>
                        <p>
                            Building the evidence, infrastructure and global partnerships
                            required to transform quantum sensing, agricultural AI and
                            secure digital systems into scalable solutions for resilient
                            and sustainable farming.
                        </p>
                    </aside>
                    """
                ),
                unsafe_allow_html=True,
            )
            st.link_button(
                "Explore the research programme",
                AGRICULTURE_URL,
                key="latest-research-link",
                type="primary",
                width="stretch",
            )

st.markdown(
    dedent(
        """
        <div id="publications"></div>
        <section class="section-heading">
            <p class="ami-eyebrow">Research library</p>
            <h2 class="ami-section-title">Explore the publications</h2>
            <p class="section-intro">
                Search research across quantum technology, healthcare, responsible
                artificial intelligence and intelligent systems.
            </p>
        </section>
        """
    ),
    unsafe_allow_html=True,
)

search_query = st.text_input(
    "Search publications",
    placeholder="Search by topic, technology or industry",
    type="search",
)
normalized_query = search_query.strip().casefold()
matching_publications = [
    publication
    for publication in PUBLICATIONS
    if normalized_query
    in " ".join(
        (
            publication["category"],
            publication["publication_date"],
            publication["title"],
            publication["summary"],
            *publication["keywords"],
        )
    ).casefold()
]

if matching_publications:
    with st.grid("auto", min_column_width=360, gap="large"):
        for publication in matching_publications:
            render_publication_card(publication)
else:
    st.info("No publications matched your search.")

st.markdown(
    dedent(
        f"""
        <section class="ami-publication-notice">
            Browse the complete collection of research and publications on
            <a href="{MAIN_SITE_URL}">the GitHub Pages publication</a>.
        </section>
        """
    ),
    unsafe_allow_html=True,
)

st.markdown(
    dedent(
        """
        <div id="agriculture-programme"></div>
        <section class="section-heading feature-section-heading">
            <p class="ami-eyebrow">Quantum Agriculture</p>
            <h2 class="ami-section-title">A programme for resilient and sustainable farming</h2>
        </section>
        """
    ),
    unsafe_allow_html=True,
)
render_feature_section(
    PUBLICATIONS[0],
    heading="Quantum-Enabled Agriculture",
    button_label="Open agriculture research",
)

st.markdown(
    dedent(
        """
        <div id="healthcare-programme"></div>
        <section class="section-heading feature-section-heading">
            <p class="ami-eyebrow">Quantum Healthcare</p>
            <h2 class="ami-section-title">Research for resilient health systems</h2>
        </section>
        """
    ),
    unsafe_allow_html=True,
)
render_feature_section(
    PUBLICATIONS[1],
    heading="Quantum Technologies in Healthcare Systems",
    button_label="Open healthcare research",
)

with st.container(border=True, key="about-card"):
    st.markdown(
        dedent(
            """
            <section id="about" class="about-copy">
                <p class="ami-eyebrow">About</p>
                <h2>Connecting research with practical industry opportunities.</h2>
                <p>
                    Advanced Marketing Integration explores how advanced technologies
                    can support responsible marketing, intelligent products,
                    healthcare innovation and future-ready digital experiences.
                </p>
            </section>
            """
        ),
        unsafe_allow_html=True,
    )

st.markdown(
    dedent(
        """
        <div id="collaboration"></div>
        <section class="collaboration-intro">
            <p class="ami-eyebrow">Quantum Research Collaboration</p>
            <h2>Connect Quantum Ideas with Real-World Impact</h2>
            <p>
                Initiate a strategic partnership across quantum technologies,
                responsible artificial intelligence, aerospace engineering,
                healthcare systems and sustainable innovation.
            </p>
        </section>
        """
    ),
    unsafe_allow_html=True,
)

with st.grid("auto", min_column_width=340, gap="large"):
    with st.container(border=True, key="leadership-portrait"):
        render_image(
            (IMAGE_DIRECTORY / "tarun-sai-profile.jpeg",),
            "Professional portrait of Sakhamuri Tarun Sai",
            caption="Research and innovation leadership profile",
        )
    with st.container(border=True, key="leadership-profile"):
        st.markdown(
            dedent(
                """
                <section class="leadership-copy">
                    <p class="ami-eyebrow">Research and Innovation Leadership</p>
                    <h2>Sakhamuri Tarun Sai</h2>
                    <p class="profile-role">
                        Chairman of the Board and Chief Executive Officer
                    </p>
                    <p class="profile-organisation">Galaxy Universal Fintech Solutions</p>
                    <p>
                        Advancing research and development across quantum technology,
                        artificial intelligence, aerospace engineering, healthcare
                        systems and sustainable innovation.
                    </p>
                </section>
                """
            ),
            unsafe_allow_html=True,
        )

st.markdown(
    dedent(
        """
        <div id="contact"></div>
        """
    ),
    unsafe_allow_html=True,
)

with st.container(key="strategic-partnership-cta"):
    with st.grid("auto", min_column_width=400, gap="large"):
        with st.container(key="partnership-cta-copy"):
            st.markdown(
                dedent(
                    """
                    <section class="partnership-cta-copy">
                        <p class="ami-eyebrow">Quantum Research and Strategic Partnerships</p>
                        <h2>Transform a Research Vision into Collaborative Impact</h2>
                        <p class="partnership-focus">
                            Research · Co-development · Commercialisation
                        </p>
                    </section>
                    """
                ),
                unsafe_allow_html=True,
            )
        with st.container(key="partnership-cta-action"):
            st.link_button(
                "Start a Quantum Conversation",
                "mailto:tarunchowdary069@gmail.com?subject=Quantum%20Research%20and%20Strategic%20Collaboration",
                key="partnership-contact-link",
                type="primary",
                width="stretch",
            )

st.link_button(
    "Explore the Complete Publication",
    MAIN_SITE_URL,
    key="complete-publication-link",
    type="primary",
    width="stretch",
)

footer_links = "".join(
    f'<a href="{publication["url"]}">{publication["title"]}</a>'
    for publication in PUBLICATIONS
)
current_year = datetime.now().year
st.markdown(
    dedent(
        f"""
        <footer class="ami-footer">
            <div class="footer-brand">
                <p class="footer-title">Advanced Marketing Integration</p>
                <p>Research · Technology · Marketing · Impact</p>
            </div>
            <nav class="footer-links" aria-label="Publication links">
                {footer_links}
                <a href="{MAIN_SITE_URL}">Complete publication</a>
            </nav>
            <p class="footer-copyright">
                © {current_year} Advanced Marketing Integration. All rights reserved.
            </p>
        </footer>
        """
    ),
    unsafe_allow_html=True,
)
