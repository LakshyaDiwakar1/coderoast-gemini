import time
import streamlit as st
from google import genai
from PIL import Image

st.set_page_config(
    page_title="CodeRoast & Fixer — Scroll Studio",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    @keyframes riseIn {
        0% {
            opacity: 0;
            transform: translateY(22px);
        }
        100% {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes wheelOrbit {
        0%, 100% { transform: translateY(0px) rotate(0deg); }
        50% { transform: translateY(-5px) rotate(22deg); }
    }

    @keyframes floatPulse {
        0%, 100% { box-shadow: 0 12px 30px rgba(225, 29, 72, 0.42); }
        50% { box-shadow: 0 16px 38px rgba(225, 29, 72, 0.68); }
    }

    html, body, [class*="css"] {
        scroll-behavior: smooth;
    }

    /* Remove sidebar and toggle completely */
    [data-testid="stSidebar"],
    [data-testid="collapsedControl"] {
        display: none !important;
    }

    .stApp {
        background-color: #0B0C0F;
        background-image:
            radial-gradient(circle at 16% 18%, rgba(225, 29, 72, 0.16) 0%, transparent 42%),
            radial-gradient(circle at 84% 48%, rgba(56, 189, 248, 0.14) 0%, transparent 44%),
            radial-gradient(circle at 48% 86%, rgba(245, 158, 11, 0.10) 0%, transparent 46%);
        background-attachment: fixed;
        background-size: cover;
        color: #E5E7EB;
    }

    .block-container {
        max-width: 820px;
        padding-top: 1.5rem;
        padding-bottom: 7.5rem;
    }

    /* Full-height parallax scroll stages */
    .stage-welcome {
        min-height: 82vh;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        text-align: center;
        padding: 3rem 2rem;
        margin-bottom: 3rem;
        border-radius: 16px;
        border: 1px solid #2A2F3A;
        background-image:
            linear-gradient(165deg, rgba(16, 18, 24, 0.84), rgba(10, 11, 15, 0.94)),
            radial-gradient(circle at 30% 28%, rgba(225, 29, 72, 0.34), transparent 46%),
            radial-gradient(circle at 72% 72%, rgba(14, 165, 233, 0.28), transparent 48%);
        background-attachment: fixed;
        background-size: cover;
        box-shadow: 0 24px 60px rgba(0, 0, 0, 0.55);
        animation: riseIn 0.65s ease-out both;
    }

    .stage-banner {
        min-height: 44vh;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        text-align: center;
        padding: 2.6rem 1.8rem;
        margin: 4rem 0 1.4rem 0;
        border-radius: 14px;
        border: 1px solid #292E39;
        background-image:
            linear-gradient(145deg, rgba(18, 20, 26, 0.88), rgba(11, 12, 16, 0.94)),
            radial-gradient(circle at 76% 42%, rgba(225, 29, 72, 0.28), transparent 50%);
        background-attachment: fixed;
        background-size: cover;
    }

    .wheel-row {
        display: inline-flex;
        gap: 0.65rem;
        margin-bottom: 1.1rem;
        animation: wheelOrbit 5s ease-in-out infinite;
    }

    .wheel {
        width: 16px;
        height: 16px;
        border-radius: 50%;
        box-shadow: 0 0 12px rgba(255, 255, 255, 0.24);
    }

    .w-lift { background: conic-gradient(#EF4444, #F59E0B, #10B981, #3B82F6, #EF4444); }
    .w-gamma { background: conic-gradient(#3B82F6, #8B5CF6, #EC4899, #F59E0B, #3B82F6); }
    .w-gain { background: conic-gradient(#10B981, #06B6D4, #3B82F6, #FACC15, #10B981); }

    .stage-step {
        font-size: 0.74rem;
        font-weight: 700;
        letter-spacing: 0.18em;
        text-transform: uppercase;
        color: #FB7185;
        margin-bottom: 0.55rem;
    }

    .stage-title {
        font-size: clamp(2rem, 4.4vw, 3.1rem);
        font-weight: 800;
        letter-spacing: -0.03em;
        color: #F9FAFB;
        margin: 0 0 0.7rem 0;
        line-height: 1.12;
    }

    .stage-subtitle {
        max-width: 560px;
        font-size: 1rem;
        color: #CBD5E1;
        margin: 0 0 1.4rem 0;
    }

    .next-link {
        display: inline-block;
        padding: 0.45rem 1rem;
        border-radius: 999px;
        border: 1px solid #3F4756;
        background-color: rgba(23, 26, 33, 0.88);
        color: #F3F4F6 !important;
        text-decoration: none !important;
        font-size: 0.75rem;
        letter-spacing: 0.1em;
        text-transform: uppercase;
        transition: border-color 0.2s ease, transform 0.2s ease;
    }

    .next-link:hover {
        border-color: #E11D48;
        transform: translateY(2px);
    }

    .mode-card {
        background-color: rgba(21, 24, 31, 0.94);
        border: 1px solid #2D3340;
        border-radius: 10px;
        padding: 1rem 1.25rem;
        margin-bottom: 0.65rem;
        transition: border-color 0.2s ease, transform 0.2s ease;
    }

    .mode-card-active {
        border-color: #E11D48;
        box-shadow: 0 0 0 1px rgba(225, 29, 72, 0.35);
        transform: translateX(4px);
    }

    .mode-name {
        font-size: 1rem;
        font-weight: 700;
        color: #F9FAFB;
        margin-bottom: 0.2rem;
    }

    .mode-desc {
        font-size: 0.88rem;
        color: #9CA3AF;
        margin: 0;
    }

    .stTextArea textarea,
    [data-testid="stFileUploader"] section {
        background-color: #0E1015 !important;
        color: #F3F4F6 !important;
        border: 1px solid #2E3440 !important;
        border-radius: 10px !important;
        font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace !important;
    }

    .stTextArea textarea:focus {
        border-color: #E11D48 !important;
        box-shadow: 0 0 0 2px rgba(225, 29, 72, 0.28) !important;
    }

    /* Floating hover button pinned to bottom-right corner */
    .stButton:has(button[kind="primary"]) {
        position: fixed !important;
        right: 26px !important;
        bottom: 26px !important;
        z-index: 9999 !important;
        width: auto !important;
    }

    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #E11D48 0%, #BE123C 100%) !important;
        color: #FFFFFF !important;
        border: 1px solid #FDA4AF !important;
        border-radius: 999px !important;
        padding: 0.85rem 1.65rem !important;
        font-weight: 700 !important;
        letter-spacing: 0.03em !important;
        animation: floatPulse 2.8s ease-in-out infinite;
        transition: transform 0.22s ease, filter 0.22s ease !important;
    }

    .stButton > button[kind="primary"]:hover {
        transform: translateY(-4px) scale(1.04) !important;
        filter: brightness(1.08);
    }

    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #F59E0B 0%, #E11D48 55%, #38BDF8 100%) !important;
        border-radius: 999px !important;
    }

    .grade-deck {
        background-color: rgba(21, 24, 30, 0.96);
        border: 1px solid #333A47;
        border-top: 3px solid #E11D48;
        border-radius: 12px;
        padding: 1.5rem 1.75rem;
        margin-top: 1.4rem;
        box-shadow: 0 16px 38px rgba(0, 0, 0, 0.45);
        animation: riseIn 0.5s ease-out both;
    }

    #MainMenu, footer {
        visibility: hidden;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

ROAST_MODES = [
    ("Polite Mentor 😊", "Calm, encouraging walkthroughs that gently explain every bug."),
    ("Honest Senior Dev 🧐", "Direct code-review feedback focused on edge cases and clean habits."),
    ("Gordon Ramsay Mode 🤬", "Blunt, dramatic kitchen-style critique paired with exact working fixes."),
]

if "sample_code" not in st.session_state:
    st.session_state.sample_code = ""
if "roast_level" not in st.session_state:
    st.session_state.roast_level = "Gordon Ramsay Mode 🤬"

try:
    default_key = st.secrets.get("GEMINI_API_KEY", "")
except Exception:
    default_key = ""

# Stage 1: Welcome
st.markdown(
    """
    <section class="stage-welcome">
        <div class="wheel-row" title="Lift • Gamma • Gain">
            <span class="wheel w-lift"></span>
            <span class="wheel w-gamma"></span>
            <span class="wheel w-gain"></span>
        </div>
        <div class="stage-step">01 / Welcome</div>
        <h1 class="stage-title">Welcome to CodeRoast &amp; Fixer</h1>
        <p class="stage-subtitle">
            Scroll down step by step: choose your roast persona, drop your broken code or terminal frame, and tap the floating button to check it.
        </p>
        <a class="next-link" href="#roast-modes">Scroll to Roast Modes ↓</a>
    </section>
    """,
    unsafe_allow_html=True,
)

# Stage 2: Roast modes
st.markdown(
    """
    <div id="roast-modes"></div>
    <section class="stage-banner">
        <div class="stage-step">02 / Choose Your Tone</div>
        <h2 class="stage-title" style="font-size: 2.2rem;">Pick a Roast Mode</h2>
        <p class="stage-subtitle">Select how harshly Gemini 3.5 Flash-Lite should grade your code before you scroll to the editor.</p>
        <a class="next-link" href="#paste-code">Scroll to Paste Code ↓</a>
    </section>
    """,
    unsafe_allow_html=True,
)

for label, desc in ROAST_MODES:
    is_active = st.session_state.roast_level == label
    active_cls = "mode-card mode-card-active" if is_active else "mode-card"
    st.markdown(
        f"""
        <div class="{active_cls}">
            <div class="mode-name">{label}</div>
            <p class="mode-desc">{desc}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    btn_text = f"Selected: {label}" if is_active else f"Use {label}"
    if st.button(btn_text, key=f"mode_{label}", use_container_width=True):
        st.session_state.roast_level = label
        st.rerun()

with st.expander("Optional: Custom Gemini API Key"):
    user_api_key = st.text_input(
        "Gemini API Key",
        type="password",
        help="Leave blank to use the built-in studio demo key.",
    )
    if default_key and not user_api_key:
        st.caption("Built-in studio demo key is active.")

api_key = (user_api_key or default_key).strip()

# Stage 3: Single stacked code input & optional screenshot
st.markdown(
    """
    <div id="paste-code"></div>
    <section class="stage-banner">
        <div class="stage-step">03 / Source Input</div>
        <h2 class="stage-title" style="font-size: 2.2rem;">Paste Your Code Below</h2>
        <p class="stage-subtitle">Drop broken Python, C++, JavaScript, or Java code—or attach a terminal screenshot underneath—then click the floating button in the bottom-right corner.</p>
    </section>
    """,
    unsafe_allow_html=True,
)

if st.button("Load Sample Buggy Code", use_container_width=True):
    st.session_state.sample_code = """def calculate_average(numbers):
    total = 0
    for i in range(len(numbers) + 1):
        total += numbers[i]
    return total / len(numbers)

print(calculate_average([]))"""

code_input = st.text_area(
    "Paste your buggy code",
    value=st.session_state.sample_code,
    height=250,
    placeholder="Paste broken Python, JavaScript, C++, or Java code here...",
)

error_image = st.file_uploader(
    "Optional: Upload a terminal error screenshot (PNG / JPG)",
    type=["png", "jpg", "jpeg"],
)
if error_image:
    st.image(Image.open(error_image), caption="Loaded Terminal Frame", use_container_width=True)

st.caption("Do not paste passwords or private company code • Active mode: " + st.session_state.roast_level)

# Floating bottom-right action button
check_clicked = st.button("Check & Roast Code 🔥", type="primary")

if check_clicked:
    if not api_key:
        st.error("Open 'Optional: Custom Gemini API Key' in Section 02 and paste your key first.")
    elif not code_input.strip() and not error_image:
        st.warning("Click 'Load Sample Buggy Code' above or upload a terminal screenshot first.")
    else:
        progress_bar = st.progress(0, text="Starting code inspection...")
        try:
            time.sleep(0.16)
            progress_bar.progress(28, text=f"Sending code in {st.session_state.roast_level}...")
            client = genai.Client(api_key=api_key)

            prompt = f"""
            You are an expert software engineer reviewing a developer's buggy code or error screenshot.
            Adopt this persona/tone: {st.session_state.roast_level}.

            Analyze the provided code and/or screenshot and format your response clearly with these exact sections:
            1. **🏆 Code Cleanliness Score:** Give a score out of 10 with a 1-sentence punchy verdict.
            2. **🔥 The Roast:** A short, funny, accurate critique of what went wrong (matching the requested tone).
            3. **🔍 What Actually Broke (Plain English):** Clearly explain the root cause of the bug or error.
            4. **✅ Fixed & Optimized Code:** Provide the complete, working, clean version of the code in a properly formatted code block.
            5. **💡 Pro Tip:** One best practice to prevent this bug in the future.
            """

            contents = [prompt]
            if code_input.strip():
                contents.append(f"Here is the user's code:\n```\n{code_input}\n```")
            if error_image:
                contents.append(Image.open(error_image))

            progress_bar.progress(68, text="Grading code quality and rendering fix...")
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=contents,
            )

            progress_bar.progress(100, text="Render complete.")
            time.sleep(0.22)
            progress_bar.empty()

            st.markdown('<div class="grade-deck">', unsafe_allow_html=True)
            st.markdown(response.text)
            st.markdown("</div>", unsafe_allow_html=True)

        except Exception as e:
            progress_bar.empty()
            if "429" in str(e) or "RESOURCE_EXHAUSTED" in str(e):
                st.warning("The shared demo quota is busy right now. Wait a minute or enter your own key in Section 02.")
            else:
                st.error(f"Something went wrong: {e}")
