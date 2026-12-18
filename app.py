import streamlit as st
from google import genai
from PIL import Image

st.set_page_config(
    page_title="CodeRoast & Fixer",
    page_icon="🛠️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    @import url('https://googleapis.com');

    /* ---------- Animatable custom property for the rotating border ---------- */
    @property --angle {
        syntax: '<angle>';
        initial-value: 0deg;
        inherits: false;
    }

    /* ---------- Keyframes ---------- */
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

    @keyframes spinBorder {
        to { --angle: 360deg; }
    }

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
        10% { opacity: 0.55; }
        90% { opacity: 0.55; }
        100% { transform: translateY(-115vh) rotate(25deg); opacity: 0; }
    }

    @keyframes riseIn {
        from { opacity: 0; transform: translateY(26px) scale(0.985); filter: blur(6px); }
        to { opacity: 1; transform: translateY(0) scale(1); filter: blur(0); }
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
        0%, 100% { box-shadow: 0 8px 22px rgba(79, 70, 229, 0.35), 0 0 0 0 rgba(99, 102, 241, 0.45); }
        50% { box-shadow: 0 12px 32px rgba(236, 72, 153, 0.40), 0 0 0 10px rgba(99, 102, 241, 0); }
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
        0%, 100% { box-shadow: 0 12px 28px rgba(79, 70, 229, 0.25), 0 0 0 0 rgba(56, 189, 248, 0.0); }
        50% { box-shadow: 0 18px 44px rgba(99, 102, 241, 0.50), 0 0 38px 2px rgba(56, 189, 248, 0.28); }
    }

    @keyframes tabIndicator {
        from { transform: scaleX(0); }
        to { transform: scaleX(1); }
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

    /* Animated code-editor & circuit background image */
    .stApp {
        background-color: #EEF2FF;
        background-image:
            url("data:image/svg+xml,%3Csvg xmlns='http://w3.org' width='320' height='220' viewBox='0 0 320 220'%3E%3Cg fill='none' stroke='%234F46E5' stroke-opacity='0.14' stroke-width='1.2'%3E%3Cpath d='M0 55H320M0 110H320M0 165H320M80 0V220M160 0V220M240 0V220'/%3E%3Crect x='18' y='16' width='120' height='74' rx='8' fill='%23FFFFFF' fill-opacity='0.45'/%3E%3Ccircle cx='30' cy='28' r='3' fill='%23EF4444'/%3E%3Ccircle cx='40' cy='28' r='3' fill='%23F59E0B'/%3E%3Ccircle cx='50' cy='28' r='3' fill='%2310B981'/%3E%3C/g%3E%3Cg fill='%23312E81' fill-opacity='0.28' font-family='monospace' font-size='13' font-weight='600'%3E%3Ctext x='28' y='54'%3Edef fix(bug):%3C/text%3E%3Ctext x='28' y='74'%3E  return ok%3C/text%3E%3Ctext x='176' y='44'%3ESELECT * FROM%3C/text%3E%3Ctext x='176' y='64'%3Elogs WHERE err%3C/text%3E%3Ctext x='26' y='142'%3E%7B status: 200 %7D%3C/text%3E%3Ctext x='174' y='152'%3Eint main() %7B%7D%3C/text%3E%3Ctext x='92' y='198'%3E&lt;/&gt; debug()%3C/text%3E%3C/g%3E%3C/svg%3E"),
            linear-gradient(135deg, rgba(224, 231, 255, 0.72), rgba(248, 250, 252, 0.78), rgba(219, 234, 254, 0.72));
        background-size: 320px 220px, 220% 220%;
        background-repeat: repeat, no-repeat;
        animation: panBackground 20s linear infinite;
    }

    /* ---------- Aurora orbs + floating code glyphs (fixed, behind content) ---------- */
    .bg-layer {
        position: fixed;
        inset: 0;
        pointer-events: none;
        z-index: 0;
        overflow: hidden;
    }

    .orb {
        position: absolute;
        border-radius: 50%;
        filter: blur(70px);
        opacity: 0.55;
        will-change: transform;
    }

    .orb.o1 { width: 46vw; height: 46vw; left: -12vw; top: -14vh;
        background: radial-gradient(circle, #818CF8, rgba(129, 140, 248, 0) 68%);
        animation: driftA 24s ease-in-out infinite; }
    .orb.o2 { width: 40vw; height: 40vw; right: -10vw; top: 8vh;
        background: radial-gradient(circle, #F0ABFC, rgba(240, 171, 252, 0) 68%);
        animation: driftB 28s ease-in-out infinite; }
    .orb.o3 { width: 44vw; height: 44vw; left: 22vw; bottom: -24vh;
        background: radial-gradient(circle, #38BDF8, rgba(56, 189, 248, 0) 68%);
        animation: driftC 32s ease-in-out infinite; }

    .glyph {
        position: absolute;
        bottom: -8vh;
        font-family: 'Space Mono', Consolas, monospace;
        font-weight: 700;
        color: #4F46E5;
        opacity: 0;
        animation: floatUp linear infinite;
        text-shadow: 0 0 14px rgba(99, 102, 241, 0.45);
    }

    .glyph.g1 { left: 6%;  font-size: 1.6rem; animation-duration: 19s; animation-delay: 0s; }
    .glyph.g2 { left: 17%; font-size: 1.1rem; animation-duration: 25s; animation-delay: 4s; color: #EC4899; }
    .glyph.g3 { left: 29%; font-size: 2.1rem; animation-duration: 22s; animation-delay: 9s; }
    .glyph.g4 { left: 42%; font-size: 1.2rem; animation-duration: 27s; animation-delay: 2s; color: #0EA5E9; }
    .glyph.g5 { left: 55%; font-size: 1.8rem; animation-duration: 20s; animation-delay: 7s; color: #EC4899; }
    .glyph.g6 { left: 67%; font-size: 1.3rem; animation-duration: 24s; animation-delay: 12s; }
    .glyph.g7 { left: 79%; font-size: 2rem;   animation-duration: 21s; animation-delay: 5s; color: #0EA5E9; }
    .glyph.g8 { left: 90%; font-size: 1.4rem; animation-duration: 26s; animation-delay: 10s; }

    /* ---------- Main card with spinning gradient border ---------- */
    .block-container {
        position: relative;
        z-index: 1;
        background:
            linear-gradient(rgba(255, 255, 255, 0.90), rgba(255, 255, 255, 0.90)) padding-box,
            conic-gradient(from var(--angle), #6366F1, #38BDF8, #EC4899, #F59E0B, #6366F1) border-box;
        backdrop-filter: blur(10px) saturate(140%);
        border: 2px solid transparent;
        border-radius: 18px;
        padding: 1.5rem 1.8rem 1.6rem 1.8rem;
        margin-top: 1.25rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 14px 36px rgba(15, 23, 42, 0.10), 0 30px 80px rgba(79, 70, 229, 0.14);
        animation: spinBorder 7s linear infinite, riseIn 0.9s cubic-bezier(0.2, 0.8, 0.2, 1) both;
    }

    /* Staggered entrance for every top-level block inside the card */
    .block-container [data-testid="stVerticalBlock"] > [data-testid="stElementContainer"],
    .block-container [data-testid="stVerticalBlock"] > [data-testid="stHorizontalBlock"] {
        animation: riseIn 0.8s cubic-bezier(0.2, 0.8, 0.2, 1) both;
    }
    .block-container [data-testid="stVerticalBlock"] > *:nth-child(1) { animation-delay: 0.10s; }
    .block-container [data-testid="stVerticalBlock"] > *:nth-child(2) { animation-delay: 0.22s; }
    .block-container [data-testid="stVerticalBlock"] > *:nth-child(3) { animation-delay: 0.34s; }
    .block-container [data-testid="stVerticalBlock"] > *:nth-child(4) { animation-delay: 0.46s; }
    .block-container [data-testid="stVerticalBlock"] > *:nth-child(5) { animation-delay: 0.58s; }
    .block-container [data-testid="stVerticalBlock"] > *:nth-child(6) { animation-delay: 0.70s; }

    /* ---------- Brand ---------- */
    .brand-logo {
        font-family: 'Space Mono', Consolas, monospace;
        font-size: 1.85rem;
        font-weight: 700;
        letter-spacing: -0.03em;
        color: #1E1B4B;
        margin: 0 0 0.9rem 0;
        display: inline-flex;
        align-items: center;
        gap: 0.55rem;
        background: linear-gradient(90deg, #1E1B4B 0%, #4F46E5 25%, #EC4899 50%, #4F46E5 75%, #1E1B4B 100%);
        background-size: 300% 100%;
        -webkit-background-clip: text;
        background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: shimmerText 6s linear infinite;
        transition: transform 0.18s ease, color 0.18s ease, filter 0.25s ease;
        cursor: default;
    }

    .brand-logo::after {
        content: "";
        display: inline-block;
        width: 0.12em;
        height: 1em;
        margin-left: 0.05em;
        background: #4F46E5;
        -webkit-text-fill-color: initial;
        animation: caretBlink 1s steps(1) infinite;
        border-radius: 2px;
    }

    .brand-logo .wrench {
        display: inline-block;
        -webkit-text-fill-color: initial;
        transform-origin: 70% 70%;
        animation: wrenchWobble 3.6s ease-in-out infinite;
    }

    .brand-logo:hover {
        transform: translateY(-2px);
        color: #4F46E5;
        filter: drop-shadow(0 6px 14px rgba(99, 102, 241, 0.45));
    }

    .brand-tag {
        font-size: 0.92rem;
        color: #475569;
        margin: -0.45rem 0 0.9rem 0.1rem;
        letter-spacing: 0.01em;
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

    .analyze-dots {
        display: inline-flex;
        gap: 0.5rem;
        margin-bottom: 0.65rem;
    }

    .analyze-dots span {
        width: 10px;
        height: 10px;
        border-radius: 50%;
        background: #38BDF8;
        animation: pulseDot 1.1s ease-in-out infinite;
    }

    .analyze-dots span:nth-child(2) {
        background: #818CF8;
        animation-delay: 0.18s;
    }

    .analyze-dots span:nth-child(3) {
        background: #F472B6;
        animation-delay: 0.36s;
    }

    .analyze-track {
        width: 100%;
        height: 7px;
        background: #1E293B;
        border-radius: 999px;
        overflow: hidden;
        margin-top: 0.75rem;
    }

    .analyze-bar {
        width: 38%;
        height: 100%;
        border-radius: 999px;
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
        box-shadow: 0 6px 16px rgba(79, 70, 229, 0.20) !important;
    }

    button:active {
        transform: translateY(0) scale(0.97) !important;
    }

    /* Primary CTA: flowing gradient, glow pulse, light sweep */
    button[kind="primary"],
    [data-testid="stBaseButton-primary"] {
        position: relative;
        overflow: hidden;
        border: none !important;
        color: #FFFFFF !important;
        font-weight: 700 !important;
        letter-spacing: 0.02em;
        padding-top: 0.65rem !important;
        padding-bottom: 0.65rem !important;
        background: linear-gradient(120deg, #4F46E5, #7C3AED, #EC4899, #0EA5E9, #4F46E5) !important;
        background-size: 300% 300% !important;
        animation: gradientFlow 6s ease infinite, glowPulse 2.6s ease-in-out infinite;
    }

    button[kind="primary"]::after,
    [data-testid="stBaseButton-primary"]::after {
        content: "";
        position: absolute;
        top: 0;
        left: -70%;
        width: 45%;
        height: 100%;
        background: linear-gradient(100deg, transparent, rgba(255, 255, 255, 0.55), transparent);
        transform: skewX(-22deg);
        animation: buttonShine 3.2s ease-in-out infinite;
        pointer-events: none;
    }

    button[kind="primary"]:hover,
    [data-testid="stBaseButton-primary"]:hover {
        transform: translateY(-3px) scale(1.012) !important;
        box-shadow: 0 14px 34px rgba(124, 58, 237, 0.45) !important;
    }

    /* Secondary buttons (Load sample, popover) */
    button[kind="secondary"],
    [data-testid="stBaseButton-secondary"] {
        border: 1px solid #C7D2FE !important;
        background: linear-gradient(180deg, #FFFFFF, #EEF2FF) !important;
    }

    button[kind="secondary"]:hover,
    [data-testid="stBaseButton-secondary"]:hover {
        border-color: #4F46E5 !important;
        color: #4F46E5 !important;
    }

    /* ---------- Tabs ---------- */
    button[data-baseweb="tab"] {
        transition: color 0.18s ease, background-color 0.18s ease !important;
        border-radius: 8px 8px 0 0 !important;
    }

    button[data-baseweb="tab"]:hover {
        background-color: #EEF2FF !important;
        color: #4F46E5 !important;
    }

    [data-baseweb="tab-highlight"] {
        background: linear-gradient(90deg, #4F46E5, #EC4899) !important;
        height: 3px !important;
        border-radius: 3px !important;
        transition: all 0.35s cubic-bezier(0.2, 0.8, 0.2, 1) !important;
    }

    [data-baseweb="tab-panel"] {
        animation: riseIn 0.55s cubic-bezier(0.2, 0.8, 0.2, 1) both;
    }

    /* ---------- Inputs ---------- */
    .stTextArea textarea {
        font-family: 'Space Mono', Consolas, monospace !important;
        background: linear-gradient(180deg, #0F172A, #1E1B4B) !important;
        color: #E0E7FF !important;
        caret-color: #38BDF8;
        border: 1px solid #312E81 !important;
        border-radius: 12px !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease, transform 0.25s ease !important;
    }

    .stTextArea textarea::placeholder { color: #818CF8; }

    .stTextArea textarea:hover,
    .stTextArea textarea:focus {
        border-color: #4F46E5 !important;
        box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.14), 0 0 26px rgba(99, 102, 241, 0.35) !important;
    }

    .stTextArea textarea:focus { transform: translateY(-1px); }

    [data-baseweb="select"] > div {
        transition: border-color 0.2s ease, box-shadow 0.2s ease, transform 0.2s ease !important;
    }

    [data-baseweb="select"] > div:hover {
        border-color: #4F46E5 !important;
        box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.12) !important;
        transform: translateY(-1px);
    }

    [data-testid="stFileUploaderDropzone"] {
        border: 2px dashed #A5B4FC !important;
        border-radius: 14px !important;
        background: rgba(238, 242, 255, 0.7) !important;
        transition: transform 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease, background 0.25s ease !important;
    }

    [data-testid="stFileUploaderDropzone"]:hover {
        transform: translateY(-3px) scale(1.01);
        border-color: #4F46E5 !important;
        background: rgba(224, 231, 255, 0.95) !important;
        box-shadow: 0 12px 28px rgba(79, 70, 229, 0.20);
    }

    /* Segmented tone selector */
    [data-testid="stSegmentedControl"] button {
        transition: transform 0.2s ease, background 0.25s ease, box-shadow 0.25s ease !important;
    }

    [data-testid="stSegmentedControl"] button[aria-checked="true"],
    [data-testid="stSegmentedControl"] button[aria-pressed="true"],
    [data-testid="stSegmentedControl"] button[kind="segmented_controlActive"] {
        box-shadow: 0 6px 18px rgba(79, 70, 229, 0.30) !important;
    }

    /* ---------- Result card reveal ---------- */
    [data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 14px !important;
        border: 1px solid #C7D2FE !important;
        background: rgba(255, 255, 255, 0.85);
        animation: revealResult 0.95s cubic-bezier(0.2, 0.8, 0.2, 1) both;
        transition: box-shadow 0.3s ease, transform 0.3s ease;
    }

    [data-testid="stVerticalBlockBorderWrapper"]:hover {
        box-shadow: 0 16px 40px rgba(79, 70, 229, 0.18);
    }

    [data-testid="stVerticalBlockBorderWrapper"] pre {
        border-radius: 12px !important;
        border: 1px solid #312E81;
        box-shadow: inset 0 0 24px rgba(99, 102, 241, 0.18);
    }

    [data-testid="stAlert"] {
        border-radius: 12px !important;
        animation: riseIn 0.5s ease both;
    }

    [data-testid="stCaptionContainer"] { opacity: 0.85; }

    /* ---------- Polish ---------- */
    ::selection { background: #6366F1; color: #FFFFFF; }

    ::-webkit-scrollbar { width: 10px; height: 10px; }
    ::-webkit-scrollbar-track { background: #E0E7FF; }
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #6366F1, #EC4899);
        border-radius: 999px;
    }

    :focus-visible { outline: 2px solid #4F46E5; outline-offset: 2px; }

    @media (max-width: 640px) {
        .block-container { padding: 1.1rem 1rem 1.2rem 1rem; }
        .brand-logo { font-size: 1.5rem; }
        .glyph { display: none; }
    }

    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after {
            animation-duration: 0.001ms !important;
            animation-iteration-count: 1 !important;
            transition-duration: 0.001ms !important;
        }
    }
    </style>

    <div class="bg-layer" aria-hidden="true">
        <div class="orb o1"></div>
        <div class="orb o2"></div>
        <div class="orb o3"></div>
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

st.markdown('<div class="brand-logo"><span class="wrench">🛠️</span> CodeRoast &amp; Fixer</div>', unsafe_allow_html=True)
st.markdown('<div class="brand-tag">Paste your bug. Get roasted. Walk away with working code.</div>', unsafe_allow_html=True)

top_left, top_right = st.columns([3, 1], vertical_alignment="bottom")

with top_left:
    tone = st.segmented_control(
        "Feedback tone",
        options=TONE_OPTIONS,
        default="🧐 Senior Dev",
    ) or "🧐 Senior Dev"

with top_right:
    with st.popover("🔑 API Key", use_container_width=True):
        user_key = st.text_input(
            "Custom Gemini API key",
            type="password",
            help="Optional. Leave empty to use the built-in demo key.",
        )
        if default_key and not user_key:
            st.success("Built-in demo key active")

api_key = (user_key or default_key).strip()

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
        height=235,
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

if run:
    if not api_key:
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

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=contents,
            )
            anim_slot.empty()

            with st.container(border=True):
                st.markdown(response.text)

        except Exception as e:
            anim_slot.empty()
            if "429" in str(e) or "RESOURCE_EXHAUSTED" in str(e):
                st.warning("The shared demo quota is busy right now. Wait a minute or enter your own key in API Key.")
            else:
                st.error(f"Something went wrong: {e}")
