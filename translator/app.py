import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import speech_recognition as sr
import tempfile
import os

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="Multilingual Translator",
    layout="wide"
)

st.title("🌍 Multilingual Translator App")

# ---------------- Language Map ----------------
LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Marathi": "mr",
    "French": "fr",
    "Spanish": "es",
    "German": "de"
}

# ---------------- Tabs ----------------
tab1, tab2, tab3 = st.tabs([
    "📝 Text → Text",
    "🔊 Text → Speech",
    "🎙️ Speech → Speech"
])

# =================================================
# 📝 TEXT → TEXT
# =================================================
with tab1:
    st.subheader("Text to Text Translation")

    text = st.text_area("Enter text")
    src = st.selectbox("Source Language", LANGUAGES.keys())
    tgt = st.selectbox("Target Language", LANGUAGES.keys())

    if st.button("Translate"):
        if text.strip():
            translated = GoogleTranslator(
                source=LANGUAGES[src],
                target=LANGUAGES[tgt]
            ).translate(text)

            st.success(translated)
        else:
            st.warning("Please enter some text.")

# =================================================
# 🔊 TEXT → SPEECH
# =================================================
with tab2:
    st.subheader("Text to Speech")

    tts_text = st.text_area("Enter text for speech")
    lang = st.selectbox("Select Language", LANGUAGES.keys())

    if st.button("Convert to Speech"):
        if tts_text.strip():
            tts = gTTS(text=tts_text, lang=LANGUAGES[lang])
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
                tts.save(fp.name)
                st.audio(fp.name)

                with open(fp.name, "rb") as f:
                    st.download_button(
                        "Download Audio",
                        data=f,
                        file_name="speech.mp3",
                        mime="audio/mpeg"
                    )
        else:
            st.warning("Please enter text.")

# =================================================
# 🎙️ SPEECH → SPEECH
# =================================================
with tab3:
    st.subheader("Speech to Speech Translation")

    audio_file = st.file_uploader(
        "Upload WAV Audio File",
        type=["wav"]
    )

    target_lang = st.selectbox(
        "Translate To",
        LANGUAGES.keys()
    )

    if st.button("Convert Speech"):
        if audio_file:
            recognizer = sr.Recognizer()

            with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as temp:
                temp.write(audio_file.read())
                temp_path = temp.name

            with sr.AudioFile(temp_path) as source:
                audio_data = recognizer.record(source)

            try:
                recognized_text = recognizer.recognize_google(audio_data)
                st.write("📝 Recognized Text:", recognized_text)

                translated_text = GoogleTranslator(
                    source="auto",
                    target=LANGUAGES[target_lang]
                ).translate(recognized_text)

                st.write("🌍 Translated Text:", translated_text)

                tts = gTTS(
                    text=translated_text,
                    lang=LANGUAGES[target_lang]
                )
                out_audio = "translated_speech.mp3"
                tts.save(out_audio)

                st.audio(out_audio)

            except Exception as e:
                st.error("Could not process audio. Try a clearer recording.")

        else:
            st.warning("Please upload an audio file.")
