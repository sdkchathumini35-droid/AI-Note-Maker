import os
import sys
import tempfile
import soundfile as sf
import streamlit as st
from faster_whisper import WhisperModel
from streamlit_mic_recorder import mic_recorder

# --- Fix import path for models ---
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(current_dir, "../.."))
if project_root not in sys.path:
    sys.path.append(project_root)

from models.summarizer import summarize_text


# --- Page setup ---
st.set_page_config(page_title="Voice Note | AI Note Maker", page_icon="🎙", layout="centered")
st.title("🎙 Voice Note")
st.write("Record directly from your microphone or upload an audio file to generate AI-powered notes.")


# --- Load Whisper Model ---
@st.cache_resource
def load_whisper_model():
    return WhisperModel("tiny", device="cpu", compute_type="int8")

model = load_whisper_model()


# --- Recording or Upload ---
st.subheader("🎧 Choose your input")
tab1, tab2 = st.tabs(["🎤 Record from Mic", "📁 Upload File"])

audio_bytes = None

# 🎤 Microphone recording
with tab1:
    st.info("Click below to record from your microphone (allow browser mic access).")

    audio = mic_recorder(
        start_prompt="🎙 Start Recording",
        stop_prompt="⏹ Stop Recording",
        just_once=False,
        key="recorder"
    )

    if audio is not None:
        st.audio(audio["bytes"], format="audio/wav")
        audio_bytes = audio["bytes"]

# 📁 File upload
with tab2:
    uploaded_file = st.file_uploader("Upload an audio file", type=["wav", "mp3", "m4a"])
    if uploaded_file:
        audio_bytes = uploaded_file.read()
        st.audio(audio_bytes, format="audio/wav")


# --- Summary length selector ---
length = st.select_slider("Select summary length:", ["Short", "Medium", "Detailed"], "Medium")
config = {"Short": (80, 40), "Medium": (160, 60), "Detailed": (240, 100)}
max_len, min_len = config[length]


# --- Process button ---
if st.button("🧠 Transcribe & Generate Notes", use_container_width=True):
    if not audio_bytes:
        st.warning("⚠️ Please record or upload an audio file first.")
    else:
        with st.spinner("🎙 Transcribing your voice..."):
            try:
                # Save the audio to a temporary file
                with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
                    tmp.write(audio_bytes)
                    tmp.flush()

                # Transcribe
                segments, _ = model.transcribe(tmp.name)
                transcript = " ".join([seg.text for seg in segments])

                st.success("✅ Transcription complete!")
                st.subheader("🗒 Transcribed Text")
                st.text_area("Transcript", transcript, height=200)

                # Summarize
                with st.spinner("📝 Generating Notes..."):
                    notes = summarize_text(transcript, max_tokens=max_len, min_tokens=min_len)

                st.success("✅ Notes generated successfully!")
                st.subheader("🧾 AI Notes")
                st.write(notes)

                # Download option
                st.download_button(
                    label="📥 Download Notes",
                    data=notes,
                    file_name="AI_Note_Maker_VoiceNotes.txt",
                    mime="text/plain"
                )

            except Exception as e:
                st.error(f"❌ Error: {e}")
