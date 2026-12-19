import re

import streamlit as st
import streamlit.components.v1 as components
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

    @property --angle { syntax: '<angle>'; initial-value: 0deg; inherits: false; }
    @property --gp { syntax: '<number>'; initial-value: 0; inherits: false; }
    @property --num { syntax: '<integer>'; initial-value: 0; inherits: false; }

    @keyframes panBackground {
        0% { background-position: 0px 0px, 0% 50%; }
        50% { background-position: 160px 110px, 100% 50%; }
        100% { background-position: 320px 220px, 0% 50%; }
    }
    @keyframes scanSweep { 0% { transform: translateX(-100%); } 100% { transform: translateX(260%); } }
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
    @keyframes gridRun { from { background-position: 0 0, 0 0; } to { background-position: 0 56px, 0 0; } }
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
    @keyframes shimmerText { 0% { background-position: 0% 50%; } 100% { background-position: 300% 50%; } }
    @keyframes gradientFlow {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    @keyframes glowPulse {
        0%, 100% { box-shadow: 0 8px 22px rgba(79, 70, 229, 0.40), 0 0 0 0 rgba(99, 102, 241, 0.5); }
        50% { box-shadow: 0 12px 34px rgba(236, 72, 153, 0.45), 0 0 0 12px rgba(99, 102, 241, 0); }
    }
    @keyframes buttonShine { 0% { left: -70%; } 55%, 100% { left: 140%; } }
    @keyframes wrenchWobble {
        0%, 100% { transform: rotate(0deg) translateY(0); }
        20% { transform: rotate(-16deg) translateY(-2px); }
        40% { transform: rotate(14deg) translateY(0); }
        60% { transform: rotate(-8deg) translateY(-1px); }
        80% { transform: rotate(5deg) translateY(0); }
    }
    @keyframes caretBlink { 0%, 49% { opacity: 1; } 50%, 100% { opacity: 0; } }
    @keyframes scanLine { 0% { top: -12%; } 100% { top: 112%; } }
    @keyframes stageGlow {
        0%, 100% { box-shadow: 0 12px 28px rgba(79, 70, 229, 0.25), 0 0 0 0 rgba(56, 189, 248, 0); }
        50% { box-shadow: 0 18px 44px rgba(99, 102, 241, 0.55), 0 0 38px 2px rgba(56, 189, 248, 0.30); }
    }
    @keyframes typeLine { from { max-width: 0; } to { max-width: 44ch; } }
    @keyframes chipFloat { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-5px); } }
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
    @keyframes bootOut {
        0%, 82% { opacity: 1; visibility: visible; }
        100% { opacity: 0; visibility: hidden; }
    }
    @keyframes bootBar { from { width: 0; } to { width: 100%; } }
    @keyframes rotateWords {
        0%, 22% { transform: translateY(0); }
        33%, 55% { transform: translateY(-1.5em); }
        66%, 88% { transform: translateY(-3em); }
        100% { transform: translateY(-4.5em); }
    }
    @keyframes lineFill { from { transform: scaleX(0); } to { transform: scaleX(1); } }
    @keyframes nodePulse {
        0%, 100% { box-shadow: 0 0 0 0 rgba(56, 189, 248, 0.6); }
        50% { box-shadow: 0 0 0 11px rgba(56, 189, 248, 0); }
    }
    @keyframes popIn {
        0% { transform: scale(0.4); opacity: 0; }
        70% { transform: scale(1.18); opacity: 1; }
        100% { transform: scale(1); opacity: 1; }
    }
    @keyframes gaugeFill { to { --gp: var(--pct); } }
    @keyframes countUp { to { --num: var(--sc); } }
    @keyframes statusSlide { from { transform: translateY(100%); } to { transform: translateY(0); } }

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

    /* The invisible iframe that powers the interactive effects */
    [data-testid="stElementContainer"]:has(iframe[height="0"]),
    .element-container:has(iframe[height="0"]) {
        position: absolute !important;
        width: 0 !important;
        height: 0 !important;
        margin: 0 !important;
        padding: 0 !important;
        overflow: hidden !important;
    }

    /* ---------- Dark base + animated code-editor & circuit background ---------- */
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
    [data-testid="stMarkdownContainer"] { color: #E2E8F0; }
    [data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p { color: #7C86B2 !important; }
    .stApp h1, .stApp h2, .stApp h3, .stApp h4 { color: #F8FAFC; }
    .stApp a { color: #38BDF8; }
    .stApp code { color: #F472B6; background: rgba(99, 102, 241, 0.16); border-radius: 6px; }

    /* ---------- Background layer ---------- */
    .bg-layer { position: fixed; inset: 0; pointer-events: none; z-index: 0; overflow: hidden; }
    .orb { position: absolute; border-radius: 50%; filter: blur(80px); opacity: 0.50; will-change: transform; }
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
        position: absolute; left: -25%; right: -25%; bottom: -8vh; height: 52vh;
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
        position: absolute; bottom: -8vh;
        font-family: 'Space Mono', Consolas, monospace; font-weight: 700;
        color: #818CF8; opacity: 0;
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

    /* ---------- Boot splash ---------- */
    .boot {
        position: fixed; inset: 0; z-index: 99999;
        background: radial-gradient(ellipse at center, #0F1233 0%, #050816 70%);
        display: flex; align-items: center; justify-content: center;
        animation: bootOut 3.6s ease forwards;
    }
    .boot-in { width: min(520px, 86vw); font-family: 'Space Mono', Consolas, monospace; }
    .boot-title {
        font-size: 1.6rem; font-weight: 700; margin-bottom: 1.2rem; color: #F8FAFC;
        text-shadow: 0 0 24px rgba(99, 102, 241, 0.9);
    }
    .boot .bl {
        display: block; white-space: nowrap; overflow: hidden; max-width: 0;
        color: #A5B4FC; font-size: 0.9rem; margin: 0.3rem 0;
        animation: typeLine 0.7s steps(36) forwards;
    }
    .boot .bl.b1 { animation-delay: 0.1s; }
    .boot .bl.b2 { animation-delay: 0.8s; color: #38BDF8; }
    .boot .bl.b3 { animation-delay: 1.5s; color: #F472B6; }
    .boot .bl.b4 { animation-delay: 2.2s; color: #10B981; }
    .boot-track { height: 4px; border-radius: 999px; background: #1E293B; margin-top: 1.2rem; overflow: hidden; }
    .boot-bar {
        height: 100%; width: 0; border-radius: 999px;
        background: linear-gradient(90deg, #38BDF8, #6366F1, #EC4899);
        box-shadow: 0 0 14px rgba(99, 102, 241, 0.9);
        animation: bootBar 2.9s cubic-bezier(0.5, 0, 0.2, 1) forwards;
    }

    /* ---------- Page container ---------- */
    .block-container {
        position: relative; z-index: 1;
        max-width: 1240px !important;
        background: transparent; border: none; box-shadow: none;
        padding: 1.4rem 1.6rem 4rem 1.6rem !important;
        margin-top: 0.4rem;
        animation: riseIn 0.9s cubic-bezier(0.2, 0.8, 0.2, 1) 3.1s both;
    }
    [data-testid="stColumn"] { perspective: 1400px; }

    /* ---------- Hero ---------- */
    .hero { position: relative; padding: 0.4rem 0 0.2rem 0; }
    .brand-logo {
        font-family: 'Space Mono', Consolas, monospace;
        font-size: 0.95rem; font-weight: 700; letter-spacing: 0.02em;
        color: #A5B4FC; margin: 0 0 0.5rem 0;
        display: inline-flex; align-items: center; gap: 0.5rem;
        padding: 0.35rem 0.85rem; border-radius: 999px;
        border: 1px solid rgba(129, 140, 248, 0.45);
        background: rgba(30, 27, 75, 0.55);
        backdrop-filter: blur(8px);
        transition: transform 0.18s ease, color 0.18s ease, box-shadow 0.25s ease;
        cursor: default;
    }
    .brand-logo:hover { transform: translateY(-2px); color: #FFFFFF; box-shadow: 0 0 26px rgba(99, 102, 241, 0.65); }
    .brand-logo .wrench { display: inline-block; transform-origin: 70% 70%; animation: wrenchWobble 3.6s ease-in-out infinite; }
    .brand-logo::after {
        content: ""; display: inline-block; width: 0.5em; height: 1em;
        background: #38BDF8; border-radius: 2px; animation: caretBlink 1s steps(1) infinite;
    }
    .hero-title {
        position: relative; display: inline-block;
        font-family: 'Space Mono', Consolas, monospace;
        font-size: clamp(2.3rem, 6vw, 4.4rem); font-weight: 700;
        line-height: 1.02; letter-spacing: -0.045em; margin: 0.1rem 0 0.2rem 0;
        background: linear-gradient(90deg, #F8FAFC 0%, #818CF8 22%, #F472B6 45%, #38BDF8 70%, #F8FAFC 100%);
        background-size: 300% 100%;
        -webkit-background-clip: text; background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: shimmerText 7s linear infinite;
        cursor: default;
    }
    .hero-title::before, .hero-title::after {
        content: attr(data-text); position: absolute; inset: 0; opacity: 0;
        -webkit-text-fill-color: initial; background: none; pointer-events: none;
    }
    .hero-title::before { color: #38BDF8; }
    .hero-title::after { color: #F472B6; }
    .hero-title:hover::before { opacity: 0.9; animation: glitchA 0.45s steps(2) infinite; }
    .hero-title:hover::after { opacity: 0.9; animation: glitchB 0.45s steps(2) infinite; }

    .rotator {
        display: flex; align-items: center; gap: 0.6rem;
        font-family: 'Space Mono', Consolas, monospace;
        font-size: 1.35rem; font-weight: 700; margin: 0.1rem 0 0.5rem 0.1rem;
    }
    .rotator .prompt { color: #10B981; }
    .rotator .words { height: 1.5em; line-height: 1.5em; overflow: hidden; display: inline-block; }
    .rotator .words .track { display: block; animation: rotateWords 7.5s cubic-bezier(0.7, 0, 0.2, 1) infinite; }
    .rotator .words b { display: block; height: 1.5em; color: #F472B6; text-shadow: 0 0 18px rgba(244, 114, 182, 0.6); }
    .rotator .words b:nth-child(2) { color: #38BDF8; text-shadow: 0 0 18px rgba(56, 189, 248, 0.6); }
    .rotator .words b:nth-child(3) { color: #10B981; text-shadow: 0 0 18px rgba(16, 185, 129, 0.6); }

    .brand-tag { font-size: 1.05rem; color: #94A3B8; margin: 0 0 0.9rem 0.1rem; max-width: 44rem; }
    .chips { display: flex; flex-wrap: wrap; gap: 0.6rem; margin: 0.2rem 0 0.4rem 0; }
    .chip {
        font-size: 0.84rem; font-weight: 600; color: #C7D2FE;
        padding: 0.4rem 0.85rem; border-radius: 999px;
        border: 1px solid rgba(129, 140, 248, 0.35);
        background: rgba(49, 46, 129, 0.35); backdrop-filter: blur(8px);
        animation: chipFloat 4.5s ease-in-out infinite;
        transition: border-color 0.2s ease, box-shadow 0.2s ease, color 0.2s ease;
    }
    .chip:nth-child(2) { animation-delay: 0.6s; }
    .chip:nth-child(3) { animation-delay: 1.2s; }
    .chip:nth-child(4) { animation-delay: 1.8s; }
    .chip:hover { border-color: #38BDF8; color: #FFFFFF; box-shadow: 0 0 22px rgba(56, 189, 248, 0.45); }

    .pick-label { font-family: 'Space Mono', Consolas, monospace; font-size: 0.9rem; color: #7C86B2; margin: 0.9rem 0 0.2rem 0.1rem; }

    /* ---------- Progress rail ---------- */
    .rail { display: flex; align-items: center; margin: 1.1rem 0.2rem 1.2rem 0.2rem; }
    .rnode { display: flex; flex-direction: column; align-items: center; gap: 0.35rem; min-width: 64px; }
    .rnum {
        width: 38px; height: 38px; border-radius: 50%;
        display: grid; place-items: center;
        font-family: 'Space Mono', Consolas, monospace; font-weight: 700; font-size: 0.82rem;
        color: #64748B; background: #0B1026; border: 2px solid #27305a;
        transition: all 0.4s ease;
    }
    .rlabel { font-size: 0.74rem; letter-spacing: 0.06em; text-transform: uppercase; color: #64748B; }
    .rnode.done .rnum {
        color: #FFFFFF; border-color: transparent;
        background: linear-gradient(135deg, #4F46E5, #DB2777);
        box-shadow: 0 0 20px rgba(124, 58, 237, 0.6);
        animation: popIn 0.6s cubic-bezier(0.2, 0.8, 0.2, 1) both;
    }
    .rnode.done .rlabel { color: #C7D2FE; }
    .rnode.active .rnum { color: #38BDF8; border-color: #38BDF8; animation: nodePulse 1.8s ease-in-out infinite; }
    .rnode.active .rlabel { color: #38BDF8; }
    .rline { flex: 1; height: 3px; margin: 0 0.4rem 1.25rem 0.4rem; border-radius: 999px; background: #1E2547; overflow: hidden; }
    .rline i {
        display: block; height: 100%; width: 100%; transform-origin: left; transform: scaleX(0);
        background: linear-gradient(90deg, #6366F1, #EC4899);
        box-shadow: 0 0 12px rgba(236, 72, 153, 0.7);
    }
    .rline.fill i { animation: lineFill 0.8s cubic-bezier(0.2, 0.8, 0.2, 1) forwards; }

    /* ---------- Panels ---------- */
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
        transition: box-shadow 0.35s ease, rotate 0.25s ease-out;
        will-change: rotate;
    }
    [data-testid="stVerticalBlockBorderWrapper"]:hover {
        box-shadow: 0 22px 60px rgba(2, 6, 23, 0.7), 0 0 80px rgba(99, 102, 241, 0.32);
    }
    [data-testid="stColumn"]:nth-child(1) [data-testid="stVerticalBlockBorderWrapper"] {
        animation: spinBorder 8s linear infinite, slideLeft 0.95s cubic-bezier(0.2, 0.8, 0.2, 1) 3.3s both;
    }
    [data-testid="stColumn"]:nth-child(2) [data-testid="stVerticalBlockBorderWrapper"] {
        animation: spinBorder 8s linear infinite, slideRight 0.95s cubic-bezier(0.2, 0.8, 0.2, 1) 3.45s both;
    }
    .titlebar {
        display: flex; align-items: center; gap: 0.45rem;
        margin: -0.2rem 0 0.6rem 0; padding-bottom: 0.55rem;
        border-bottom: 1px solid rgba(99, 102, 241, 0.25);
        font-family: 'Space Mono', Consolas, monospace; font-size: 0.82rem; color: #7C86B2;
    }
    .titlebar .dot { width: 11px; height: 11px; border-radius: 50%; display: inline-block; }
    .titlebar .d1 { background: #EF4444; color: #EF4444; animation: dotBlink 3s ease-in-out infinite; }
    .titlebar .d2 { background: #F59E0B; color: #F59E0B; animation: dotBlink 3s ease-in-out 0.5s infinite; }
    .titlebar .d3 { background: #10B981; color: #10B981; animation: dotBlink 3s ease-in-out 1s infinite; }
    .titlebar .fname { margin-left: 0.6rem; }
    .titlebar .live { margin-left: auto; color: #10B981; }

    /* ---------- Console + analyze stage ---------- */
    .console { font-family: 'Space Mono', Consolas, monospace; font-size: 0.9rem; padding: 0.4rem 0.2rem 1rem 0.2rem; }
    .console .ln {
        display: block; white-space: nowrap; overflow: hidden; max-width: 0;
        color: #A5B4FC; margin: 0.35rem 0;
        animation: typeLine 1.6s steps(44) forwards;
    }
    .console .ln.l1 { animation-delay: 3.6s; }
    .console .ln.l2 { animation-delay: 5.3s; color: #38BDF8; }
    .console .ln.l3 { animation-delay: 7.0s; color: #F472B6; }
    .console .ln.l4 { animation-delay: 8.7s; color: #10B981; }
    .console .cursor {
        display: inline-block; width: 0.6em; height: 1.05em; background: #38BDF8;
        vertical-align: text-bottom; animation: caretBlink 1s steps(1) infinite;
    }
    .analyze-stage {
        position: relative; overflow: hidden;
        background: #0F172A; color: #F8FAFC;
        border: 1px solid #4F46E5; border-radius: 14px;
        padding: 1.35rem 1.5rem; margin: 0.9rem 0; text-align: center;
        box-shadow: 0 12px 28px rgba(79, 70, 229, 0.25);
        animation: riseIn 0.5s ease both, stageGlow 2.4s ease-in-out infinite;
    }
    .analyze-stage::before {
        content: ""; position: absolute; inset: 0;
        background-image:
            linear-gradient(rgba(99, 102, 241, 0.10) 1px, transparent 1px),
            linear-gradient(90deg, rgba(99, 102, 241, 0.10) 1px, transparent 1px);
        background-size: 22px 22px; pointer-events: none;
    }
    .analyze-stage::after {
        content: ""; position: absolute; left: 0; right: 0; height: 34px;
        background: linear-gradient(180deg, rgba(56, 189, 248, 0), rgba(56, 189, 248, 0.22), rgba(56, 189, 248, 0));
        animation: scanLine 2.1s linear infinite; pointer-events: none;
    }
    .analyze-stage > * { position: relative; z-index: 1; }
    .analyze-dots { display: inline-flex; gap: 0.5rem; margin-bottom: 0.65rem; }
    .analyze-dots span { width: 10px; height: 10px; border-radius: 50%; background: #38BDF8; animation: pulseDot 1.1s ease-in-out infinite; }
    .analyze-dots span:nth-child(2) { background: #818CF8; animation-delay: 0.18s; }
    .analyze-dots span:nth-child(3) { background: #F472B6; animation-delay: 0.36s; }
    .analyze-track { width: 100%; height: 7px; background: #1E293B; border-radius: 999px; overflow: hidden; margin-top: 0.75rem; }
    .analyze-bar {
        width: 38%; height: 100%; border-radius: 999px;
        background: linear-gradient(90deg, #38BDF8, #6366F1, #EC4899);
        box-shadow: 0 0 14px rgba(99, 102, 241, 0.8);
        animation: scanSweep 1.25s ease-in-out infinite;
    }

    /* ---------- Score gauge ---------- */
    .gauge-row {
        display: flex; align-items: center; gap: 1.3rem;
        padding: 0.4rem 0.2rem 1rem 0.2rem; margin-bottom: 0.8rem;
        border-bottom: 1px solid rgba(99, 102, 241, 0.25);
        animation: revealResult 0.95s cubic-bezier(0.2, 0.8, 0.2, 1) both;
    }
    .gauge {
        --gc: #10B981;
        position: relative; flex: none; width: 118px; height: 118px; border-radius: 50%;
        display: grid; place-items: center;
        background: conic-gradient(var(--gc) calc(var(--gp) * 1%), rgba(99, 102, 241, 0.18) 0);
        box-shadow: 0 0 44px var(--gc);
        animation: gaugeFill 1.8s cubic-bezier(0.2, 0.8, 0.2, 1) 0.3s forwards;
    }
    .gauge::before { content: ""; position: absolute; inset: 10px; border-radius: 50%; background: #0A0F2A; }
    .gauge .num {
        position: relative; font-family: 'Space Mono', Consolas, monospace;
        font-size: 1.7rem; font-weight: 700; color: #F8FAFC;
        counter-reset: n var(--num);
        animation: countUp 1.8s cubic-bezier(0.2, 0.8, 0.2, 1) 0.3s forwards;
    }
    .gauge .num::after { content: counter(n) "/10"; }
    .gauge-text .k { font-family: 'Space Mono', Consolas, monospace; font-size: 0.78rem; letter-spacing: 0.12em; text-transform: uppercase; color: #7C86B2; }
    .gauge-text .v { font-size: 1.05rem; color: #E2E8F0; margin-top: 0.2rem; line-height: 1.4; }

    /* ---------- Buttons ---------- */
    button { transition: transform 0.18s ease, box-shadow 0.18s ease, border-color 0.18s ease, background 0.3s ease !important; }
    button:hover { transform: translateY(-2px) !important; box-shadow: 0 6px 16px rgba(79, 70, 229, 0.30) !important; }
    button:active { transform: translateY(0) scale(0.97) !important; }
    button[kind="primary"], [data-testid="stBaseButton-primary"] {
        position: relative; overflow: hidden;
        border: none !important; color: #FFFFFF !important;
        font-weight: 700 !important; font-size: 1.05rem !important; letter-spacing: 0.02em;
        padding-top: 0.8rem !important; padding-bottom: 0.8rem !important;
        background: linear-gradient(120deg, #4F46E5, #7C3AED, #EC4899, #0EA5E9, #4F46E5) !important;
        background-size: 300% 300% !important;
        animation: gradientFlow 6s ease infinite, glowPulse 2.6s ease-in-out infinite;
    }
    button[kind="primary"]::after, [data-testid="stBaseButton-primary"]::after {
        content: ""; position: absolute; top: 0; left: -70%; width: 45%; height: 100%;
        background: linear-gradient(100deg, transparent, rgba(255, 255, 255, 0.55), transparent);
        transform: skewX(-22deg); animation: buttonShine 3.2s ease-in-out infinite; pointer-events: none;
    }
    button[kind="primary"]:hover, [data-testid="stBaseButton-primary"]:hover {
        transform: translateY(-3px) scale(1.012) !important;
        box-shadow: 0 14px 34px rgba(124, 58, 237, 0.55) !important;
    }
    button[kind="secondary"], [data-testid="stBaseButton-secondary"] {
        color: #C7D2FE !important;
        border: 1px solid rgba(129, 140, 248, 0.45) !important;
        background: rgba(30, 27, 75, 0.6) !important;
    }
    button[kind="secondary"]:hover, [data-testid="stBaseButton-secondary"]:hover {
        border-color: #38BDF8 !important; color: #FFFFFF !important;
        box-shadow: 0 0 22px rgba(56, 189, 248, 0.35) !important;
    }

    /* ---------- Tabs ---------- */
    button[data-baseweb="tab"] { color: #94A3B8 !important; transition: color 0.18s ease, background-color 0.18s ease !important; border-radius: 8px 8px 0 0 !important; }
    button[data-baseweb="tab"][aria-selected="true"] { color: #F8FAFC !important; }
    button[data-baseweb="tab"]:hover { background-color: rgba(79, 70, 229, 0.18) !important; color: #C7D2FE !important; }
    [data-baseweb="tab-highlight"] {
        background: linear-gradient(90deg, #4F46E5, #EC4899) !important;
        height: 3px !important; border-radius: 3px !important;
        transition: all 0.35s cubic-bezier(0.2, 0.8, 0.2, 1) !important;
    }
    [data-baseweb="tab-border"] { background: rgba(99, 102, 241, 0.22) !important; }
    [data-baseweb="tab-panel"] { animation: riseIn 0.55s cubic-bezier(0.2, 0.8, 0.2, 1) both; }

    /* ---------- Inputs ---------- */
    .stTextArea textarea {
        font-family: 'Space Mono', Consolas, monospace !important;
        background: linear-gradient(180deg, #0B1026, #14123A) !important;
        color: #E0E7FF !important; caret-color: #38BDF8;
        border: 1px solid #312E81 !important; border-radius: 12px !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease, transform 0.25s ease !important;
    }
    .stTextArea textarea::placeholder { color: #6366F1; }
    .stTextArea textarea:hover, .stTextArea textarea:focus {
        border-color: #6366F1 !important;
        box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.20), 0 0 28px rgba(99, 102, 241, 0.40) !important;
    }
    .stTextArea textarea:focus { transform: translateY(-1px); }
    [data-baseweb="select"] > div, [data-baseweb="input"], [data-baseweb="input"] > div {
        background: #0B1026 !important; color: #E2E8F0 !important; border-color: #312E81 !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease, transform 0.2s ease !important;
    }
    [data-baseweb="select"] > div:hover {
        border-color: #6366F1 !important;
        box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.18) !important;
        transform: translateY(-1px);
    }
    [data-baseweb="select"] svg, [data-baseweb="input"] svg { fill: #A5B4FC; }
    [data-baseweb="popover"] ul, [role="listbox"], [data-testid="stPopoverBody"] {
        background: #0B1026 !important; border: 1px solid #312E81; color: #E2E8F0 !important;
    }
    [role="option"] { color: #E2E8F0 !important; transition: background 0.15s ease !important; }
    [role="option"]:hover, [role="option"][aria-selected="true"] { background: rgba(79, 70, 229, 0.35) !important; }
    [data-testid="stFileUploaderDropzone"] {
        border: 2px dashed #4F46E5 !important; border-radius: 14px !important;
        background: rgba(30, 27, 75, 0.45) !important;
        transition: transform 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease, background 0.25s ease !important;
    }
    [data-testid="stFileUploaderDropzone"] * { color: #C7D2FE !important; }
    [data-testid="stFileUploaderDropzone"]:hover {
        transform: translateY(-3px) scale(1.01); border-color: #38BDF8 !important;
        background: rgba(49, 46, 129, 0.55) !important; box-shadow: 0 12px 30px rgba(56, 189, 248, 0.22);
    }
    [data-testid="stSegmentedControl"] button {
        color: #C7D2FE !important; background: rgba(30, 27, 75, 0.55) !important;
        border: 1px solid rgba(129, 140, 248, 0.35) !important;
        transition: transform 0.2s ease, background 0.25s ease, box-shadow 0.25s ease !important;
    }
    [data-testid="stSegmentedControl"] button[aria-checked="true"],
    [data-testid="stSegmentedControl"] button[aria-pressed="true"],
    [data-testid="stSegmentedControl"] button[kind="segmented_controlActive"] {
        background: linear-gradient(120deg, #4F46E5, #DB2777) !important; color: #FFFFFF !important;
        border-color: transparent !important; box-shadow: 0 8px 22px rgba(124, 58, 237, 0.5) !important;
    }

    /* ---------- Results ---------- */
    [class*="st-key-result_body"] { animation: revealResult 1.1s cubic-bezier(0.2, 0.8, 0.2, 1) 0.2s both; }
    [data-testid="stVerticalBlockBorderWrapper"] pre {
        border-radius: 12px !important; border: 1px solid #312E81;
        box-shadow: inset 0 0 24px rgba(99, 102, 241, 0.22);
    }
    [data-testid="stAlert"] { border-radius: 12px !important; animation: riseIn 0.5s ease both; }

    /* ---------- IDE status bar ---------- */
    .statusbar {
        position: fixed; left: 0; right: 0; bottom: 0; z-index: 50; height: 28px;
        display: flex; align-items: center; gap: 1.4rem; padding: 0 1rem;
        font-family: 'Space Mono', Consolas, monospace; font-size: 0.74rem; color: #E0E7FF;
        background: linear-gradient(90deg, #3730A3, #7C3AED, #BE185D);
        background-size: 200% 100%;
        box-shadow: 0 -6px 24px rgba(79, 70, 229, 0.35);
        animation: statusSlide 0.8s cubic-bezier(0.2, 0.8, 0.2, 1) 3.6s both, gradientFlow 10s ease infinite;
    }
    .statusbar .ok { color: #A7F3D0; }
    .statusbar .sp { margin-left: auto; opacity: 0.8; }

    /* ---------- Polish ---------- */
    ::selection { background: #6366F1; color: #FFFFFF; }
    ::-webkit-scrollbar { width: 10px; height: 10px; }
    ::-webkit-scrollbar-track { background: #0B1026; }
    ::-webkit-scrollbar-thumb { background: linear-gradient(180deg, #6366F1, #EC4899); border-radius: 999px; }
    :focus-visible { outline: 2px solid #38BDF8; outline-offset: 2px; }

    @media (max-width: 760px) {
        .block-container { padding: 1rem 0.8rem 4rem 0.8rem !important; }
        .glyph { display: none; }
        .rlabel { display: none; }
        .rnode { min-width: 40px; }
        .statusbar .hide-m { display: none; }
        .gauge-row { flex-direction: column; align-items: flex-start; }
    }
    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after {
            animation-duration: 0.001ms !important; animation-iteration-count: 1 !important;
            transition-duration: 0.001ms !important; animation-delay: 0s !important;
        }
        .boot { display: none; }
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
    <div class="boot" aria-hidden="true">
        <div class="boot-in">
            <div class="boot-title">🛠️ CodeRoast &amp; Fixer</div>
            <span class="bl b1">&gt; booting roast engine...</span>
            <span class="bl b2">&gt; loading 8 language parsers... ok</span>
            <span class="bl b3">&gt; warming up the insults... ok</span>
            <span class="bl b4">&gt; all systems go. let's debug.</span>
            <div class="boot-track"><div class="boot-bar"></div></div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Interactive layer: mouse-reactive particle network, cursor glow, click bursts, 3D panel tilt.
components.html(
    """
    <script>
    (function () {
      try {
        const P = window.parent, D = P.document;
        if (P.matchMedia && P.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
        if (P.__crFX) { try { P.__crFX.destroy(); } catch (e) {} }

        const app = D.querySelector('.stApp') || D.body;
        const cv = D.createElement('canvas');
        cv.id = 'cr-canvas';
        cv.style.cssText = 'position:fixed;left:0;top:0;width:100vw;height:100vh;z-index:0;pointer-events:none;';
        const glow = D.createElement('div');
        glow.id = 'cr-glow';
        glow.style.cssText = 'position:fixed;left:0;top:0;width:640px;height:640px;margin:-320px 0 0 -320px;' +
          'border-radius:50%;pointer-events:none;z-index:0;will-change:transform;opacity:0;transition:opacity .5s;' +
          'background:radial-gradient(circle, rgba(129,140,248,0.20), rgba(236,72,153,0.07) 40%, transparent 65%);';
        app.insertBefore(glow, app.firstChild);
        app.insertBefore(cv, app.firstChild);

        const ctx = cv.getContext('2d');
        let W = 0, H = 0, dpr = 1, raf = 0;
        function size() {
          dpr = Math.min(P.devicePixelRatio || 1, 2);
          W = P.innerWidth; H = P.innerHeight;
          cv.width = W * dpr; cv.height = H * dpr;
          ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        }
        size();

        const cols = ['129,140,248', '244,114,182', '56,189,248'];
        const N = Math.max(28, Math.min(90, Math.floor(W * H / 16000)));
        const pts = [];
        for (let i = 0; i < N; i++) {
          pts.push({ x: Math.random() * W, y: Math.random() * H,
                     vx: (Math.random() - 0.5) * 0.4, vy: (Math.random() - 0.5) * 0.4,
                     r: 1 + Math.random() * 1.6, c: cols[i % 3] });
        }
        const bursts = [];
        const mouse = { x: -9999, y: -9999 };

        function tilt(e) {
          const t = e.target;
          const interacting = t && t.closest && t.closest('textarea,input,[data-baseweb],[data-testid="stFileUploaderDropzone"]');
          D.querySelectorAll('[data-testid="stVerticalBlockBorderWrapper"]').forEach(function (el) {
            const r = el.getBoundingClientRect();
            const inside = e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom;
            if (inside && !interacting && r.height < 1000) {
              const nx = (e.clientX - (r.left + r.width / 2)) / (r.width / 2);
              const ny = (e.clientY - (r.top + r.height / 2)) / (r.height / 2);
              const mag = Math.hypot(nx, ny);
              el.style.rotate = mag < 0.001 ? '0 1 0 0deg' : (-ny) + ' ' + nx + ' 0 ' + (mag * 2.6) + 'deg';
            } else {
              el.style.rotate = '';
            }
          });
        }
        function onMove(e) {
          mouse.x = e.clientX; mouse.y = e.clientY;
          glow.style.opacity = '1';
          glow.style.transform = 'translate(' + e.clientX + 'px,' + e.clientY + 'px)';
          tilt(e);
        }
        function onDown(e) {
          for (let i = 0; i < 16; i++) {
            const a = (Math.PI * 2 * i) / 16 + Math.random() * 0.3, s = 1.5 + Math.random() * 3;
            bursts.push({ x: e.clientX, y: e.clientY, vx: Math.cos(a) * s, vy: Math.sin(a) * s, life: 1, c: cols[i % 3] });
          }
        }
        function onLeave() { mouse.x = mouse.y = -9999; glow.style.opacity = '0'; }

        function tick() {
          ctx.clearRect(0, 0, W, H);
          for (let i = 0; i < pts.length; i++) {
            const p = pts[i];
            const dx = p.x - mouse.x, dy = p.y - mouse.y, d = Math.hypot(dx, dy);
            if (d < 140 && d > 0.1) { p.vx += (dx / d) * 0.05; p.vy += (dy / d) * 0.05; }
            p.vx *= 0.995; p.vy *= 0.995;
            const sp = Math.hypot(p.vx, p.vy);
            if (sp > 1.4) { p.vx = (p.vx / sp) * 1.4; p.vy = (p.vy / sp) * 1.4; }
            if (sp < 0.08) { p.vx += (Math.random() - 0.5) * 0.05; p.vy += (Math.random() - 0.5) * 0.05; }
            p.x += p.vx; p.y += p.vy;
            if (p.x < -10) p.x = W + 10; if (p.x > W + 10) p.x = -10;
            if (p.y < -10) p.y = H + 10; if (p.y > H + 10) p.y = -10;
            ctx.beginPath();
            ctx.fillStyle = 'rgba(' + p.c + ',0.85)';
            ctx.shadowColor = 'rgba(' + p.c + ',0.9)'; ctx.shadowBlur = 10;
            ctx.arc(p.x, p.y, p.r, 0, 6.283); ctx.fill();
            ctx.shadowBlur = 0;
            for (let j = i + 1; j < pts.length; j++) {
              const q = pts[j], ddx = p.x - q.x, ddy = p.y - q.y, dd = ddx * ddx + ddy * ddy;
              if (dd < 14400) {
                ctx.strokeStyle = 'rgba(129,140,248,' + (0.32 * (1 - Math.sqrt(dd) / 120)) + ')';
                ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(q.x, q.y); ctx.stroke();
              }
            }
            if (d < 180) {
              ctx.strokeStyle = 'rgba(244,114,182,' + (0.55 * (1 - d / 180)) + ')';
              ctx.lineWidth = 1.2; ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(mouse.x, mouse.y); ctx.stroke();
            }
          }
          for (let k = bursts.length - 1; k >= 0; k--) {
            const b = bursts[k];
            b.x += b.vx; b.y += b.vy; b.vx *= 0.95; b.vy *= 0.95; b.life -= 0.022;
            if (b.life <= 0) { bursts.splice(k, 1); continue; }
            ctx.beginPath(); ctx.fillStyle = 'rgba(' + b.c + ',' + b.life + ')';
            ctx.arc(b.x, b.y, 2.2 * b.life + 0.4, 0, 6.283); ctx.fill();
          }
          raf = P.requestAnimationFrame(tick);
        }
        tick();

        P.addEventListener('mousemove', onMove, { passive: true });
        P.addEventListener('mousedown', onDown, { passive: true });
        P.addEventListener('resize', size);
        D.addEventListener('mouseleave', onLeave);

        P.__crFX = {
          destroy: function () {
            P.cancelAnimationFrame(raf);
            P.removeEventListener('mousemove', onMove);
            P.removeEventListener('mousedown', onDown);
            P.removeEventListener('resize', size);
            D.removeEventListener('mouseleave', onLeave);
            cv.remove(); glow.remove();
            D.querySelectorAll('[data-testid="stVerticalBlockBorderWrapper"]').forEach(function (el) { el.style.rotate = ''; });
          }
        };
      } catch (err) { /* effects are optional; the app works without them */ }
    })();
    </script>
    """,
    height=0,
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

FILE_EXT = {
    "Python": "py", "Java": "java", "C": "c", "C++": "cpp",
    "MySQL": "sql", "PostgreSQL": "sql", "JavaScript": "js", "Other": "txt",
}

TONE_OPTIONS = [
    "😊 Polite Mentor",
    "🧐 Senior Dev",
    "🤬 Gordon Ramsay",
]


def parse_score(text):
    """Pull 'X/10' and a short verdict out of the model's report. Returns (score, verdict) or (None, '')."""
    m = re.search(r"(-?\d+(?:\.\d+)?)\s*/\s*10", text)
    if not m:
        return None, ""
    score = max(0.0, min(10.0, float(m.group(1))))
    line = text[m.start():].split("\n", 1)[0]
    verdict = re.sub(r"^[\s\d./\-]*10[\s.:\-–—)]*", "", line, count=1)
    verdict = re.sub(r"[*_`#]", "", verdict).strip()
    return score, verdict[:180]


def extract_fixed_code(text):
    """Return the first fenced code block after the 'Fixed Code' heading (or the last block as fallback)."""
    idx = text.lower().find("fixed code")
    scope = text[idx:] if idx != -1 else text
    blocks = re.findall(r"```[^\n]*\n(.*?)```", scope, re.S)
    if not blocks:
        blocks = re.findall(r"```[^\n]*\n(.*?)```", text, re.S)
    return blocks[0].strip("\n") if blocks else ""


def rail_html(has_input, has_result):
    steps = ["Tone", "Language", "Code", "Analyze", "Fixed"]
    k = 2
    if has_input:
        k = 3
    if has_result:
        k = 5
    out = ['<div class="rail">']
    for i, label in enumerate(steps):
        state = "done" if i < k else ("active" if i == k else "")
        icon = "✓" if i < k else f"0{i + 1}"
        out.append(f'<div class="rnode {state}"><div class="rnum">{icon}</div><div class="rlabel">{label}</div></div>')
        if i < len(steps) - 1:
            fill = "fill" if i < k - 1 else ""
            out.append(f'<div class="rline {fill}"><i></i></div>')
    out.append("</div>")
    return "".join(out)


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
            <div class="rotator"><span class="prompt">$</span><span class="words"><span class="track"><b>Roast it.</b><b>Fix it.</b><b>Ship it.</b><b>Roast it.</b></span></span></div>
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

rail_slot = st.empty()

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

        failed = False

        if run:
            if not api_key:
                failed = True
                st.error("Open the API Key button above and paste a Gemini API key first.")
            elif not code_input.strip() and not error_image:
                failed = True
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

                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=contents,
                    )
                    anim_slot.empty()
                    st.session_state.result = {
                        "text": response.text,
                        "lang": chosen_lang,
                        "tone": tone,
                    }

                except Exception as e:
                    failed = True
                    anim_slot.empty()
                    if "429" in str(e) or "RESOURCE_EXHAUSTED" in str(e):
                        st.warning("The shared demo quota is busy right now. Wait a minute or enter your own key in API Key.")
                    else:
                        st.error(f"Something went wrong: {e}")

        result = st.session_state.get("result")

        if result and not failed:
            score, verdict = parse_score(result["text"])
            if score is not None:
                gc = "#EF4444" if score <= 3 else ("#F59E0B" if score <= 6 else "#10B981")
                st.markdown(
                    f"""
                    <div class="gauge-row">
                        <div class="gauge" style="--pct:{score * 10:.0f}; --sc:{round(score)}; --gc:{gc};"><div class="num"></div></div>
                        <div class="gauge-text">
                            <div class="k">Code cleanliness · {result['tone']}</div>
                            <div class="v">{verdict or 'Report ready below.'}</div>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with st.container(key="result_body"):
                st.markdown(result["text"])

            fixed = extract_fixed_code(result["text"])
            dl_a, dl_b = st.columns(2)
            with dl_a:
                if fixed:
                    st.download_button(
                        "⬇ Fixed code",
                        data=fixed,
                        file_name=f"fixed_code.{FILE_EXT.get(result['lang'], 'txt')}",
                        use_container_width=True,
                    )
            with dl_b:
                st.download_button(
                    "⬇ Full report (.md)",
                    data=result["text"],
                    file_name="coderoast_report.md",
                    use_container_width=True,
                )
        elif not failed and not run:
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

# Progress rail (filled last so it reflects this run's state)
rail_slot.markdown(
    rail_html(bool(code_input.strip() or error_image), bool(st.session_state.get("result"))),
    unsafe_allow_html=True,
)

# IDE-style status bar
st.markdown(
    f"""
    <div class="statusbar">
        <span class="ok">● connected</span>
        <span>{chosen_lang}</span>
        <span>{tone}</span>
        <span class="hide-m">gemini-3.5-flash-lite</span>
        <span class="sp hide-m">UTF-8 &nbsp;·&nbsp; CodeRoast &amp; Fixer</span>
    </div>
    """,
    unsafe_allow_html=True,
)
