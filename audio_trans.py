import streamlit as st
from faster_whisper import WhisperModel
import os
import tempfile    
from datetime import datetime

st.set_page_config(
    page_title="Whisper Transcription App",
    page_icon="🎤",
    layout="wide"
)
@st.cache_resource(show_spinner=False)
def load_whisper_model():
    st.info("Loading Whisper model...")
    model=WhisperModel("medium", device="cpu", compute_type="int8")
    st.success("Whisper model loaded successfully!")
    return model

def transcribe_audio(audio_file, model, filename):
    with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as tmp_file:
        tmp_file.write(audio_file.read())
        tmp_path=tmp_file.name
    try:
        segments,info=model.transcribe(tmp_path, language='en', beam_size=5)
        transcript="".join([segment.text for segment in segments])
        return transcript
    finally:
        os.remove(tmp_path)

