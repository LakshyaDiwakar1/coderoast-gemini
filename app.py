import streamlit as st
from google import genai
from PIL import Image

st.set_page_config(page_title="CodeRoast & Fixer", page_icon="🔥", layout="wide")

st.title("🔥 CodeRoast & Fixer")
st.subheader("Paste buggy code or drop a terminal error screenshot—get an honest roast, plain-English diagnosis, and clean fix.")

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
        help="Leave blank to use the built-in demo key, or get a free key at https://google.com",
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

col1, col2 = st.columns(2)

with col1:
    code_input = st.text_area(
        "1. Paste your buggy code:",
        value=st.session_state.sample_code,
        height=230,
        placeholder="Paste broken Python, JavaScript, C++, or Java code here...",
    )

with col2:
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
        with st.spinner("Gemini is analyzing your code & preparing the roast..."):
            try:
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

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=contents,
                )

                st.markdown("---")
                st.markdown(response.text)

            except Exception as e:
                if "429" in str(e) or "RESOURCE_EXHAUSTED" in str(e):
                    st.warning("The shared demo quota is busy right now. Wait a minute or paste your own free Gemini API key in the sidebar.")
                else:
                    st.error(f"Something went wrong: {e}")
