import streamlit as st
st.title("🎙 Voice Note")
st.info("Upload an audio file (MP3/WAV) to transcribe and generate notes.")

import streamlit as st
from models.summarizer import summarize_text

st.title("➕ Text Note")
text = st.text_area("Paste text or notes:", height=240)
if st.button("Generate Notes"):
    if text.strip():
        with st.spinner("Summarizing..."):
            notes = summarize_text(text)
        st.success("Done!")
        st.subheader("📝 Notes:")
        st.write(notes)
    else:
        st.warning("Please enter some text.")
