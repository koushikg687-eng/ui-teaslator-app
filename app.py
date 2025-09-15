import os
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Streamlit UI
st.set_page_config(page_title="AI Translator", page_icon="🌍", layout="centered")

st.title("🌍 AI Translator")
st.write("Translate text between different languages using OpenAI.")

# User input
text = st.text_area("Enter text to translate:", "")
target_language = st.selectbox(
    "Choose target language:",
    ["French", "Spanish", "German", "Hindi", "Chinese", "Japanese", "Arabic", "English"]
)

if st.button("Translate"):
    if text.strip() == "":
        st.warning("Please enter some text.")
    else:
        with st.spinner("Translating..."):
            try:
                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "system", "content": f"You are a helpful translator. Translate the following text into {target_language}."},
                        {"role": "user", "content": text}
                    ],
                )
                translated_text = response.choices[0].message.content
                st.success(f"**Translation ({target_language}):**")
                st.write(translated_text)
            except Exception as e:
                st.error(f"Translation failed: {str(e)}")
