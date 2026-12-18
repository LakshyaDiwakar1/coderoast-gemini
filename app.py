import streamlit as st
from google import genai
from PIL import Image

st.set_page_config(
    page_title="CodeRoast & Fixer",
    page_icon="🛠️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

SAMPLES = {
    "Python (loop + zero division)": """def calculate_average(numbers):
    total = 0
    for i in range(len(numbers) + 1):
        total += numbers[i]
    return total / len(numbers)

print(calculate_average([]))""",
    "C++ (off-by-one array shift)": """#include <iostream>
using namespace std;

int main() {
    int arr[4] = {10, 20, 30, 40};
    for (int i = 0; i < 4; i++) {
        arr[i] = arr[i + 1];
    }
    arr[3] = 10;
    for (int i = 0; i < 4; i++) cout << arr[i] << " ";
}""",
    "JavaScript (async bug)": """async function getUser(id) {
    const res = fetch("https://example.com" + id);
    const data = res.json();
    return data.name.toUpperCase();
}
console.log(getUser(1));""",
}

if "code_box" not in st.session_state:
    st.session_state.code_box = SAMPLES["Python (loop + zero division)"]

try:
    default_key = st.secrets.get("GEMINI_API_KEY", "")
except Exception:
    default_key = ""

st.title("CodeRoast & Fixer")
st.caption("Paste broken code or drop a terminal screenshot to get a score, roast, root-cause note, and clean fix.")

# Clean top bar: tone selector + optional API key popover
top_left, top_right = st.columns([3, 1], vertical_alignment="bottom")

with top_left:
    tone = st.segmented_control(
        "Feedback tone",
        options=["Polite Mentor", "Senior Dev", "Gordon Ramsay"],
        default="Senior Dev",
    ) or "Senior Dev"

with top_right:
    with st.popover("API Key", use_container_width=True):
        user_key = st.text_input(
            "Custom Gemini API key",
            type="password",
            help="Optional. Leave empty to use the built-in demo key.",
        )
        if default_key and not user_key:
            st.success("Built-in demo key active")

api_key = (user_key or default_key).strip()

# Native tabs instead of stacked scroll banners or side-by-side clutter
tab_code, tab_image = st.tabs(["Paste Code", "Error Screenshot"])

with tab_code:
    sample_col, load_col = st.columns([3, 1], vertical_alignment="bottom")
    with sample_col:
        chosen_sample = st.selectbox("Sample bug", list(SAMPLES.keys()), label_visibility="collapsed")
    with load_col:
        if st.button("Load sample", use_container_width=True):
            st.session_state.code_box = SAMPLES[chosen_sample]
            st.rerun()

    code_input = st.text_area(
        "Your code",
        key="code_box",
        height=230,
        label_visibility="collapsed",
        placeholder="Paste buggy Python, C++, JavaScript, or Java code here...",
    )

with tab_image:
    error_image = st.file_uploader(
        "Upload a PNG or JPG screenshot of your terminal error",
        type=["png", "jpg", "jpeg"],
    )
    if error_image:
        st.image(Image.open(error_image), use_container_width=True)

run = st.button("Analyze & Fix", type="primary", use_container_width=True)
st.caption("Do not paste passwords or private company code. Powered by Gemini 3.5 Flash-Lite.")

if run:
    if not api_key:
        st.error("Open the API Key button above and paste a Gemini API key first.")
    elif not code_input.strip() and not error_image:
        st.warning("Paste some code or upload an error screenshot first.")
    else:
        with st.status("Reviewing your submission...", expanded=True) as status:
            try:
                st.write("Connecting to Gemini 3.5 Flash-Lite...")
                client = genai.Client(api_key=api_key)

                prompt = f"""
                You are an expert software engineer reviewing a developer's buggy code or error screenshot.
                Adopt this persona/tone: {tone}.

                Format your response cleanly with these sections:
                1. **Code Cleanliness Score:** Score out of 10 with a one-line verdict.
                2. **The Roast:** Short, sharp, funny critique matching the requested tone.
                3. **What Actually Broke:** Clear plain-English explanation of the root cause.
                4. **Fixed Code:** Complete working version inside a fenced code block.
                5. **Pro Tip:** One practical habit to prevent this bug next time.
                """

                contents = [prompt]
                if code_input.strip():
                    contents.append(f"User code:\n```\n{code_input}\n```")
                if error_image:
                    contents.append(Image.open(error_image))

                st.write(f"Generating review in {tone} mode...")
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=contents,
                )
                status.update(label="Review complete", state="complete", expanded=False)

                with st.container(border=True):
                    st.markdown(response.text)

            except Exception as e:
                status.update(label="Request failed", state="error", expanded=False)
                if "429" in str(e) or "RESOURCE_EXHAUSTED" in str(e):
                    st.warning("The shared demo quota is busy right now. Wait a minute or enter your own key in API Key.")
                else:
                    st.error(f"Something went wrong: {e}")
