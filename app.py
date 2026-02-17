import streamlit as st
from gtts import gTTS
import io
from deep_translator import GoogleTranslator

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="Burmese TTS",
    page_icon="🇲🇲",
    layout="centered"
)

# --- CUSTOM STYLING ---
st.markdown(
    """
    <style>
    .stApp {
        background-color: #F5F5DC;  /* beige background */
        color: #0000FF;  /* blue text */
    }
    h1, h2, h3 {
        color: #0000FF;
        text-align: center;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --- APP HEADER ---
st.title("🇲🇲 Burmese TTS Translator")

# --- INPUT ---
text_en = st.text_area("Enter English text:")

# --- PLAY BUTTON ---
if st.button("Play Burmese TTS"):
    if not text_en.strip():
        st.warning("Please enter some text!")
    else:
        with st.spinner("Translating and generating speech..."):
            try:
                # Translate English → Burmese
                translation = GoogleTranslator(
                    source='en',
                    target='my'
                ).translate(text_en)

                st.success("Translation complete!")
                st.text_area("Burmese Translation:", translation, height=120)

                # Convert Burmese text to speech
                tts = gTTS(text=translation, lang='my')
                fp = io.BytesIO()
                tts.write_to_fp(fp)
                fp.seek(0)

                # Play audio
                st.audio(fp, format="audio/mp3")

                # Optional download button
                st.download_button(
                    label="Download Audio",
                    data=fp,
                    file_name="burmese_tts.mp3",
                    mime="audio/mp3"
                )

            except Exception as e:
                st.error(f"Error: {e}")
#python -m streamlit run app.py