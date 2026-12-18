import time
import streamlit as st
from google import genai
from PIL import Image

st.set_page_config(
    page_title="CodeRoast & Fixer",
    page_icon="🛠️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    @import url('https://googleapis.com');

    @property --angle {
        syntax: '<angle>';
        initial-value: 0deg;
        inherits: false;
    }

    @keyframes panBackground {
        0% { background-position: 0px 0px, 0% 50%; }
        50% { background-position: 160px 110px, 100% 50%; }
        100% { background-position: 320px 220px, 0% 50%; }
    }
    @keyframes scanSweep {
        0% { transform: translateX(-100%); }
        100% { transform: translateX(260%); }
    }
    @keyframes pulseDot {
        0%, 100% { transform: scale(0.85); opacity: 0.45; }
        50% { transform: scale(1.25); opacity: 1; }
    }
    @keyframes spinBorder { to { --angle: 360deg; } }
    @keyframes driftA {
        0%, 100% { transform: translate(0, 0) scale(1); }
        33% { transform: translate(14vw, 10vh) scale(1.25); }
        66% { transform: translate(-8vw, 18vh) scale(0.9); }
    }
    @keyframes driftB {
        0%, 100% { transform: translate(0, 0) scale(1.1); }
        40% { transform: translate(-16vw, -12vh) scale(0.85); }
        75% { transform: translate(8vw, -20vh) scale(1.3); }
    }
    @keyframes driftC {
        0%, 100% { transform: translate(0, 0) scale(1); }
        50% { transform: translate(-12vw, 14vh) scale(1.35); }
    }
    @keyframes floatUp {
        0% { transform: translateY(0) rotate(0deg); opacity: 0; }
        10% { opacity: 0.5; }
        90% { opacity: 0.5; }
        100% { transform: translateY(-115vh) rotate(25deg); opacity: 0; }
    }
    @keyframes gridRun {
        from { background-position: 0 0, 0 0; }
        to { background-position: 0 56px, 0 0; }
    }
    @keyframes riseIn {
        from { opacity: 0; transform: translateY(26px) scale(0.985); filter: blur(6px); }
        to { opacity: 1; transform: translateY(0) scale(1); filter: blur(0); }
    }
    @keyframes slideLeft {
        from { opacity: 0; transform: translateX(-60px); filter: blur(8px); }
        to { opacity: 1; transform: translateX(0); filter: blur(0); }
    }
    @keyframes slideRight {
        from { opacity: 0; transform: translateX(60px); filter: blur(8px); }
        to { opacity: 1; transform: translateX(0); filter: blur(0); }
    }
    @keyframes revealResult {
        0% { opacity: 0; transform: translateY(34px) scale(0.96); filter: blur(10px); }
        60% { opacity: 1; transform: translateY(-4px) scale(1.005); filter: blur(0); }
        100% { opacity: 1; transform: translateY(0) scale(1); filter: blur(0); }
    }
    @keyframes shimmerText {
        0% { background-position: 0% 50%; }
        100% { background-position: 300% 50%; }
    }
    @keyframes gradientFlow {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    @keyframes glowPulse {
        0%, 100% { box-shadow: 0 8px 22px rgba(79, 70, 229, 0.40), 0 0 0 0 rgba(99, 102, 241, 0.5); }
        50% { box-shadow: 0 12px 34px rgba(236, 72, 153, 0.45), 0 0 0 12px rgba(99, 102, 241, 0); }
    }
    @keyframes buttonShine {
        0% { left: -70%; }
        55%, 100% { left: 140%; }
    }
    @keyframes wrenchWobble {
        0%, 100% { transform: rotate(0deg) translateY(0); }
        20% { transform: rotate(-16deg) translateY(-2px); }
        40% { transform: rotate(14deg) translateY(0); }
        60% { transform: rotate(-8deg) translateY(-1px); }
        80% { transform: rotate(5deg) translateY(0); }
    }
    @keyframes caretBlink {
        0%, 49% { opacity: 1; }
        50%, 100% { opacity: 0; }
    }
    @keyframes scanLine {
        0% { top: -12%; }
        100% { top: 112%; }
    }
    @keyframes stageGlow {
        0%, 100% { box-shadow: 0 12px 28px rgba(79, 70, 229, 0.25), 0 0 0 0 rgba(56, 189, 248, 0); }
        50% { box-shadow: 0 18px 44px rgba(99, 102, 241, 0.55), 0 0 38px 2px rgba(56, 189, 248, 0.30); }
    }
    @keyframes typeLine {
        from { max-width: 0; }
        to { max-width: 44ch; }
    }
    @keyframes chipFloat {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-5px); }
    }
    @keyframes glitchA {
        0% { clip-path: inset(10% 0 80% 0); transform: translate(-4px, 0); }
        25% { clip-path: inset(55% 0 20% 0); transform: translate(4px, 0); }
        50% { clip-path: inset(30% 0 50% 0); transform: translate(-3px, 0); }
        75% { clip-path: inset(75% 0 5% 0); transform: translate(3px, 0); }
        100% { clip-path: inset(15% 0 70% 0); transform: translate(-2px, 0); }
    }
    @keyframes glitchB {
        0% { clip-path: inset(60% 0 10% 0); transform: translate(4px, 0); }
        25% { clip-path: inset(5% 0 85% 0); transform: translate(-4px, 0); }
        50% { clip-path: inset(45% 0 35% 0); transform: translate(3px, 0); }
        75% { clip-path: inset(20% 0 65% 0); transform: translate(-3px, 0); }
        100% { clip-path: inset(70% 0 10% 0); transform: translate(2px, 0); }
    }
    @keyframes dotBlink {
        0%, 100% { opacity: 1; box-shadow: 0 0 10px currentColor; }
        50% { opacity: 0.35; box-shadow: 0 0 2px currentColor; }
    }

    /* Hide Streamlit's top header bar (GitHub icon, fork, menu, toolbar) */
    header[data-testid="stHeader"],
    [data-testid="stToolbar"],
    [data-testid="stDecoration"],
    #MainMenu,
    footer {
        display: none !important;
        visibility: hidden !important;
        height: 0 !important;
    }

    /* ---------- Full-viewport dark base + animated code-editor & circuit background ---------- */
    html,
    body,
    #root,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    section.main,
    .stApp {
        width: 100% !important;
        min-width: 100vw !important;
        min-height: 100vh !important;
        margin: 0 !important;
        overflow-x: hidden !important;
    }

    .stApp {
        color: #E2E8F0;
        background-color: #060A18;
        background-image:
            url("data:image/svg+xml,%3Csvg xmlns='http://w3.org' width='320' height='220' viewBox='0 0 320 220'%3E%3Cg fill='none' stroke='%234F46E5' stroke-opacity='0.14' stroke-width='1.2'%3E%3Cpath d='M0 55H320M0 110H320M0 165H320M80 0V220M160 0V220M240 0V220'/%3E%3Crect x='18' y='16' width='120' height='74' rx='8' fill='%23FFFFFF' fill-opacity='0.45'/%3E%3Ccircle cx='30' cy='28' r='3' fill='%23EF4444'/%3E%3Ccircle cx='40' cy='28' r='3' fill='%23F59E0B'/%3E%3Ccircle cx='50' cy='28' r='3' fill='%2310B981'/%3E%3C/g%3E%3Cg fill='%23312E81' fill-opacity='0.28' font-family='monospace' font-size='13' font-weight='600'%3E%3Ctext x='28' y='54'%3Edef fix(bug):%3C/text%3E%3Ctext x='28' y='74'%3E  return ok%3C/text%3E%3Ctext x='176' y='44'%3ESELECT * FROM%3C/text%3E%3Ctext x='176' y='64'%3Elogs WHERE err%3C/text%3E%3Ctext x='26' y='142'%3E%7B status: 200 %7D%3C/text%3E%3Ctext x='174' y='152'%3Eint main() %7B%7D%3C/text%3E%3Ctext x='92' y='198'%3E&lt;/&gt; debug()%3C/text%3E%3C/g%3E%3C/svg%3E"),
            linear-gradient(135deg, rgba(10, 14, 38, 0.92), rgba(6, 10, 24, 0.96), rgba(18, 12, 48, 0.92));
        background-size: 320px 220px, 220% 220%;
        background-repeat: repeat, no-repeat;
        animation: panBackground 20s linear infinite;
    }

    .stApp p, .stApp li, .stApp span, .stApp label,
    [data-testid="stWidgetLabel"] p,
    [data-testid="stMarkdownContainer"] {
        color: #E2E8F0;
    }
    [data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p { color: #7C86B2 !important; }
    .stApp h1, .stApp h2, .stApp h3, .stApp h4 { color: #F8FAFC; }
    .stApp a { color: #38BDF8; }
    .stApp code { color: #F472B6; background: rgba(99, 102, 241, 0.16); border-radius: 6px; }

    /* ---------- Background layer: aurora, floating glyphs, synthwave floor ---------- */
    .bg-layer {
        position: fixed;
        inset: 0;
        width: 100vw;
        height: 100vh;
        pointer-events: none;
        z-index: 0;
        overflow: hidden;
    }
    .orb {
        position: absolute;
        border-radius: 50%;
        filter: blur(80px);
        opacity: 0.50;
        will-change: transform;
    }
    .orb.o1 { width: 46vw; height: 46vw; left: -12vw; top: -14vh;
        background: radial-gradient(circle, #6366F1, rgba(99, 102, 241, 0) 68%);
        animation: driftA 24s ease-in-out infinite; }
    .orb.o2 { width: 40vw; height: 40vw; right: -10vw; top: 8vh;
        background: radial-gradient(circle, #DB2777, rgba(219, 39, 119, 0) 68%);
        animation: driftB 28s ease-in-out infinite; }
    .orb.o3 { width: 44vw; height: 44vw; left: 22vw; bottom: -24vh;
        background: radial-gradient(circle, #0EA5E9, rgba(14, 165, 233, 0) 68%);
        animation: driftC 32s ease-in-out infinite; }

    .grid-floor {
        position: absolute;
        left: -25%;
        right: -25%;
        bottom: -8vh;
        height: 52vh;
        transform: perspective(520px) rotateX(64deg);
        transform-origin: center bottom;
        background-image:
            linear-gradient(rgba(99, 102, 241, 0.55) 1px, transparent 1px),
            linear-gradient(90deg, rgba(99, 102, 241, 0.55) 1px, transparent 1px);
        background-size: 56px 56px, 56px 56px;
        animation: gridRun 2.2s linear infinite;
        -webkit-mask-image: linear-gradient(to top, #000 10%, transparent 88%);
        mask-image: linear-gradient(to top, #000 10%, transparent 88%);
        opacity: 0.55;
    }

    .glyph {
        position: absolute;
        bottom: -8vh;
        font-family: 'Space Mono', Consolas, monospace;
        font-weight: 700;
        color: #818CF8;
        opacity: 0;
        animation: floatUp linear infinite;
        text-shadow: 0 0 14px rgba(99, 102, 241, 0.7);
    }
    .glyph.g1 { left: 6%;  font-size: 1.6rem; animation-duration: 19s; animation-delay: 0s; }
    .glyph.g2 { left: 17%; font-size: 1.1rem; animation-duration: 25s; animation-delay: 4s; color: #F472B6; }
    .glyph.g3 { left: 29%; font-size: 2.1rem; animation-duration: 22s; animation-delay: 9s; }
    .glyph.g4 { left: 42%; font-size: 1.2rem; animation-duration: 27s; animation-delay: 2s; color: #38BDF8; }
    .glyph.g5 { left: 55%; font-size: 1.8rem; animation-duration: 20s; animation-delay: 7s; color: #F472B6; }
    .glyph.g6 { left: 67%; font-size: 1.3rem; animation-duration: 24s; animation-delay: 12s; }
    .glyph.g7 { left: 79%; font-size: 2rem;   animation-duration: 21s; animation-delay: 5s; color: #38BDF8; }
    .glyph.g8 { left: 90%; font-size: 1.4rem; animation-duration: 26s; animation-delay: 10s; }

    /* ---------- Page container: edge-to-edge full width ---------- */
    .block-container,
    [data-testid="stMainBlockContainer"] {
        position: relative;
        z-index: 1;
        width: 100% !important;
        max-width: 100% !important;
        background: transparent;
        border: none;
        box-shadow: none;
        padding: 1.4rem 2.2rem 2rem 2.2rem !important;
        margin-top: 0.4rem;
        animation: riseIn 0.9s cubic-bezier(0.2, 0.8, 0.2, 1) both;
    }

    /* ---------- Hero ---------- */
    .hero {
        position: relative;
        padding: 0.4rem 0 0.2rem 0;
        animation: slideLeft 0.9s cubic-bezier(0.2, 0.8, 0.2, 1) both;
    }
    .brand-logo {
        font-family: 'Space Mono', Consolas, monospace;
        font-size: 0.95rem;
        font-weight: 700;
        letter-spacing: 0.02em;
        color: #A5B4FC;
        margin: 0 0 0.5rem 0;
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.35rem 0.85rem;
        border-radius: 999px;
        border: 1px solid rgba(129, 140, 248, 0.45);
        background: rgba(30, 27, 75, 0.55);
        backdrop-filter: blur(8px);
        transition: transform 0.18s ease, color 0.18s ease, box-shadow 0.25s ease;
        cursor: default;
    }
    .brand-logo:hover {
        transform: translateY(-2px);
        color: #FFFFFF;
        box-shadow: 0 0 26px rgba(99, 102, 241, 0.65);
    }
    .brand-logo .wrench {
        display: inline-block;
        transform-origin: 70% 70%;
        animation: wrenchWobble 3.6s ease-in-out infinite;
    }
    .brand-logo::after {
        content: "";
        display: inline-block;
        width: 0.5em;
        height: 1em;
        background: #38BDF8;
        border-radius: 2px;
        animation: caretBlink 1s steps(1) infinite;
    }

    .hero-title {
        position: relative;
        display: inline-block;
        font-family: 'Space Mono', Consolas, monospace;
        font-size: clamp(2.3rem, 6vw, 4.4rem);
        font-weight: 700;
        line-height: 1.02;
        letter-spacing: -0.045em;
        margin: 0.1rem 0 0.4rem 0;
        background: linear-gradient(90deg, #F8FAFC 0%, #818CF8 22%, #F472B6 45%, #38BDF8 70%, #F8FAFC 100%);
        background-size: 300% 100%;
        -webkit-background-clip: text;
        background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: shimmerText 7s linear infinite;
        cursor: default;
    }
    .hero-title::before,
    .hero-title::after {
        content: attr(data-text);
        position: absolute;
        inset: 0;
        opacity: 0;
        -webkit-text-fill-color: initial;
        background: none;
        pointer-events: none;
    }
    .hero-title::before { color: #38BDF8; }
    .hero-title::after { color: #F472B6; }
    .hero-title:hover::before { opacity: 0.9; animation: glitchA 0.45s steps(2) infinite; }
    .hero-title:hover::after { opacity: 0.9; animation: glitchB 0.45s steps(2) infinite; }

    .brand-tag {
        font-size: 1.05rem;
        color: #94A3B8;
        margin: 0 0 0.9rem 0.1rem;
        max-width: 44rem;
    }

    .chips { display: flex; flex-wrap: wrap; gap: 0.6rem; margin: 0.2rem 0 0.4rem 0; }
    .chip {
        font-size: 0.84rem;
        font-weight: 600;
        color: #C7D2FE;
        padding: 0.4rem 0.85rem;
        border-radius: 999px;
        border: 1px solid rgba(129, 140, 248, 0.35);
        background: rgba(49, 46, 129, 0.35);
        backdrop-filter: blur(8px);
        animation: chipFloat 4.5s ease-in-out infinite;
        transition: border-color 0.2s ease, box-shadow 0.2s ease, color 0.2s ease;
    }
    .chip:nth-child(2) { animation-delay: 0.6s; }
    .chip:nth-child(3) { animation-delay: 1.2s; }
    .chip:nth-child(4) { animation-delay: 1.8s; }
    .chip:hover { border-color: #38BDF8; color: #FFFFFF; box-shadow: 0 0 22px rgba(56, 189, 248, 0.45); }

    /* ---------- Section labels ---------- */
    .pick-label {
        font-family: 'Space Mono', Consolas, monospace;
        font-size: 0.9rem;
        color: #7C86B2;
        margin: 0.9rem 0 0.2rem 0.1rem;
    }

    /* ---------- Panels (the two bordered containers) ---------- */
    [data-testid="stVerticalBlockBorderWrapper"] {
        position: relative;
        border: 2px solid transparent !important;
        border-radius: 20px !important;
        background:
            linear-gradient(rgba(9, 13, 34, 0.86), rgba(9, 13, 34, 0.86)) padding-box,
            conic-gradient(from var(--angle), #6366F1, #38BDF8, #EC4899, #F59E0B, #6366F1) border-box;
        backdrop-filter: blur(14px) saturate(140%);
        box-shadow: 0 18px 50px rgba(2, 6, 23, 0.65), 0 0 60px rgba(79, 70, 229, 0.18);
        animation: spinBorder 8s linear infinite, riseIn 0.9s cubic-bezier(0.2, 0.8, 0.2, 1) both;
        transition: box-shadow 0.35s ease, transform 0.35s ease;
    }
    [data-testid="stVerticalBlockBorderWrapper"]:hover {
        box-shadow: 0 22px 60px rgba(2, 6, 23, 0.7), 0 0 80px rgba(99, 102, 241, 0.32);
    }
    [data-testid="stColumn"]:nth-child(1) [data-testid="stVerticalBlockBorderWrapper"] {
        animation: spinBorder 8s linear infinite, slideLeft 0.95s cubic-bezier(0.2, 0.8, 0.2, 1) 0.2s both;
    }
    [data-testid="stColumn"]:nth-child(2) [data-testid="stVerticalBlockBorderWrapper"] {
        animation: spinBorder 8s linear infinite, slideRight 0.95s cubic-bezier(0.2, 0.8, 0.2, 1) 0.35s both;
    }

    .titlebar {
        display: flex;
        align-items: center;
        gap: 0.45rem;
        margin: -0.2rem 0 0.6rem 0;
        padding-bottom: 0.55rem;
        border-bottom: 1px solid rgba(99, 102, 241, 0.25);
        font-family: 'Space Mono', Consolas, monospace;
        font-size: 0.82rem;
        color: #7C86B2;
    }
    .titlebar .dot { width: 11px; height: 11px; border-radius: 50%; display: inline-block; }
    .titlebar .d1 { background: #EF4444; color: #EF4444; animation: dotBlink 3s ease-in-out infinite; }
    .titlebar .d2 { background: #F59E0B; color: #F59E0B; animation: dotBlink 3s ease-in-out 0.5s infinite; }
    .titlebar .d3 { background: #10B981; color: #10B981; animation: dotBlink 3s ease-in-out 1s infinite; }
    .titlebar .fname { margin-left: 0.6rem; }
    .titlebar .live { margin-left: auto; color: #10B981; }

    /* ---------- Empty-state console ---------- */
    .console { font-family: 'Space Mono', Consolas, monospace; font-size: 0.9rem; padding: 0.4rem 0.2rem 1rem 0.2rem; }
    .console .ln {
        display: block;
        white-space: nowrap;
        overflow: hidden;
        max-width: 0;
        color: #A5B4FC;
        margin: 0.35rem 0;
        animation: typeLine 1.6s steps(44) forwards;
    }
    .console .ln.l2 { animation-delay: 1.7s; color: #38BDF8; }
    .console .ln.l3 { animation-delay: 3.4s; color: #F472B6; }
    .console .ln.l4 { animation-delay: 5.1s; color: #10B981; }
    .console .cursor {
        display: inline-block; width: 0.6em; height: 1.05em; background: #38BDF8;
        vertical-align: text-bottom; animation: caretBlink 1s steps(1) infinite;
    }

    /* ---------- Analyze stage ---------- */
    .analyze-stage {
        position: relative;
        overflow: hidden;
        background: #0F172A;
        color: #F8FAFC;
        border: 1px solid #4F46E5;
        border-radius: 14px;
        padding: 1.35rem 1.5rem;
        margin: 0.9rem 0;
        text-align: center;
        box-shadow: 0 12px 28px rgba(79, 70, 229, 0.25);
        animation: riseIn 0.5s ease both, stageGlow 2.4s ease-in-out infinite;
    }
    .analyze-stage::before {
        content: "";
        position: absolute;
        inset: 0;
        background-image:
            linear-gradient(rgba(99, 102, 241, 0.10) 1px, transparent 1px),
            linear-gradient(90deg, rgba(99, 102, 241, 0.10) 1px, transparent 1px);
        background-size: 22px 22px;
        pointer-events: none;
    }
    .analyze-stage::after {
        content: "";
        position: absolute;
        left: 0;
        right: 0;
        height: 34px;
        background: linear-gradient(180deg, rgba(56, 189, 248, 0), rgba(56, 189, 248, 0.22), rgba(56, 189, 248, 0));
        animation: scanLine 2.1s linear infinite;
        pointer-events: none;
    }
    .analyze-stage > * { position: relative; z-index: 1; }
    .analyze-dots { display: inline-flex; gap: 0.5rem; margin-bottom: 0.65rem; }
    .analyze-dots span {
        width: 10px; height: 10px; border-radius: 50%;
        background: #38BDF8;
        animation: pulseDot 1.1s ease-in-out infinite;
    }
    .analyze-dots span:nth-child(2) { background: #818CF8; animation-delay: 0.18s; }
    .analyze-dots span:nth-child(3) { background: #F472B6; animation-delay: 0.36s; }
    .analyze-track {
        width: 100%; height: 7px; background: #1E293B;
        border-radius: 999px; overflow: hidden; margin-top: 0.75rem;
    }
    .analyze-bar {
        width: 38%; height: 100%; border-radius: 999px;
        background: linear-gradient(90deg, #38BDF8, #6366F1, #EC4899);
        box-shadow: 0 0 14px rgba(99, 102, 241, 0.8);
        animation: scanSweep 1.25s ease-in-out infinite;
    }

    /* ---------- Buttons ---------- */
    button {
        transition: transform 0.18s ease, box-shadow 0.18s ease, border-color 0.18s ease, background 0.3s ease !important;
    }
    button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 16px rgba(79, 70, 229, 0.30) !important;
    }
    button:active { transform: translateY(0) scale(0.97) !important; }

    button[kind="primary"],
    [data-testid="stBaseButton-primary"] {
        position: relative;
        overflow: hidden;
        border: none !important;
        color: #FFFFFF !important;
        font-weight: 700 !important;
        font-size: 1.05rem !important;
        letter-spacing: 0.02em;
        padding-top: 0.8rem !important;
        padding-bottom: 0.8rem !important;
        background: linear-gradient(120deg, #4F46E5, #7C3AED, #EC4899, #0EA5E9, #4F46E5) !important;
        background-size: 300% 300% !important;
        animation: gradientFlow 6s ease infinite, glowPulse 2.6s ease-in-out infinite;
    }
    button[kind="primary"]::after,
    [data-testid="stBaseButton-primary"]::after {
        content: "";
        position: absolute;
        top: 0; left: -70%;
        width: 45%; height: 100%;
        background: linear-gradient(100deg, transparent, rgba(255, 255, 255, 0.55), transparent);
        transform: skewX(-22deg);
        animation: buttonShine 3.2s ease-in-out infinite;
        pointer-events: none;
    }
    button[kind="primary"]:hover,
    [data-testid="stBaseButton-primary"]:hover {
        transform: translateY(-3px) scale(1.012) !important;
        box-shadow: 0 14px 34px rgba(124, 58, 237, 0.55) !important;
    }
    button[kind="secondary"],
    [data-testid="stBaseButton-secondary"] {
        color: #C7D2FE !important;
        border: 1px solid rgba(129, 140, 248, 0.45) !important;
        background: rgba(30, 27, 75, 0.6) !important;
    }
    button[kind="secondary"]:hover,
    [data-testid="stBaseButton-secondary"]:hover {
        border-color: #38BDF8 !important;
        color: #FFFFFF !important;
        box-shadow: 0 0 22px rgba(56, 189, 248, 0.35) !important;
    }

    /* ---------- Tabs ---------- */
    button[data-baseweb="tab"] {
        color: #94A3B8 !important;
        transition: color 0.18s ease, background-color 0.18s ease !important;
        border-radius: 8px 8px 0 0 !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] { color: #F8FAFC !important; }
    button[data-baseweb="tab"]:hover {
        background-color: rgba(79, 70, 229, 0.18) !important;
        color: #C7D2FE !important;
    }
    [data-baseweb="tab-highlight"] {
        background: linear-gradient(90deg, #4F46E5, #EC4899) !important;
        height: 3px !important;
        border-radius: 3px !important;
        transition: all 0.35s cubic-bezier(0.2, 0.8, 0.2, 1) !important;
    }
    [data-baseweb="tab-border"] { background: rgba(99, 102, 241, 0.22) !important; }
    [data-baseweb="tab-panel"] { animation: riseIn 0.55s cubic-bezier(0.2, 0.8, 0.2, 1) both; }

    /* ---------- Inputs & API Key Popover (dark background + crisp readable text) ---------- */
    .stTextArea textarea {
        font-family: 'Space Mono', Consolas, monospace !important;
        background: linear-gradient(180deg, #0B1026, #14123A) !important;
        color: #E0E7FF !important;
        caret-color: #38BDF8;
        border: 1px solid #312E81 !important;
        border-radius: 12px !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease, transform 0.25s ease !important;
    }
    .stTextArea textarea::placeholder { color: #6366F1; }
    .stTextArea textarea:hover,
    .stTextArea textarea:focus {
        border-color: #6366F1 !important;
        box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.20), 0 0 28px rgba(99, 102, 241, 0.40) !important;
    }
    .stTextArea textarea:focus { transform: translateY(-1px); }

    [data-baseweb="select"] > div,
    [data-baseweb="input"],
    [data-baseweb="input"] > div,
    [data-testid="stTextInputRootElement"],
    [data-testid="stTextInputRootElement"] > div {
        background: #0B1026 !important;
        color: #F8FAFC !important;
        border-color: #4F46E5 !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease, transform 0.2s ease !important;
    }
    [data-testid="stTextInput"] input,
    [data-baseweb="input"] input {
        background-color: #0B1026 !important;
        color: #38BDF8 !important;
        -webkit-text-fill-color: #38BDF8 !important;
        caret-color: #FDE047 !important;
    }
    [data-baseweb="select"] > div:hover {
        border-color: #6366F1 !important;
        box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.18) !important;
        transform: translateY(-1px);
    }
    [data-baseweb="select"] svg, [data-baseweb="input"] svg { fill: #A5B4FC !important; }
    [data-baseweb="popover"],
    [data-baseweb="popover"] > div,
    [data-baseweb="popover"] ul,
    [role="listbox"],
    [data-testid="stPopoverBody"],
    [data-testid="stPopoverBody"] > div {
        background: #0B1026 !important;
        border-color: #4F46E5 !important;
        color: #F8FAFC !important;
    }
    [data-testid="stPopoverBody"] [data-testid="stAlert"],
    [data-testid="stPopoverBody"] [data-testid="stAlert"] > div {
        background: #064E3B !important;
        border: 1px solid #34D399 !important;
    }
    [data-testid="stPopoverBody"] [data-testid="stAlert"] p,
    [data-testid="stPopoverBody"] [data-testid="stAlert"] span {
        color: #ECFDF5 !important;
        -webkit-text-fill-color: #ECFDF5 !important;
    }
    [role="option"] { color: #E2E8F0 !important; transition: background 0.15s ease !important; }
    [role="option"]:hover, [role="option"][aria-selected="true"] { background: rgba(79, 70, 229, 0.35) !important; }

    [data-testid="stFileUploaderDropzone"] {
        border: 2px dashed #4F46E5 !important;
        border-radius: 14px !important;
        background: rgba(30, 27, 75, 0.45) !important;
        transition: transform 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease, background 0.25s ease !important;
    }
    [data-testid="stFileUploaderDropzone"] * { color: #C7D2FE !important; }
    [data-testid="stFileUploaderDropzone"]:hover {
        transform: translateY(-3px) scale(1.01);
        border-color: #38BDF8 !important;
        background: rgba(49, 46, 129, 0.55) !important;
        box-shadow: 0 12px 30px rgba(56, 189, 248, 0.22);
    }

    /* Mode selection buttons: dark fill + crisp cyan/yellow text on both active and unselected */
    [data-testid="stSegmentedControl"] button,
    [data-testid="stButtonGroup"] button {
        background: #0F172A !important;
        background-color: #0F172A !important;
        border: 1px solid #38BDF8 !important;
        transition: transform 0.2s ease, background 0.25s ease, box-shadow 0.25s ease !important;
    }
    [data-testid="stSegmentedControl"] button,
    [data-testid="stSegmentedControl"] button *,
    [data-testid="stButtonGroup"] button,
    [data-testid="stButtonGroup"] button * {
        color: #38BDF8 !important;
        -webkit-text-fill-color: #38BDF8 !important;
        font-weight: 700 !important;
    }
    [data-testid="stSegmentedControl"] button[aria-checked="true"],
    [data-testid="stSegmentedControl"] button[aria-pressed="true"],
    [data-testid="stSegmentedControl"] button[kind="segmented_controlActive"],
    [data-testid="stButtonGroup"] button[aria-checked="true"],
    [data-testid="stButtonGroup"] button[aria-pressed="true"] {
        background: linear-gradient(120deg, #4F46E5, #DB2777) !important;
        border-color: #FDE047 !important;
        box-shadow: 0 8px 22px rgba(124, 58, 237, 0.5) !important;
    }
    [data-testid="stSegmentedControl"] button[aria-checked="true"],
    [data-testid="stSegmentedControl"] button[aria-checked="true"] *,
    [data-testid="stSegmentedControl"] button[aria-pressed="true"],
    [data-testid="stSegmentedControl"] button[aria-pressed="true"] *,
    [data-testid="stSegmentedControl"] button[kind="segmented_controlActive"],
    [data-testid="stSegmentedControl"] button[kind="segmented_controlActive"] *,
    [data-testid="stButtonGroup"] button[aria-checked="true"] *,
    [data-testid="stButtonGroup"] button[aria-pressed="true"] * {
        color: #FDE047 !important;
        -webkit-text-fill-color: #FDE047 !important;
    }

    /* ---------- Results & Fixed Code Block (dark terminal theme + high-contrast syntax colors) ---------- */
    .result-wrap { animation: revealResult 0.95s cubic-bezier(0.2, 0.8, 0.2, 1) both; }
    .result-wrap [data-testid="stCode"],
    .result-wrap [data-testid="stCode"] > div,
    .result-wrap pre,
    [data-testid="stVerticalBlockBorderWrapper"] pre {
        background: #0D1117 !important;
        background-color: #0D1117 !important;
        color: #E6EDF3 !important;
        border-radius: 12px !important;
        border: 1px solid #30363D !important;
        box-shadow: inset 0 0 24px rgba(14, 165, 233, 0.14) !important;
    }
    .result-wrap pre code,
    .result-wrap pre code span,
    [data-testid="stVerticalBlockBorderWrapper"] pre code,
    [data-testid="stVerticalBlockBorderWrapper"] pre code span {
        background: transparent !important;
        color: #E6EDF3 !important;
        -webkit-text-fill-color: #E6EDF3 !important;
    }
    .result-wrap pre code .token.comment,
    .result-wrap pre code .token.prolog,
    .result-wrap pre code .token.doctype,
    .result-wrap pre code .token.cdata,
    [data-testid="stVerticalBlockBorderWrapper"] pre code .token.comment {
        color: #8B949E !important;
        -webkit-text-fill-color: #8B949E !important;
        font-style: italic;
    }
    .result-wrap pre code .token.keyword,
    .result-wrap pre code .token.operator,
    .result-wrap pre code .token.boolean,
    [data-testid="stVerticalBlockBorderWrapper"] pre code .token.keyword {
        color: #FF7B72 !important;
        -webkit-text-fill-color: #FF7B72 !important;
    }
    .result-wrap pre code .token.function,
    .result-wrap pre code .token.class-name,
    [data-testid="stVerticalBlockBorderWrapper"] pre code .token.function {
        color: #D2A8FF !important;
        -webkit-text-fill-color: #D2A8FF !important;
    }
    .result-wrap pre code .token.string,
    .result-wrap pre code .token.char,
    .result-wrap pre code .token.attr-value,
    [data-testid="stVerticalBlockBorderWrapper"] pre code .token.string {
        color: #A5D6FF !important;
        -webkit-text-fill-color: #A5D6FF !important;
    }
    .result-wrap pre code .token.number,
    .result-wrap pre code .token.constant,
    [data-testid="stVerticalBlockBorderWrapper"] pre code .token.number {
        color: #79C0FF !important;
        -webkit-text-fill-color: #79C0FF !important;
    }
    .result-wrap pre code .token.punctuation,
    [data-testid="stVerticalBlockBorderWrapper"] pre code .token.punctuation {
        color: #C9D1D9 !important;
        -webkit-text-fill-color: #C9D1D9 !important;
    }
    [data-testid="stCodeCopyButton"],
    button[title="Copy to clipboard"],
    button[aria-label="Copy to clipboard"] {
        background: linear-gradient(120deg, #06B6D4, #4F46E5) !important;
        color: #060A18 !important;
        border: 1px solid #67E8F9 !important;
        border-radius: 8px !important;
        opacity: 1 !important;
        box-shadow: 0 4px 12px rgba(6, 182, 212, 0.4) !important;
    }
    [data-testid="stCodeCopyButton"] svg,
    button[title="Copy to clipboard"] svg,
    button[aria-label="Copy to clipboard"] svg {
        fill: #060A18 !important;
        stroke: #060A18 !important;
        color: #060A18 !important;
    }
    [data-testid="stCodeCopyButton"]:hover,
    button[title="Copy to clipboard"]:hover,
    button[aria-label="Copy to clipboard"]:hover {
        background: linear-gradient(120deg, #FDE047, #38BDF8) !important;
        border-color: #FDE047 !important;
    }
    [data-testid="stAlert"] {
        border-radius: 12px !important;
        animation: riseIn 0.5s ease both;
    }

    /* ---------- Polish ---------- */
    ::selection { background: #6366F1; color: #FFFFFF; }
    ::-webkit-scrollbar { width: 10px; height: 10px; }
    ::-webkit-scrollbar-track { background: #0B1026; }
    ::-webkit-scrollbar-thumb { background: linear-gradient(180deg, #6366F1, #EC4899); border-radius: 999px; }
    :focus-visible { outline: 2px solid #38BDF8; outline-offset: 2px; }

    @media (max-width: 760px) {
        .block-container,
        [data-testid="stMainBlockContainer"] { padding: 1rem 0.8rem 1.4rem 0.8rem !important; }
        .glyph { display: none; }
        .brand-tag { font-size: 0.95rem; }
    }
    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after {
            animation-duration: 0.001ms !important;
            animation-iteration-count: 1 !important;
            transition-duration: 0.001ms !important;
        }
        .console .ln { max-width: 44ch; }
    }
    </style>
    <div class="bg-layer" aria-hidden="true">
        <div class="orb o1"></div>
        <div class="orb o2"></div>
        <div class="orb o3"></div>
        <div class="grid-floor"></div>
        <span class="glyph g1">{ }</span>
        <span class="glyph g2">;</span>
        <span class="glyph g3">&lt;/&gt;</span>
        <span class="glyph g4">0x1F</span>
        <span class="glyph g5">()</span>
        <span class="glyph g6">=&gt;</span>
        <span class="glyph g7">[ ]</span>
        <span class="glyph g8">#!</span>
    </div>
    """,
    unsafe_allow_html=True,
)

LANGUAGES = {
    "Python": """def calculate_average(numbers):
    total = 0
    for i in range(len(numbers) + 1):
        total += numbers[i]
    return total / len(numbers)

print(calculate_average([]))""",
    "Java": """public class Main {
    public static void main(String[] args) {
        String name = null;
        if (name == "admin") {
            System.out.println(name.length());
        }
    }
}""",
    "C": """#include <stdio.h>

int main() {
    int nums[3] = {10, 20, 30};
    for (int i = 0; i <= 3; i++) {
        printf("%d\\n", nums[i]);
    }
    return 0;
}""",
    "C++": """#include <iostream>
using namespace std;

int main() {
    int arr[4] = {10, 20, 30, 40};
    for (int i = 0; i < 4; i++) {
        arr[i] = arr[i + 1];
    }
    arr[3] = 10;
    for (int i = 0; i < 4; i++) cout << arr[i] << " ";
}""",
    "MySQL": """SELECT department, COUNT(*)
FROM employees
WHERE COUNT(*) > 5
GROUP department;""",
    "PostgreSQL": """SELECT u.name, o.total
FROM users u
JOIN orders o ON u.id = o.user_id
WHERE o.status = "paid"
LIMIT 10 OFFSET -2;""",
    "JavaScript": """async function getUser(id) {
    const res = fetch("https://example.com" + id);
    const data = res.json();
    return data.name.toUpperCase();
}
console.log(getUser(1));""",
    "Other": """// Paste any language (Go, Rust, PHP, TypeScript, Bash, etc.)""",
}

TONE_OPTIONS = [
    "😊 Polite Mentor",
    "🧐 Senior Dev",
    "🤬 Gordon Ramsay",
]

if "selected_lang" not in st.session_state:
    st.session_state.selected_lang = "Python"
if "code_box" not in st.session_state:
    st.session_state.code_box = LANGUAGES["Python"]

try:
    default_key = st.secrets.get("GEMINI_API_KEY", "")
except Exception:
    default_key = ""

# ---------------- Hero ----------------
hero_left, hero_right = st.columns([5, 1], vertical_alignment="top")

with hero_left:
    st.markdown(
        """
        <div class="hero">
            <div class="brand-logo"><span class="wrench">🛠️</span> debug.mode = ON</div>
            <div class="hero-title" data-text="CodeRoast &amp; Fixer">CodeRoast &amp; Fixer</div>
            <div class="brand-tag">Paste your bug. Get roasted. Walk away with working code.</div>
            <div class="chips">
                <span class="chip">8 languages</span>
                <span class="chip">3 reviewer personalities</span>
                <span class="chip">Screenshot errors too</span>
                <span class="chip">Full fixed code</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with hero_right:
    with st.popover("🔑 API Key", use_container_width=True):
        user_key = st.text_input(
            "Custom Gemini API key",
            type="password",
            help="Optional. Leave empty to use the built-in demo key.",
        )
        if default_key and not user_key:
            st.success("Built-in demo key active")

api_key = (user_key or default_key).strip()

st.markdown('<div class="pick-label">$ choose_reviewer --tone</div>', unsafe_allow_html=True)
tone = st.segmented_control(
    "Feedback tone",
    options=TONE_OPTIONS,
    default="🧐 Senior Dev",
    label_visibility="collapsed",
) or "🧐 Senior Dev"

# ---------------- Workspace: editor (left) + output console (right) ----------------
left_col, right_col = st.columns(2, gap="large")

with left_col:
    with st.container(border=True):
        st.markdown(
            """
            <div class="titlebar">
                <span class="dot d1"></span><span class="dot d2"></span><span class="dot d3"></span>
                <span class="fname">input.src</span>
                <span class="live">● ready</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        tab_code, tab_image = st.tabs(["💻 Paste Code", "🖼️ Error Screenshot"])

        with tab_code:
            lang_col, load_col = st.columns([3, 1], vertical_alignment="bottom")

            with lang_col:
                chosen_lang = st.selectbox(
                    "Language",
                    list(LANGUAGES.keys()),
                    index=list(LANGUAGES.keys()).index(st.session_state.selected_lang),
                    label_visibility="collapsed",
                )
                st.session_state.selected_lang = chosen_lang

            with load_col:
                if st.button("Load sample", use_container_width=True):
                    st.session_state.code_box = LANGUAGES[chosen_lang]
                    st.rerun()

            code_input = st.text_area(
                "Your code",
                key="code_box",
                height=300,
                label_visibility="collapsed",
                placeholder=f"Paste buggy {chosen_lang} code here...",
            )

        with tab_image:
            error_image = st.file_uploader(
                "Upload a PNG or JPG screenshot of your terminal error",
                type=["png", "jpg", "jpeg"],
            )
            if error_image:
                st.image(Image.open(error_image), use_container_width=True)

        run = st.button("🚀 Analyze & Fix", type="primary", use_container_width=True)
        st.caption("Do not paste passwords or private company code. Powered by Gemini 3.5 Flash-Lite.")

with right_col:
    with st.container(border=True):
        st.markdown(
            """
            <div class="titlebar">
                <span class="dot d1"></span><span class="dot d2"></span><span class="dot d3"></span>
                <span class="fname">roast_output.md</span>
                <span class="live">● live</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if not run:
            st.markdown(
                """
                <div class="console">
                    <span class="ln l1">$ awaiting input...</span>
                    <span class="ln l2">$ paste code or drop a screenshot</span>
                    <span class="ln l3">$ press Analyze &amp; Fix to start the roast</span>
                    <span class="ln l4">$ ready <span class="cursor"></span></span>
                </div>
                """,
                unsafe_allow_html=True,
            )
        elif not api_key:
            st.error("Open the API Key button above and paste a Gemini API key first.")
        elif not code_input.strip() and not error_image:
            st.warning("Paste some code or upload an error screenshot first.")
        else:
            anim_slot = st.empty()
            anim_slot.markdown(
                f"""
                <div class="analyze-stage">
                    <div class="analyze-dots"><span></span><span></span><span></span></div>
                    <div style="font-weight:700; font-size:1.05rem;">Scanning {chosen_lang} code in {tone} mode...</div>
                    <div style="font-size:0.86rem; color:#94A3B8; margin-top:0.2rem;">Inspecting syntax, logic bugs, and edge cases</div>
                    <div class="analyze-track"><div class="analyze-bar"></div></div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            try:
                client = genai.Client(api_key=api_key)

                prompt = f"""
                You are an expert software engineer reviewing a developer's buggy {chosen_lang} code or error screenshot.
                Adopt this persona/tone: {tone}.

                Format your response cleanly with these sections:
                1. **Code Cleanliness Score:** Score out of 10 with a one-line verdict.
                2. **The Roast:** Short, sharp, funny critique matching the requested tone.
                3. **What Actually Broke:** Clear plain-English explanation of the root cause.
                4. **Fixed Code:** Complete working {chosen_lang} version inside a fenced code block.
                5. **Pro Tip:** One practical habit to prevent this bug next time.
                """

                contents = [prompt]
                if code_input.strip():
                    contents.append(f"User {chosen_lang} code:\n```\n{code_input}\n```")
                if error_image:
                    contents.append(Image.open(error_image))

                models_to_try = ["gemini-3.5-flash-lite", "gemini-3.5-flash", "gemini-2.5-flash"]
                response = None
                last_err = None

                for model_name in models_to_try:
                    for attempt in range(2):
                        try:
                            response = client.models.generate_content(
                                model=model_name,
                                contents=contents,
                            )
                            break
                        except Exception as err:
                            last_err = err
                            if "503" in str(err) or "UNAVAILABLE" in str(err):
                                time.sleep(1.2)
                            else:
                                raise
                    if response is not None:
                        break

                if response is None:
                    raise last_err

                anim_slot.empty()

                st.markdown('<div class="result-wrap">', unsafe_allow_html=True)
                st.markdown(response.text)
                st.markdown('</div>', unsafe_allow_html=True)

            except Exception as e:
                anim_slot.empty()
                if "429" in str(e) or "RESOURCE_EXHAUSTED" in str(e):
                    st.warning("The shared demo quota is busy right now. Wait a minute or enter your own key in API Key.")
                elif "503" in str(e) or "UNAVAILABLE" in str(e):
                    st.warning("Gemini servers are having a brief traffic spike right now. Click Analyze & Fix again in a few seconds.")
                else:
                    st.error(f"Something went wrong: {e}")
