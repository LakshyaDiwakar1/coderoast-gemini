
import time
import streamlit as st
from google import genai
from PIL import Image

st.set_page_config(
    page_title="CodeRoast & Fixer — Code, refined.",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ============================================================
# DESIGN SYSTEM
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Inter:wght@400;500;600;700;800;900&display=swap');

:root {
    --ink: #171719;
    --muted: #77777d;
    --paper: #f5f5f7;
    --white: #ffffff;
    --line: rgba(20,20,24,.10);
    --accent: #fa5b45;
    --accent2: #ff9b45;
}

html {
    scroll-behavior: smooth;
    scroll-padding-top: 90px;
}

body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

.stApp {
    background: var(--paper);
    color: var(--ink);
}

[data-testid="stSidebar"],
[data-testid="collapsedControl"] {
    display: none !important;
}

#MainMenu, footer {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background: rgba(245,245,247,.78);
}

.block-container {
    max-width: 1180px;
    padding: 0 2.2rem 7rem;
}

/* NAVIGATION */

.topbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1.5rem;
    padding: 1.15rem 0;
    border-bottom: 1px solid var(--line);
    margin-bottom: 2.2rem;
}

.brand {
    color: var(--ink);
    text-decoration: none !important;
    font-size: .98rem;
    font-weight: 800;
    letter-spacing: -.045em;
}

.brand-mark {
    display: inline-grid;
    place-items: center;
    width: 27px;
    height: 27px;
    margin-right: .5rem;
    border-radius: 9px;
    color: #fff;
    background: linear-gradient(135deg,#ff684d,#e63e38);
    font-size: .78rem;
    vertical-align: -2px;
    box-shadow: 0 4px 12px rgba(239,82,65,.22);
}

.navlinks {
    display: flex;
    gap: 1.5rem;
    align-items: center;
}

.navlinks a {
    color: #66666d !important;
    text-decoration: none !important;
    font-size: .78rem;
    font-weight: 600;
    transition: color .2s ease;
}

.navlinks a:hover {
    color: var(--accent) !important;
}

.nav-pill {
    color: #fff !important;
    background: var(--ink);
    border-radius: 999px;
    padding: .55rem .95rem;
}

/* HERO */

.hero {
    position: relative;
    overflow: hidden;
    min-height: 590px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    padding: 5.2rem 2rem 4.2rem;
    border-radius: 28px;
    color: #fff;
    background:
        radial-gradient(ellipse at 50% 105%,rgba(255,105,63,.42),transparent 38%),
        radial-gradient(ellipse at 18% 18%,rgba(104,94,255,.26),transparent 35%),
        radial-gradient(ellipse at 85% 25%,rgba(255,164,79,.18),transparent 30%),
        linear-gradient(145deg,#111115 5%,#1a1a21 54%,#101014 100%);
    box-shadow: 0 28px 70px rgba(25,22,28,.14);
    animation: fadeUp .75s ease both;
}

.hero:before,
.hero:after {
    content: '';
    position: absolute;
    pointer-events: none;
    border-radius: 50%;
}

.hero:before {
    width: 520px;
    height: 520px;
    right: -220px;
    top: -300px;
    border: 1px solid rgba(255,255,255,.12);
    box-shadow: 0 0 0 42px rgba(255,255,255,.018),
                0 0 0 86px rgba(255,255,255,.014);
}

.hero:after {
    width: 360px;
    height: 360px;
    left: -190px;
    bottom: -260px;
    border: 1px solid rgba(255,255,255,.10);
    box-shadow: 0 0 0 36px rgba(255,255,255,.018),
                0 0 0 74px rgba(255,255,255,.012);
}

.eyebrow {
    position: relative;
    z-index: 1;
    color: #ff9b7f;
    font-size: .72rem;
    font-weight: 800;
    letter-spacing: .19em;
    text-transform: uppercase;
    margin-bottom: 1.2rem;
}

.hero h1 {
    position: relative;
    z-index: 1;
    max-width: 900px;
    margin: 0;
    color: #fff;
    font-size: clamp(3.1rem,8vw,6.7rem);
    line-height: .98;
    letter-spacing: -.085em;
    font-weight: 800;
}

.hero h1 span {
    display: block;
    background: linear-gradient(95deg,#fff 10%,#ffb39a 48%,#ff704e 86%);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
}

.hero-copy {
    position: relative;
    z-index: 1;
    max-width: 590px;
    margin: 1.5rem auto 0;
    color: #bcbcc5;
    font-size: 1.03rem;
    line-height: 1.7;
}

.hero-cta {
    position: relative;
    z-index: 1;
    display: inline-flex;
    align-items: center;
    gap: .55rem;
    margin-top: 2rem;
    padding: .82rem 1.25rem;
    border-radius: 999px;
    color: #171719 !important;
    background: #fff;
    text-decoration: none !important;
    font-size: .84rem;
    font-weight: 750;
    transition: transform .2s ease,box-shadow .2s ease;
    box-shadow: 0 8px 28px rgba(0,0,0,.18);
}

.hero-cta:hover {
    transform: translateY(-3px);
    box-shadow: 0 14px 34px rgba(0,0,0,.25);
}

.hero-note {
    position: relative;
    z-index: 1;
    margin-top: 1rem;
    color: #85858f;
    font-size: .72rem;
}

/* CODE PREVIEW */

.preview-wrap {
    position: relative;
    z-index: 1;
    width: min(720px,94%);
    margin: 3.2rem auto 0;
}

.preview-window {
    overflow: hidden;
    text-align: left;
    border-radius: 15px;
    border: 1px solid rgba(255,255,255,.16);
    background: rgba(18,18,23,.78);
    backdrop-filter: blur(18px);
    box-shadow: 0 25px 70px rgba(0,0,0,.42);
    transform: perspective(1000px) rotateX(3deg);
}

.window-bar {
    display: flex;
    align-items: center;
    gap: 6px;
    padding: 12px 15px;
    border-bottom: 1px solid rgba(255,255,255,.09);
}

.dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #ff665b;
}

.dot:nth-child(2) { background: #f6bd4f; }
.dot:nth-child(3) { background: #53c66b; }

.window-label {
    margin-left: auto;
    color: #777783;
    font: 10px 'DM Mono',monospace;
    letter-spacing: .08em;
}

.code-lines {
    display: grid;
    grid-template-columns: 34px 1fr;
    padding: 13px 18px 16px;
    color: #d5d5df;
    font: 11px/1.9 'DM Mono',monospace;
}

.line-numbers {
    color: #60606c;
    text-align: right;
    padding-right: 14px;
    user-select: none;
}

.code-accent { color: #ff9b7f; }
.code-blue { color: #9bbcff; }
.code-green { color: #9bdaa7; }

.scanline {
    height: 2px;
    margin: 0 18px 14px;
    background: linear-gradient(90deg,transparent,#ff795d,#ffc17c,transparent);
    opacity: .9;
    box-shadow: 0 0 18px rgba(255,117,84,.65);
}

/* CONTENT SECTIONS */

.section-kicker {
    color: #ed624d;
    font-size: .7rem;
    font-weight: 800;
    letter-spacing: .17em;
    text-transform: uppercase;
    margin-bottom: .8rem;
}

.section-title {
    color: var(--ink);
    font-size: clamp(2rem,4.5vw,3.5rem);
    font-weight: 800;
    letter-spacing: -.07em;
    line-height: 1.05;
    margin: 0 0 .8rem;
}

.section-copy {
    color: var(--muted);
    font-size: .98rem;
    line-height: 1.75;
    max-width: 650px;
}

.section-head {
    padding: 5.8rem 0 2rem;
}

.feature-grid {
    display: grid;
    grid-template-columns: repeat(3,1fr);
    gap: 14px;
    margin: 1.7rem 0 0;
}

.feature {
    min-height: 180px;
    padding: 1.35rem;
    border-radius: 18px;
    background: #fff;
    border: 1px solid rgba(20,20,24,.06);
    box-shadow: 0 8px 28px rgba(20,20,24,.035);
    transition: transform .25s ease,box-shadow .25s ease;
}

.feature:hover {
    transform: translateY(-5px);
    box-shadow: 0 16px 38px rgba(20,20,24,.08);
}

.feature-icon {
    font-size: 1.45rem;
    margin-bottom: 1.1rem;
}

.feature h3 {
    margin: 0 0 .4rem;
    color: var(--ink);
    font-size: .98rem;
    letter-spacing: -.025em;
}

.feature p {
    margin: 0;
    color: #77777e;
    font-size: .82rem;
    line-height: 1.6;
}

.stage-divider {
    height: 1px;
    background: var(--line);
    margin: 4.5rem 0 0;
}

/* ROAST MODES */

.mode-card {
    padding: 1.2rem 1.25rem;
    margin: .55rem 0 .35rem;
    border: 1px solid rgba(20,20,24,.09);
    border-radius: 15px;
    background: rgba(255,255,255,.78);
    transition: all .2s ease;
}

.mode-card-active {
    border-color: rgba(245,91,69,.7);
    background: #fff7f4;
    box-shadow: 0 0 0 3px rgba(250,91,69,.09),
                0 10px 25px rgba(30,20,15,.04);
}

.mode-name {
    color: #19191c;
    font-size: .96rem;
    font-weight: 750;
    margin-bottom: .3rem;
}

.mode-desc {
    color: #77777e;
    font-size: .81rem;
    line-height: 1.5;
    margin: 0;
}

/* INPUTS */

.stTextArea label,
.stFileUploader label,
.stTextInput label {
    color: #25252a !important;
    font-weight: 700 !important;
    font-size: .86rem !important;
}

.stTextArea textarea,
.stTextInput input {
    background: #fff !important;
    color: #202026 !important;
    border: 1px solid #dedee3 !important;
    border-radius: 13px !important;
    font-family: 'DM Mono',monospace !important;
    font-size: .82rem !important;
    box-shadow: 0 2px 8px rgba(20,20,24,.025) !important;
}

.stTextArea textarea:focus,
.stTextInput input:focus {
    border-color: #f07862 !important;
    box-shadow: 0 0 0 3px rgba(250,91,69,.12) !important;
}

[data-testid="stFileUploader"] section {
    background: #fff !important;
    border: 1px dashed #c9c9d0 !important;
    border-radius: 14px !important;
    color: #5d5d65 !important;
}

[data-testid="stFileUploader"] section:hover {
    border-color: #f07862 !important;
}

/* BUTTONS */

.stButton > button {
    border-radius: 999px !important;
    border: 1px solid #d8d8de !important;
    background: #fff !important;
    color: #242429 !important;
    font-weight: 700 !important;
    font-size: .82rem !important;
    padding: .62rem 1rem !important;
    transition: all .2s ease !important;
}

.stButton > button:hover {
    border-color: #f07862 !important;
    color: #d84f3e !important;
    transform: translateY(-1px);
}

.stButton > button[kind="primary"] {
    color: #fff !important;
    border: 0 !important;
    background: linear-gradient(105deg,#fa674e,#e7473f) !important;
    box-shadow: 0 9px 22px rgba(231,71,63,.23) !important;
}

.stButton > button[kind="primary"]:hover {
    color: #fff !important;
    filter: brightness(1.06);
    box-shadow: 0 13px 28px rgba(231,71,63,.3) !important;
    transform: translateY(-2px);
}

.stButton:has(button[kind="primary"]) {
    position: fixed !important;
    right: 28px !important;
    bottom: 24px !important;
    z-index: 9999 !important;
    width: auto !important;
}

.stButton:has(button[kind="primary"]) button {
    padding: .9rem 1.35rem !important;
}

.stProgress > div > div > div > div {
    background: linear-gradient(90deg,#ff9c65,#f05245) !important;
    border-radius: 99px;
}

[data-testid="stExpander"] {
    background: rgba(255,255,255,.72);
    border: 1px solid var(--line);
    border-radius: 14px;
}

[data-testid="stExpander"] summary {
    color: #33333a;
    font-weight: 650;
}

/* RESULTS */

.result-shell {
    background: #fff;
    border: 1px solid rgba(20,20,24,.08);
    border-radius: 20px;
    padding: 1.5rem 1.7rem;
    margin-top: 1.4rem;
    box-shadow: 0 18px 48px rgba(20,20,24,.07);
}

.result-topline {
    color: #e85d49;
    font-size: .68rem;
    font-weight: 800;
    letter-spacing: .16em;
    text-transform: uppercase;
    margin-bottom: .8rem;
}

.footnote {
    color: #96969d;
    font-size: .72rem;
    text-align: center;
    padding: 3rem 0 0;
}

/* ANIMATIONS */

@keyframes fadeUp {
    from {
        opacity: 0;
        transform: translateY(18px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* MOBILE */

@media (max-width:760px) {
    .block-container {
        padding: 0 1rem 6rem;
    }

    .topbar {
        margin-bottom: 1rem;
    }

    .navlinks {
        gap: .8rem;
    }

    .navlinks a {
        font-size: .68rem;
    }

    .navlinks a:nth-child(2) {
        display: none;
    }

    .hero {
        min-height: 560px;
        padding: 4rem 1.1rem 2.8rem;
        border-radius: 20px;
    }

    .hero h1 {
        font-size: clamp(3rem,14vw,5rem);
    }

    .hero-copy {
        font-size: .9rem;
    }

    .preview-wrap {
        width: 100%;
        margin-top: 2.5rem;
    }

    .code-lines {
        font-size: 9px;
    }

    .section-head {
        padding: 4.2rem 0 1.5rem;
    }

    .feature-grid {
        grid-template-columns: 1fr;
    }

    .stButton:has(button[kind="primary"]) {
        right: 14px !important;
        bottom: 14px !important;
    }
}

@media (prefers-reduced-motion:reduce) {
    *,*::before,*::after {
        scroll-behavior: auto !important;
        animation-duration: .01ms !important;
        transition-duration: .01ms !important;
    }
}
</style>
""", unsafe_allow_html=True)


# ============================================================
# APP SETTINGS
# ============================================================

ROAST_MODES = [
    (
        "Polite Mentor 😊",
        "Calm, encouraging walkthroughs that gently explain every bug."
    ),
    (
        "Honest Senior Dev 🧐",
        "Direct code-review feedback focused on edge cases and clean habits."
    ),
    (
        "Gordon Ramsay Mode 🤬",
        "Blunt, dramatic kitchen-style critique paired with exact working fixes."
    ),
]

if "sample_code" not in st.session_state:
    st.session_state.sample_code = ""

if "roast_level" not in st.session_state:
    st.session_state.roast_level = "Gordon Ramsay Mode 🤬"

try:
    default_key = st.secrets.get("GEMINI_API_KEY", "")
except Exception:
    default_key = ""


# ============================================================
# NAVIGATION
# ============================================================

st.markdown("""
<nav class="topbar">
    <a class="brand" href="#top">
        <span class="brand-mark">CR</span>
        CodeRoast
        <span style="font-weight:500;color:#888">&amp; Fixer</span>
    </a>

    <div class="navlinks">
        <a href="#how-it-works">How it works</a>
        <a href="#roast-modes">Roast modes</a>
        <a class="nav-pill" href="#workspace">Try it out</a>
    </div>
</nav>

<div id="top"></div>
""", unsafe_allow_html=True)


# ============================================================
# HERO SECTION
# ============================================================

st.markdown("""
<section class="hero">

    <div class="eyebrow">
        YOUR CODE. UNDER THE SPOTLIGHT.
    </div>

    <h1>
        Find the bug.
        <span>Fix the code.</span>
    </h1>

    <p class="hero-copy">
        Meet your brutally helpful coding companion.
        Drop in a snippet or an error screenshot, get a clear
        explanation, and leave with cleaner, working code.
    </p>

    <a class="hero-cta" href="#workspace">
        Start debugging <span>↘</span>
    </a>

    <div class="hero-note">
        Powered by Gemini · Built for curious developers
    </div>

    <div class="preview-wrap">
        <div class="preview-window">

            <div class="window-bar">
                <span class="dot"></span>
                <span class="dot"></span>
                <span class="dot"></span>
                <span class="window-label">
                    BUG_REPORT.PY · INSPECTION
                </span>
            </div>

            <div class="code-lines">
                <div class="line-numbers">
                    01<br>02<br>03<br>04<br>05<br>06
                </div>

                <div>
                    <span class="code-blue">def</span>
                    <span class="code-accent">find_the_bug</span>(code):<br>

                    &nbsp;&nbsp;review =
                    <span class="code-green">"deep inspection"</span><br>

                    &nbsp;&nbsp;root_cause = inspect(code)<br>

                    &nbsp;&nbsp;fixed_code = repair(root_cause)<br>

                    &nbsp;&nbsp;<span class="code-blue">return</span>
                    clean_result(fixed_code)<br>

                    <span class="code-green">
                        # Less guessing. More building.
                    </span>
                </div>
            </div>

            <div class="scanline"></div>
        </div>
    </div>

</section>
""", unsafe_allow_html=True)


# ============================================================
# PRODUCT OVERVIEW
# ============================================================

st.markdown("""
<section id="how-it-works" class="section-head">

    <div class="section-kicker">
        A SMARTER DEBUGGING FLOW
    </div>

    <h2 class="section-title">
        From confusing error<br>
        to clear next step.
    </h2>

    <p class="section-copy">
        No endless searching through forums. Get a practical
        code review that explains what happened, shows the fix,
        and gives you one useful habit to carry forward.
    </p>

    <div class="feature-grid">

        <article class="feature">
            <div class="feature-icon">⌘</div>
            <h3>Bring your code</h3>
            <p>
                Paste Python, C++, JavaScript, Java,
                or attach a screenshot of the error.
            </p>
        </article>

        <article class="feature">
            <div class="feature-icon">◎</div>
            <h3>Choose your reviewer</h3>
            <p>
                Pick a gentle mentor, a direct senior
                developer, or a dramatic roast.
            </p>
        </article>

        <article class="feature">
            <div class="feature-icon">✳</div>
            <h3>Understand the fix</h3>
            <p>
                Get the root cause, corrected code,
                a cleanliness score, and a practical tip.
            </p>
        </article>

    </div>
</section>

<div class="stage-divider"></div>

<div id="roast-modes" class="section-head">

    <div class="section-kicker">
        01 / PICK YOUR PERSPECTIVE
    </div>

    <h2 class="section-title">
        Three reviewers.<br>
        One better codebase.
    </h2>

    <p class="section-copy">
        Choose the kind of feedback you want.
        The analysis stays focused on finding the actual
        issue and helping you understand it.
    </p>

</div>
""", unsafe_allow_html=True)


# ============================================================
# ROAST MODE SELECTION
# ============================================================

for label, desc in ROAST_MODES:

    is_active = st.session_state.roast_level == label

    active_cls = (
        "mode-card mode-card-active"
        if is_active else "mode-card"
    )

    st.markdown(
        f"""
        <div class="{active_cls}">
            <div class="mode-name">{label}</div>
            <p class="mode-desc">{desc}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    btn_text = (
        f"Selected · {label}"
        if is_active
        else f"Choose {label}"
    )

    if st.button(
        btn_text,
        key=f"mode_{label}",
        use_container_width=True
    ):
        st.session_state.roast_level = label
        st.rerun()


# ============================================================
# GEMINI API SETTINGS
# ============================================================

with st.expander("Advanced settings · Gemini API key"):

    user_api_key = st.text_input(
        "Gemini API Key",
        type="password",
        help="Leave blank to use the key configured by the app owner, if available.",
    )

    if default_key and not user_api_key:
        st.caption("A configured app key is available.")

api_key = (user_api_key or default_key).strip()


# ============================================================
# CODE WORKSPACE
# ============================================================

st.markdown("""
<div class="stage-divider"></div>

<section id="workspace" class="section-head">

    <div class="section-kicker">
        02 / THE WORKSPACE
    </div>

    <h2 class="section-title">
        Show us what<br>
        isn't working.
    </h2>

    <p class="section-copy">
        Paste the code that is giving you trouble.
        If the error is easier to show than explain,
        add a terminal screenshot too.
    </p>

</section>
""", unsafe_allow_html=True)


# ============================================================
# SAMPLE CODE
# ============================================================

if st.button("Load a sample bug"):

    st.session_state.sample_code = """def calculate_average(numbers):
    total = 0
    for i in range(len(numbers) + 1):
        total += numbers[i]
    return total / len(numbers)

print(calculate_average([]))"""

    st.rerun()


# ============================================================
# CODE INPUT
# ============================================================

code_input = st.text_area(
    "Your code",
    value=st.session_state.sample_code,
    height=285,
    placeholder="Paste your Python, C++, JavaScript, or Java code here...",
)


# ============================================================
# SCREENSHOT UPLOAD
# ============================================================

error_image = st.file_uploader(
    "Add an error screenshot (optional)",
    type=["png", "jpg", "jpeg"],
    help="Upload a PNG or JPG showing the error message or terminal output.",
)

if error_image:

    try:
        st.image(
            Image.open(error_image),
            caption="Screenshot attached for review",
            use_container_width=True,
        )
    except Exception:
        st.error("Unable to read this image. Please upload another PNG or JPG.")


st.caption(
    f"Review style: {st.session_state.roast_level}  ·  "
    "Avoid pasting passwords, API keys, or private company code."
)


# ============================================================
# ANALYZE BUTTON
# ============================================================

check_clicked = st.button(
    "Inspect my code  →",
    type="primary",
)


# ============================================================
# GEMINI AI ANALYSIS
# ============================================================

if check_clicked:

    if not api_key:

        st.error(
            "Add a Gemini API key in Advanced settings before starting the review."
        )

    elif not code_input.strip() and not error_image:

        st.warning(
            "Paste a code snippet or attach an error screenshot first."
        )

    else:

        progress_bar = st.progress(
            0,
            text="Preparing your code review..."
        )

        try:

            time.sleep(0.12)

            progress_bar.progress(
                25,
                text=f"Reviewing in {st.session_state.roast_level}..."
            )

            client = genai.Client(api_key=api_key)

            prompt = f"""
You are an expert software engineer reviewing a developer's
buggy code or error screenshot.

Adopt this persona/tone:
{st.session_state.roast_level}

Analyze the provided code and/or screenshot.

Format your response with these exact sections:

1. 🏆 Code Cleanliness Score:
Give a score out of 10 with a one-sentence verdict.

2. 🔥 The Roast:
A short, funny, accurate critique of what went wrong,
matching the requested tone.

3. 🔍 What Actually Broke (Plain English):
Clearly explain the root cause of the bug or error.
Make the explanation beginner-friendly.

4. ✅ Fixed & Optimized Code:
Provide the complete, working, clean version of the code
in a properly formatted code block.
Preserve the original programming language.

5. 💡 Pro Tip:
Give one useful best practice to prevent this bug in the future.

Be technically accurate. Do not invent errors that are not present.
If the provided information is insufficient, explain what is missing.
"""

            contents = [prompt]

            if code_input.strip():

                contents.append(
                    f"Here is the user's code:\n"
                    f"```\n{code_input}\n```"
                )

            if error_image:

                error_image.seek(0)

                contents.append(
                    Image.open(error_image).copy()
                )

            progress_bar.progress(
                68,
                text="Finding the root cause and preparing the fix..."
            )

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=contents,
            )

            progress_bar.progress(
                100,
                text="Your review is ready."
            )

            time.sleep(0.15)
            progress_bar.empty()

            st.markdown(
                '<div class="result-shell">'
                '<div class="result-topline">YOUR CODE REVIEW</div>',
                unsafe_allow_html=True,
            )

            st.markdown(response.text)

            st.markdown(
                "</div>",
                unsafe_allow_html=True,
            )

        except Exception as e:

            progress_bar.empty()

            if "429" in str(e) or "RESOURCE_EXHAUSTED" in str(e):

                st.warning(
                    "The Gemini quota is busy right now. "
                    "Wait a little and try again, or use your own API key."
                )

            else:

                st.error(f"Something went wrong: {e}")


# ============================================================
# FOOTER
# ============================================================

st.markdown("""
<div class="footnote">
    CodeRoast &amp; Fixer · Built to make debugging a little less painful.
</div>
""", unsafe_allow_html=True)
