# app.py
import streamlit as st
from textblob import TextBlob

# --- Basic bad word filter ---
BAD_WORDS = ["badword1", "badword2", "stupid", "hate"]  # sample; keep short

def is_safe(text):
    text_lower = text.lower()
    return not any(bad in text_lower for bad in BAD_WORDS)

def analyze_mood(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > 0.2:
        emoji, mood = "😀", "Sounds happy!"
    elif polarity < -0.2:
        emoji, mood = "😞", "Sounds sad."
    else:
        emoji, mood = "😐", "Sounds neutral."

    return emoji, mood

def show_teacher_mode():
    st.markdown("### Teacher Mode: How it works 🧩")
    st.write("""
    1. User types a sentence.  
    2. The app checks for safety (no bad words).  
    3. It measures polarity using TextBlob.  
    4. It maps the score to 😀, 😐, or 😞.  
    """)

# --- Streamlit UI ---
st.set_page_config(page_title="Mood2Emoji", page_icon="😀")

st.title("🧠 Mood2Emoji — Kid-Safe Text Mood Detector")

text_input = st.text_area("Type a short sentence:", "")

teacher_mode = st.checkbox("Teacher Mode")

if st.button("Detect Mood"):
    if not text_input.strip():
        st.warning("Please type something first!")
    elif not is_safe(text_input):
        st.error("That sentence may not be appropriate. Try again with kind words!")
    else:
        emoji, mood = analyze_mood(text_input)
        st.markdown(f"### {emoji} {mood}")

if teacher_mode:
    show_teacher_mode()

st.markdown("---")
st.caption("Built for learners (ages 12–16) to explore how computers understand emotion in text.")
