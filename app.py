# ==========================================================
# AI Symphony Studio
# app.py
# PART 1
# ==========================================================

import os
import streamlit as st

from ai_music import AIMusicGenerator

# ------------------------------------------
# Create Output Folder
# ------------------------------------------

os.makedirs(
    "output/music",
    exist_ok=True
)

# ------------------------------------------
# Create Generator Object
# ------------------------------------------

generator = AIMusicGenerator()

# ------------------------------------------
# Streamlit Page Settings
# ------------------------------------------

st.set_page_config(

    page_title="AI Symphony Studio",

    page_icon="🎼",

    layout="wide"

)

# ------------------------------------------
# Title
# ------------------------------------------

st.title("🎼 AI Symphony Studio")

st.subheader(

    "Offline AI Music Generator"

)

st.markdown("---")
# ==========================================================
# User Controls
# ==========================================================

left_col, right_col = st.columns(2)

with left_col:

    mood = st.selectbox(

        "🎭 Select Mood",

        generator.get_moods()

    )

    instrument = st.selectbox(

        "🎹 Select Instrument",

        generator.get_instruments()

    )

with right_col:

    tempo = st.slider(

        "⚡ Tempo (BPM)",

        min_value=60,

        max_value=180,

        value=120,

        step=5

    )

    total_notes = st.slider(

        "🎵 Number of Notes",

        min_value=20,

        max_value=100,

        value=50,

        step=5

    )

st.markdown("---")

generate = st.button(

    "🎼 Generate Music",

    use_container_width=True

)
# ==========================================================
# Generate Music
# ==========================================================

if generate:

    with st.spinner("Generating AI Music..."):

        music_file = generator.generate_music(

            mood=mood,

            instrument=instrument,

            tempo=tempo,

            total_notes=total_notes

        )

    st.success("✅ Music Generated Successfully!")

    st.balloons()

    with open(music_file, "rb") as file:

        st.download_button(

            label="⬇ Download MIDI File",

            data=file,

            file_name="AI_Symphony_Studio.mid",

            mime="audio/midi",

            use_container_width=True

        )

    st.markdown("---")

    st.subheader("🎼 Music Information")

    st.write(f"**Mood:** {mood}")

    st.write(f"**Instrument:** {instrument}")

    st.write(f"**Tempo:** {tempo} BPM")

    st.write(f"**Total Notes:** {total_notes}")

st.markdown("---")

st.caption("🎵 AI Symphony Studio | Offline AI Music Generator | No API Key Required")