import streamlit as st
import pyttsx3
import re
import os

st.title("🎙️ Text to Speech Converter")

# Text input
user_text = st.text_area("Enter your text:", height=200)

# Voice choice
voice_choice = st.radio("Choose Voice:", ("Male", "Female"))

# Extra options
rate = st.slider("🕒 Select Speech Speed (words per minute)", 100, 250, 150)
volume = st.slider("🔊 Select Volume", 0.0, 1.0, 0.9)

# Function to clean text for better clarity
def clean_text(text):
    text = re.sub(r"&", "and", text)
    text = re.sub(r"@", "at", text)
    text = re.sub(r"#", "number", text)
    text = re.sub(r"AI", "A I", text)   # Example acronym
    text = re.sub(r"\s+", " ", text)    # Extra spaces remove
    return text.strip()

if st.button("Generate Speech"):
    if user_text.strip() == "":
        st.warning("⚠️ Please enter some text!")
    else:
        # Preprocess text before speaking
        cleaned_text = clean_text(user_text)

        # Initialize pyttsx3 engine (sapi5 = better clarity on Windows)
        engine = pyttsx3.init(driverName='sapi5')
        voices = engine.getProperty('voices')

        if voice_choice == "Male":
            engine.setProperty('voice', voices[0].id)
            filename = "output_male.mp3"
        else:
            if len(voices) > 1:
                engine.setProperty('voice', voices[1].id)
            filename = "output_female.mp3"

        # Apply user options
        engine.setProperty('rate', rate)
        engine.setProperty('volume', volume)

        # Save to file
        engine.save_to_file(cleaned_text, filename)
        engine.runAndWait()

        # Play the audio file
        audio_file = open(filename, "rb")
        audio_bytes = audio_file.read()
        st.audio(audio_bytes, format="audio/mp3")

        st.success(f"✅ Speech generated successfully with {voice_choice} voice!")
