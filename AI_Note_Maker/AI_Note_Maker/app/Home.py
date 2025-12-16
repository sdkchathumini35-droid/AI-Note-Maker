import streamlit as st

# --- Page setup ---
st.set_page_config(page_title="AI Note Maker", page_icon="📝", layout="centered")

# --- Custom CSS styling (for gradient UI and buttons) ---
st.markdown("""
    <style>
    /* Background gradient */
    .stApp {
        background: linear-gradient(160deg, #7B61FF, #5AC8FA);
        color: white;
        font-family: 'Poppins', sans-serif;
    }

    /* Center main content */
    .main-container {
        text-align: center;
        padding-top: 120px;
    }

    /* Title */
    h1 {
        font-weight: 700;
        font-size: 2.8em;
        margin-bottom: 0.2em;
    }

    /* Subtitle */
    p.subtitle {
        font-size: 1.1em;
        margin-bottom: 2em;
        color: #EAEAEA;
    }

    /* Buttons */
    .stButton>button {
        width: 220px;
        height: 50px;
        border-radius: 10px;
        border: none;
        color: #fff;
        background-color: #5C4EFF;
        font-size: 1.1em;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
    }

    .stButton>button:hover {
        transform: scale(1.05);
        background-color: #4831D4 !important;
    }

    /* Column spacing */
    .block-container {
        padding-top: 0 !important;
    }
    </style>
""", unsafe_allow_html=True)

# --- Main Content ---
st.markdown("<div class='main-container'>", unsafe_allow_html=True)
st.markdown("<h1>AI Note Maker</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Capture your thoughts with voice or text, powered by AI.</p>", unsafe_allow_html=True)

# --- Buttons in columns ---
col1, col2 = st.columns(2, gap="large")

with col1:
    if st.button("🎙 Voice Note"):
        st.switch_page("pages/1_Voice_Note.py")

with col2:
    if st.button("➕ Text Note"):
        st.switch_page("pages/2_Text_Note.py")

st.markdown("</div>", unsafe_allow_html=True)
