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

    .block-container {
        background: rgba(255, 255, 255, 0.90);
        backdrop-filter: blur(8px);
        border: 1px solid #CBD5E1;
        border-radius: 16px;
        padding: 1.5rem 1.8rem 1.6rem 1.8rem;
        margin-top: 1.25rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 14px 36px rgba(15, 23, 42, 0.10);
    }

    .lang-badge {
        display: flex;
        align-items: center;
        gap: 0.55rem;
        padding: 0.48rem 0.75rem;
        background: #F8FAFC;
        border: 1px solid #CBD5E1;
        border-radius: 10px;
        font-weight: 600;
        color: #0F172A;
        font-size: 0.92rem;
        transition: transform 0.18s ease, border-color 0.18s ease;
    }

    .lang-badge:hover {
        transform: translateY(-2px);
        border-color: #4F46E5;
    }

    .lang-badge img {
        width: 24px;
        height: 24px;
        object-fit: contain;
    }

    .analyze-stage {
        background: #0F172A;
        color: #F8FAFC;
        border: 1px solid #4F46E5;
        border-radius: 14px;
        padding: 1.35rem 1.5rem;
        margin: 0.9rem 0;
        text-align: center;
        box-shadow: 0 12px 28px rgba(79, 70, 229, 0.25);
    }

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
        animation: scanSweep 1.25s ease-in-out infinite;
    }

    button {
        transition: transform 0.18s ease, box-shadow 0.18s ease, border-color 0.18s ease !important;
    }

    button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 16px rgba(79, 70, 229, 0.20) !important;
    }

    button[data-baseweb="tab"] {
        transition: color 0.18s ease, background-color 0.18s ease !important;
        border-radius: 8px 8px 0 0 !important;
    }

    button[data-baseweb="tab"]:hover {
        background-color: #EEF2FF !important;
        color: #4F46E5 !important;
    }

    .stTextArea textarea {
        transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
    }

    .stTextArea textarea:hover,
    .stTextArea textarea:focus {
        border-color: #4F46E5 !important;
        box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.14) !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

LANGUAGES = {
    "Python": {
        "logo": "https://jsdelivr.net",
        "sample": """def calculate_average(numbers):
    total = 0
    for i in range(len(numbers) + 1):
        total += numbers[i]
    return total / len(numbers)

print(calculate_average([]))""",
    },
    "Java": {
        "logo": "https://jsdelivr.net",
        "sample": """public class Main {
    public static void main(String[] args) {
        String name = null;
        if (name == "admin") {
            System.out.println(name.length());
        }
    }
}""",
    },
    "C": {
        "logo": "https://jsdelivr.net",
        "sample": """#include <stdio.h>

int main() {
    int nums[3] = {10, 20, 30};
    for (int i = 0; i <= 3; i++) {
        printf("%d\\n", nums[i]);
    }
    return 0;
}""",
    },
    "C++": {
        "logo": "https://jsdelivr.net",
        "sample": """#include <iostream>
using namespace std;

int main() {
    int arr[4] = {10, 20, 30, 40};
    for (int i = 0; i < 4; i++) {
        arr[i] = arr[i + 1];
    }
    arr[3] = 10;
    for (int i = 0; i < 4; i++) cout << arr[i] << " ";
}""",
    },
    "MySQL": {
        "logo": "https://jsdelivr.net",
        "sample": """SELECT department, COUNT(*)
FROM employees
WHERE COUNT(*) > 5
GROUP department;""",
    },
    "PostgreSQL": {
        "logo": "https://jsdelivr.net",
        "sample": """SELECT u.name, o.total
FROM users u
JOIN orders o ON u.id = o.user_id
WHERE o.status = "paid"
LIMIT 10 OFFSET -2;""",
    },
    "JavaScript": {
        "logo": "https://jsdelivr.net",
        "sample": """async function getUser(id) {
    const res = fetch("https://example.com" + id);
    const data = res.json();
    return data.name.toUpperCase();
}
console.log(getUser(1));""",
    },
    "Other": {
        "logo": "https://jsdelivr.net",
        "sample": """// Paste any language (Go, Rust, PHP, TypeScript, Bash, etc.)""",
    },
}

TONE_OPTIONS = [
    "😊 Polite Mentor",
    "🧐 Senior Dev",
    "🤬 Gordon Ramsay",
]

if "selected_lang" not in st.session_state:
    st.session_state.selected_lang = "Python"
if "code_box" not in st.session_state:
    st.session_state.code_box = LANGUAGES["Python"]["sample"]

try:
    default_key = st.secrets.get("GEMINI_API_KEY", "")
except Exception:
    default_key = ""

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
    lang_col, badge_col, load_col = st.columns([2.2, 1.5, 1.1], vertical_alignment="bottom")

    with lang_col:
        chosen_lang = st.selectbox(
            "Language",
            list(LANGUAGES.keys()),
            index=list(LANGUAGES.keys()).index(st.session_state.selected_lang),
            label_visibility="collapsed",
        )
        st.session_state.selected_lang = chosen_lang

    with badge_col:
        logo_url = LANGUAGES[chosen_lang]["logo"]
        st.markdown(
            f'<div class="lang-badge"><img src="{logo_url}" alt="{chosen_lang} logo" /><span>{chosen_lang}</span></div>',
            unsafe_allow_html=True,
        )

    with load_col:
        if st.button("Load sample", use_container_width=True):
            st.session_state.code_box = LANGUAGES[chosen_lang]["sample"]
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
