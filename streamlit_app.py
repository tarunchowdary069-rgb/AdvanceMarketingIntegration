"""Research and publication portal for Advanced Marketing Integration."""

from __future__ import annotations

import base64
import html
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
PARTNERSHIP_URL = (
    "mailto:tarunchowdary069@gmail.com"
    "?subject=Quantum%20Research%20and%20Strategic%20Collaboration"
)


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


def escape_html(value: str) -> str:
    return html.escape(value, quote=True)


class Publication(TypedDict):
    slug: str
    category: str
    publication_date: str
    date_iso: str
    title: str
    summary: str
    image: Path
    fallback_image: Path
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

PUBLICATIONS: list[Publication] = [
    {
        "slug": "agriculture",
        "category": "Quantum Agriculture",
        "publication_date": "November 19, 2026",
        "date_iso": "2026-11-19",
        "title": "Quantum-Enabled Agriculture",
        "summary": AGRICULTURE_SUMMARY,
        "image": IMAGE_DIRECTORY / "quantum-agriculture-featured.png",
        "fallback_image": IMAGE_DIRECTORY / "quantum-agriculture-hero.webp",
        "url": AGRICULTURE_URL,
        "keywords": (
            "quantum",
            "agriculture",
            "farming",
            "precision agriculture",
            "quantum sensing",
            "agricultural intelligence",
            "artificial intelligence",
            "AI",
            "IoT",
            "robotics",
            "advanced materials",
            "irrigation",
            "food security",
            "sustainable farming",
            "sustainable agriculture",
        ),
    },
    {
        "slug": "healthcare",
        "category": "Quantum Healthcare",
        "publication_date": "November 18, 2026",
        "date_iso": "2026-11-18",
        "title": "Quantum Technologies in Healthcare Systems",
        "summary": HEALTHCARE_SUMMARY,
        "image": (
            IMAGE_DIRECTORY
            / "quantum_healthcare_maximum_information_banner_1600x600.png"
        ),
        "fallback_image": IMAGE_DIRECTORY / "quantum-healthcare-hero.webp",
        "url": HEALTHCARE_URL,
        "keywords": (
            "quantum",
            "healthcare",
            "health systems",
            "healthcare systems",
            "global healthcare",
            "medicine",
            "medical",
            "precision medicine",
            "precision innovation",
            "resilient health systems",
        ),
    },
    {
        "slug": "cyber-physical-systems",
        "category": "Quantum Systems",
        "publication_date": "October 13, 2026",
        "date_iso": "2026-10-13",
        "title": "Quantum Synergies in Cyber-Physical Systems",
        "summary": ROBOTICS_SUMMARY,
        "image": (
            IMAGE_DIRECTORY
            / "quantum_robotics_maximum_information_banner_1600x600.png"
        ),
        "fallback_image": IMAGE_DIRECTORY / "quantum-robotics-hero.png",
        "url": ROBOTICS_URL,
        "keywords": (
            "quantum",
            "cyber-physical systems",
            "cyber physical systems",
            "CPS",
            "autonomous systems",
            "robotics",
            "humanoid robotics",
            "VLSI",
            "embedded systems",
            "intelligent infrastructure",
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
        "image": (
            IMAGE_DIRECTORY
            / "verifiability_maximum_information_banner_1600x600.png"
        ),
        "fallback_image": IMAGE_DIRECTORY / "verifiability-ai-hero.png",
        "url": VERIFIABILITY_URL,
        "keywords": (
            "responsible AI",
            "responsible artificial intelligence",
            "verifiability",
            "digital trust",
            "trust",
            "transparency",
            "evidence",
            "digital security",
            "transparent evidence",
            "accountability",
            "accountable innovation",
        ),
    },
]


def select_existing_image(primary: Path, fallback: Path) -> Path:
    return primary if primary.is_file() else fallback


def render_image(
    image_path: Path,
    alt_text: str,
    *,
    caption: str | None = None,
    fallback_path: Path | None = None,
) -> None:
    selected_image = (
        select_existing_image(image_path, fallback_path)
        if fallback_path is not None
        else image_path
    )
    if selected_image.is_file():
        st.image(
            selected_image,
            caption=caption,
            width="stretch",
            alt=alt_text,
        )
        return

    unavailable_images = [image_path.name]
    if fallback_path is not None:
        unavailable_images.append(fallback_path.name)
    st.error(f"Image unavailable: {', '.join(unavailable_images)}")


def render_publication_card(publication: Publication) -> None:
    slug = publication["slug"]
    with st.container(border=True, key=f"publication-card-{slug}"):
        render_image(
            publication["image"],
            f"{publication['title']} publication artwork",
            fallback_path=publication["fallback_image"],
        )
        st.markdown(
            dedent(
                f"""
                <article class="publication-card-copy">
                    <div class="publication-meta">
                        <span class="publication-category">{escape_html(publication["category"])}</span>
                        <time datetime="{escape_html(publication["date_iso"])}">{escape_html(publication["publication_date"])}</time>
                    </div>
                    <h3>{escape_html(publication["title"])}</h3>
                    <p>{escape_html(publication["summary"])}</p>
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
            publication["image"],
            f"{publication['title']} full-width research artwork",
            fallback_path=publication["fallback_image"],
        )
        st.markdown(
            dedent(
                f"""
                <section class="full-feature-copy">
                    <div class="publication-meta">
                        <span class="publication-category">{escape_html(publication["category"])}</span>
                        <time datetime="{escape_html(publication["date_iso"])}">{escape_html(publication["publication_date"])}</time>
                    </div>
                    <h2>{escape_html(heading)}</h2>
                    <p>{escape_html(publication["summary"])}</p>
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
            color-scheme: dark;
            --ami-background: #071426;
            --ami-surface: #10233d;
            --ami-primary: #2563eb;
            --ami-primary-hover: #1d4ed8;
            --ami-cyan: #22d3ee;
            --ami-text: #f8fafc;
            --ami-muted: #cbd5e1;
            --ami-border: rgba(148, 163, 184, 0.30);
            --ami-shadow: rgba(0, 0, 0, 0.28);
        }

        *,
        *::before,
        *::after {
            box-sizing: border-box;
        }

        html,
        body,
        .stApp {
            min-width: 0;
            min-height: 100%;
            background: #030b18;
            color: var(--ami-text);
        }

        .stApp {
            overflow-x: clip;
        }

        .block-container {
            width: min(100%, 1180px);
            max-width: 1180px;
            padding: clamp(1.25rem, 3vw, 2rem) clamp(12px, 2.5vw, 24px) 3rem;
        }

        .ami-site-header {
            position: sticky;
            top: 0;
            z-index: 8;
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            justify-content: space-between;
            gap: 0.8rem 1.5rem;
            margin-bottom: 1.5rem;
            padding: 1rem clamp(0.9rem, 2.5vw, 1.5rem);
            border: 1px solid rgba(125, 211, 252, 0.2);
            border-radius: 14px;
            background: rgba(3, 11, 24, 0.96);
            box-shadow: 0 8px 24px var(--ami-shadow);
        }

        .ami-site-header a.ami-brand {
            flex: 1 1 14rem;
            color: var(--ami-text);
            font-size: clamp(1rem, 2vw, 1.2rem);
            font-weight: 800;
            line-height: 1.35;
            text-decoration: none;
            overflow-wrap: anywhere;
        }

        .ami-navigation,
        .footer-links {
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            gap: 0.45rem 1rem;
        }

        .ami-navigation a,
        .footer-links a {
            color: #dbeafe;
            font-size: 0.875rem;
            font-weight: 650;
            line-height: 1.5;
            text-decoration: none;
            overflow-wrap: anywhere;
        }

        .ami-navigation a:hover,
        .footer-links a:hover {
            color: #7dd3fc;
            text-decoration: underline;
            text-underline-offset: 0.2em;
        }

        .st-key-primary-hero {
            width: 100%;
            min-width: 0;
            min-height: 620px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            padding: clamp(1rem, 3vw, 2rem);
            border: 1px solid rgba(125, 211, 252, 0.28);
            border-radius: 24px;
            background-color: #071426;
            background-image: __HERO_BACKGROUND__;
            background-position: center;
            background-repeat: no-repeat;
            background-size: cover;
            box-shadow: 0 24px 60px rgba(0, 0, 0, 0.42);
            overflow-wrap: anywhere;
        }

        .st-key-primary-hero [data-testid="stHorizontalBlock"] {
            align-items: center;
        }

        .primary-hero-copy {
            min-width: 0;
            padding: clamp(0.25rem, 1vw, 0.8rem);
        }

        .ami-eyebrow {
            margin: 0 0 0.75rem;
            color: #7dd3fc;
            font-size: 0.875rem;
            font-weight: 800;
            letter-spacing: 0.1em;
            line-height: 1.45;
            text-transform: uppercase;
        }

        .primary-hero-copy h1 {
            max-width: 18ch;
            margin: 0;
            color: #ffffff;
            font-size: clamp(2.5rem, 6vw, 4.8rem);
            letter-spacing: -0.045em;
            line-height: 1.05;
            overflow-wrap: anywhere;
            text-shadow: 0 3px 18px rgba(0, 0, 0, 0.65);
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
            background: rgba(7, 20, 38, 0.72);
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

        .hero-actions a.ami-button {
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
            font-weight: 750;
            line-height: 1.35;
            text-align: center;
            text-decoration: none;
            overflow-wrap: anywhere;
        }

        .hero-actions a.ami-button:hover {
            border-color: var(--ami-primary-hover);
            background: var(--ami-primary-hover);
            color: var(--ami-text);
        }

        .hero-actions a.ami-button-secondary {
            border-color: rgba(219, 234, 254, 0.58);
            background: rgba(3, 11, 24, 0.45);
        }

        .hero-actions a.ami-button-secondary:hover {
            border-color: var(--ami-cyan);
            background: rgba(34, 211, 238, 0.12);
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
            min-width: 0;
            height: 100%;
            padding: clamp(0.85rem, 2vw, 1.2rem);
            border-color: var(--ami-border);
            border-radius: 20px;
            background: rgba(8, 22, 45, 0.94);
            box-shadow: 0 16px 38px var(--ami-shadow);
            overflow-wrap: anywhere;
        }

        .st-key-latest-research-panel img,
        .st-key-full-feature-agriculture img,
        .st-key-full-feature-healthcare img,
        .st-key-publication-card-agriculture img,
        .st-key-publication-card-healthcare img,
        .st-key-publication-card-cyber-physical-systems img,
        .st-key-publication-card-verifiability img,
        .st-key-leadership-portrait img {
            display: block;
            width: 100%;
            max-width: 100%;
            height: auto;
            object-fit: contain;
        }

        .st-key-latest-research-panel img,
        .st-key-full-feature-agriculture img,
        .st-key-full-feature-healthcare img,
        .st-key-publication-card-agriculture img,
        .st-key-publication-card-healthcare img,
        .st-key-publication-card-cyber-physical-systems img,
        .st-key-publication-card-verifiability img {
            border: 1px solid var(--ami-border);
            border-radius: 14px;
            background: var(--ami-background);
        }

        .st-key-latest-research-panel {
            border-color: rgba(125, 211, 252, 0.32);
            background: rgba(2, 12, 27, 0.96);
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

        .section-heading {
            margin: 3.2rem 0 1.1rem;
        }

        .ami-section-title {
            margin: 0.2rem 0 0.65rem;
            color: var(--ami-text);
            font-size: clamp(1.8rem, 4vw, 2.8rem);
            line-height: 1.15;
            overflow-wrap: anywhere;
        }

        .section-intro {
            max-width: 68ch;
            margin: 0;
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

        .publication-card-copy {
            min-width: 0;
            padding: 0.9rem 0.15rem 0.4rem;
        }

        .publication-meta {
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            gap: 0.55rem 0.8rem;
            color: #d5e2f5;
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
            font-weight: 750;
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

        .st-key-read-article-agriculture a,
        .st-key-read-article-healthcare a,
        .st-key-read-article-cyber-physical-systems a,
        .st-key-read-article-verifiability a,
        .st-key-open-research-agriculture a,
        .st-key-open-research-healthcare a,
        .st-key-latest-research-link a,
        .st-key-complete-publication-link a {
            width: 100%;
            min-height: 2.8rem;
            border: 1px solid var(--ami-primary);
            border-radius: 10px;
            background: var(--ami-primary);
            color: #ffffff;
            font-size: 0.95rem;
            font-weight: 750;
            white-space: normal;
        }

        .st-key-single-publication-result .st-key-publication-card-agriculture,
        .st-key-single-publication-result .st-key-publication-card-healthcare,
        .st-key-single-publication-result .st-key-publication-card-cyber-physical-systems,
        .st-key-single-publication-result .st-key-publication-card-verifiability {
            max-width: 720px;
            margin-inline: auto;
        }

        .st-key-read-article-agriculture a:hover,
        .st-key-read-article-healthcare a:hover,
        .st-key-read-article-cyber-physical-systems a:hover,
        .st-key-read-article-verifiability a:hover,
        .st-key-open-research-agriculture a:hover,
        .st-key-open-research-healthcare a:hover,
        .st-key-latest-research-link a:hover,
        .st-key-complete-publication-link a:hover {
            border-color: var(--ami-primary-hover);
            background: var(--ami-primary-hover);
            color: #ffffff;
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
            color: #7dd3fc;
            font-weight: 750;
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
            font-size: clamp(1.8rem, 4vw, 2.8rem);
        }

        .about-copy p:last-child {
            max-width: 75ch;
            margin-bottom: 0;
        }

        .st-key-collaboration-section {
            margin-top: 3rem;
            padding: clamp(1.25rem, 4vw, 2.5rem);
            border: 1px solid var(--ami-border);
            border-radius: 22px;
            background:
                radial-gradient(circle at 90% 15%, rgba(34, 211, 238, 0.12), transparent 34%),
                var(--ami-surface);
            box-shadow: 0 16px 40px var(--ami-shadow);
        }

        .collaboration-intro h2 {
            max-width: 25ch;
            margin: 0;
            color: var(--ami-text);
            font-size: clamp(1.8rem, 4.6vw, 3.2rem);
            line-height: 1.12;
            overflow-wrap: anywhere;
            text-wrap: balance;
        }

        .collaboration-intro > p:last-child {
            max-width: 72ch;
            margin: 1rem 0 0;
        }

        .st-key-leadership-profile {
            padding: clamp(0.85rem, 2vw, 1.4rem);
        }

        .leadership-copy {
            padding: clamp(0.25rem, 2vw, 1rem);
        }

        .leadership-copy h2 {
            font-size: clamp(1.8rem, 4vw, 2.8rem);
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
            font-weight: 750;
        }

        .leadership-copy .profile-organisation {
            margin: 0 0 1rem;
            color: #7dd3fc;
            font-weight: 700;
        }

        .st-key-leadership-portrait img {
            border: 1px solid var(--ami-border);
            border-radius: 16px;
            background: #06152c;
        }

        .st-key-leadership-portrait [data-testid="stCaptionContainer"] {
            color: var(--ami-muted);
            font-size: 0.875rem;
        }

        .st-key-strategic-partnership-cta {
            margin-top: 3rem;
            padding: clamp(1.2rem, 4vw, 2.5rem);
            border: 1px solid rgba(34, 211, 238, 0.42);
            border-radius: 22px;
            background:
                radial-gradient(circle at 95% 0%, rgba(34, 211, 238, 0.24), transparent 38%),
                linear-gradient(120deg, #1d4ed8, #10233d 78%);
            box-shadow: 0 20px 52px rgba(0, 0, 0, 0.34);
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
            color: #e0f2fe;
            font-size: 1rem;
            font-weight: 650;
            line-height: 1.6;
        }

        .st-key-partnership-contact-link a {
            min-height: 3.1rem;
            border-color: #22d3ee;
            background: #22d3ee;
            color: #071426;
            font-size: 1rem;
            font-weight: 800;
            white-space: normal;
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
            font-weight: 800;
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
            outline: 3px solid #7dd3fc;
            outline-offset: 3px;
        }

        @media (max-width: 759px) {
            .st-key-primary-hero {
                min-height: auto;
                padding: 16px;
                background-position: center;
            }

            .st-key-primary-hero [data-testid="stHorizontalBlock"],
            .st-key-leadership-layout [data-testid="stHorizontalBlock"],
            .st-key-strategic-partnership-cta [data-testid="stHorizontalBlock"] {
                flex-direction: column;
                gap: 1.5rem;
            }

            .st-key-primary-hero [data-testid="stColumn"],
            .st-key-leadership-layout [data-testid="stColumn"],
            .st-key-strategic-partnership-cta [data-testid="stColumn"] {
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
                gap: 0.4rem 0.8rem;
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

        @media (prefers-reduced-motion: reduce) {
            *,
            *::before,
            *::after {
                scroll-behavior: auto !important;
                transition-duration: 0.01ms !important;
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
                <a href="{escape_html(MAIN_SITE_URL)}">Full publication</a>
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
                        <p class="ami-eyebrow">Marketing, technology and industry</p>
                        <h1>Research for the next generation of digital industry.</h1>
                        <p class="hero-description">
                            Explore accessible, research-oriented articles connecting
                            marketing, artificial intelligence, quantum computing,
                            healthcare, VLSI, embedded systems and humanoid robotics.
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
                latest_agriculture["image"],
                "Quantum agriculture artwork showing precision farming and sustainable food systems",
                fallback_path=latest_agriculture["fallback_image"],
            )
            st.markdown(
                dedent(
                    """
                    <aside class="latest-research-copy" aria-labelledby="latest-research-title">
                        <p class="ami-eyebrow">Latest article</p>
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
            <p class="ami-eyebrow">Information center</p>
            <h2 class="ami-section-title">Latest articles</h2>
            <p class="section-intro">
                Search the complete collection of published research, technology
                and marketing articles.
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
    if len(matching_publications) == 1:
        with st.container(key="single-publication-result"):
            render_publication_card(matching_publications[0])
    else:
        with st.grid("auto", min_column_width=348, gap="small"):
            for publication in matching_publications:
                render_publication_card(publication)
else:
    st.info("No publications matched your search.")

st.markdown(
    dedent(
        f"""
        <section class="ami-publication-notice">
            Browse the complete collection of research and publications on
            <a href="{escape_html(MAIN_SITE_URL)}">the GitHub Pages publication</a>.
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

with st.container(key="collaboration-section"):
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

with st.container(key="leadership-layout"):
    portrait_column, leadership_copy_column = st.columns(
        [0.85, 1.15],
        gap="large",
        vertical_alignment="center",
        wrap=True,
    )
    with portrait_column:
        with st.container(border=True, key="leadership-portrait"):
            render_image(
                IMAGE_DIRECTORY / "tarun-sai-profile.jpeg",
                "Portrait of Sakhamuri Tarun Sai in a technology and innovation setting",
                caption="Research and innovation leadership profile",
            )
    with leadership_copy_column:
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
    cta_copy_column, cta_action_column = st.columns(
        [1.5, 1],
        gap="large",
        vertical_alignment="center",
        wrap=True,
    )
    with cta_copy_column:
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
    with cta_action_column:
        with st.container(key="partnership-contact-link"):
            st.link_button(
                "Start a Quantum Conversation",
                PARTNERSHIP_URL,
                key="partnership-email-link",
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
    f'<a href="{escape_html(publication["url"])}">{escape_html(publication["title"])}</a>'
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
                <a href="{escape_html(MAIN_SITE_URL)}">Complete publication</a>
            </nav>
            <p class="footer-copyright">
                © {current_year} Advanced Marketing Integration. All rights reserved.
            </p>
        </footer>
        """
    ),
    unsafe_allow_html=True,
)
