import time
import streamlit as st
from google import genai
from PIL import Image

st.set_page_config(
    page_title="CodeRoast & Fixer",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# White & sky-blue theme with smooth fade-up, floating badge, and shimmer animations
st.markdown(
    """
    <style>
    @keyframes fadeSlideUp {
        0% {
            opacity: 0;
            transform: translateY(14px);
        }
        100% {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes skyGradientFlow {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    @keyframes softFloat {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-4px); }
    }

    html, body, [class*="css"] {
        scroll-behavior: smooth;
    }

    .stApp {
        background: linear-gradient(180deg, #FFFFFF 0%, #F0F9FF 55%, #FFFFFF 100%);
        color: #0F172A;
    }

    section[data-testid="stSidebar"] {
        background-color: #F0F9FF;
        border-right: 1px solid #BAE6FD;
    }

    .hero-card {
        background: linear-gradient(120deg, #FFFFFF, #E0F2FE, #BAE6FD, #F0F9FF);
        background-size: 240% 240%;
        animation: skyGradientFlow 9s ease infinite, fadeSlideUp 0.6s ease-out both;
        border: 1px solid #BAE6FD;
        border-radius: 18px;
        padding: 1.6rem 1.8rem;
        margin-bottom: 1.25rem;
        box-shadow: 0 10px 28px rgba(14, 165, 233, 0.12);
    }

    .hero-badge {
        display: inline-block;
        background-color: #0284C7;
        color: #FFFFFF;
        font-size: 0.76rem;
        font-weight: 600;
        letter-spacing: 0.04em;
        padding: 0.28rem 0.72rem;
        border-radius: 999px;
        margin-bottom: 0.65rem;
        animation: softFloat 3s ease-in-out infinite;
    }

    .hero-title {
        color: #0C4A6E;
        font-size: 2rem;
        font-weight: 800;
        margin: 0 0 0.35rem 0;
        line-height: 1.2;
    }

    .hero-subtitle {
        color: #334155;
        font-size: 1rem;
        margin: 0;
    }

    .stTextArea textarea,
    [data-testid="stFileUploader"] section {
        background-color: #FFFFFF !important;
        border: 1.5px solid #BAE6FD !important;
        border-radius: 12px !important;
        transition: border-color 0.25s ease, box-shadow 0.25s ease !important;
    }

    .stTextArea textarea:focus {
        border-color: #0284C7 !important;
        box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.28) !important;
    }

    .stButton > button[kind="primary"] {
        background: linear-gradient(90deg, #0EA5E9, #0284C7) !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.65rem 1.2rem !important;
        font-weight: 600 !important;
        box-shadow: 0 6px 18px rgba(2, 132, 199, 0.25) !important;
        transition: transform 0.2s ease, box-shadow 0.2s ease !important;
    }

    .stButton > button[kind="primary"]:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 10px 24px rgba(2, 132, 199, 0.35) !important;
    }

    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #38BDF8, #0284C7) !important;
        border-radius: 999px !important;
        transition: width 0.35s ease !important;
    }

    .result-card {
        background-color: #FFFFFF;
        border: 1px solid #BAE6FD;
        border-left: 5px solid #0EA5E9;
        border-radius: 14px;
        padding: 1.35rem 1.6rem;
        margin-top: 0.75rem;
        box-shadow: 0 8px 24px rgba(14, 165, 233, 0.09);
        animation: fadeSlideUp 0.55s ease-out both;
    }

    #MainMenu, footer {
        visibility: hidden;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero-card">
        <div class="hero-badge">GEMINI 3.5 FLASH-LITE • MULTIMODAL DEBUGGER</div>
        <h1 class="hero-title">🔥 CodeRoast &amp; Fixer</h1>
        <p class="hero-subtitle">
            Paste buggy code or drop a terminal error screenshot for an honest roast, plain-English diagnosis, and clean fix.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

if "sample_code" not in st.session_state:
    st.session_state.sample_code = ""

try:
    default_key = st.secrets.get("GEMINI_API_KEY", "")
except Exception:
    default_key = ""

with st.sidebar:
    st.header("⚙️ Settings")
    user_api_key = st.text_input(
        "Optional: Use Your Own Gemini API Key",
        type="password",
        help="Leave blank to use the built-in demo key, or create a free key in Google AI Studio.",
    )
    api_key = (user_api_key or default_key).strip()
    if default_key and not user_api_key:
        st.success("Built-in demo key active — ready to test!")

    roast_level = st.select_slider(
        "Roast Intensity",
        options=["Polite Mentor 😊", "Honest Senior Dev 🧐", "Gordon Ramsay Mode 🤬"],
        value="Gordon Ramsay Mode 🤬",
    )
    st.markdown("---")
    if st.button("🧪 Load Sample Buggy Code", use_container_width=True):
        st.session_state.sample_code = """def calculate_average(numbers):
    total = 0
    for i in range(len(numbers) + 1):
        total += numbers[i]
    return total / len(numbers)

print(calculate_average([]))"""
    st.markdown("---")
    st.caption("Do not paste passwords or private company code.")
    st.caption("Built with Google Gemini 3.5 Flash-Lite for MLH Hack Day")

col1, col2 = st.columns(2, gap="large")

with col1:
    with st.container(border=True):
        code_input = st.text_area(
            "1. Paste your buggy code:",
            value=st.session_state.sample_code,
            height=230,
            placeholder="Paste broken Python, JavaScript, C++, or Java code here...",
        )

with col2:
    with st.container(border=True):
        error_image = st.file_uploader(
            "2. Or upload a screenshot of your terminal error:",
            type=["png", "jpg", "jpeg"],
        )
        if error_image:
            img = Image.open(error_image)
            st.image(img, caption="Uploaded Error Screenshot", use_container_width=True)

if st.button("Roast & Fix My Code 🚀", type="primary", use_container_width=True):
    if not api_key:
        st.error("👈 Paste your Gemini API key in the left sidebar first!")
    elif not code_input.strip() and not error_image:
        st.warning("Click 'Load Sample Buggy Code' in the sidebar or upload an error screenshot first!")
    else:
        progress_bar = st.progress(0, text="Starting code inspection...")
        try:
            time.sleep(0.18)
            progress_bar.progress(25, text="Connecting to Gemini 3.5 Flash-Lite...")
            client = genai.Client(api_key=api_key)

            prompt = f"""
            You are an expert software engineer reviewing a developer's buggy code or error screenshot.
            Adopt this persona/tone: {roast_level}.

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

            progress_bar.progress(60, text="Analyzing bugs and writing your roast...")
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=contents,
            )

            progress_bar.progress(100, text="Done! Serving your roast and fix...")
            time.sleep(0.25)
            progress_bar.empty()

            st.markdown('<div class="result-card">', unsafe_allow_html=True)
            st.markdown(response.text)
            st.markdown("</div>", unsafe_allow_html=True)

        except Exception as e:
            progress_bar.empty()
            if "429" in str(e) or "RESOURCE_EXHAUSTED" in str(e):
                st.warning("The shared demo quota is busy right now. Wait a minute or paste your own free Gemini API key in the sidebar.")
            else:
                st.error(f"Something went wrong: {e}")
