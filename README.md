# 🧠 Mood2Emoji — Kid-Safe Text Mood Detector

## Overview
Mood2Emoji is a small, classroom-friendly web app that shows how computers can detect emotions in text.
Students aged **12–16** can type a short sentence and see a kid-safe emoji — 😀 (happy), 😐 (neutral), or 😞 (sad) — along with a short explanation.

This project is written in **Python** using **Streamlit** and **TextBlob**, and is designed for simplicity and safety in educational settings.

## Features
- 📝 Input box for short sentences
- 😀 Emoji with a simple mood explanation
- 🧹 Filters for unsafe or inappropriate language (basic)
- 🧑‍🏫 Optional Teacher Mode that explains how the app works
- ⚡ Lightweight and easy to run locally

---

## Setup & Run Instructions

These instructions show a cross-platform approach; use the section that matches your OS (Windows / macOS / Linux). The examples below include a PowerShell-friendly command for Windows.

### 1) Clone the repository (optional)
```bash
git clone https://github.com/yourusername/firstname-lastname-mood2emoji.git
cd firstname-lastname-mood2emoji
```

### 2) Create a virtual environment (recommended)
Windows (PowerShell):
```powershell
python -m venv .venv
# Activate
. .\.venv\Scripts\Activate.ps1
# If activation is blocked, run:
# Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force; . .\.venv\Scripts\Activate.ps1
```

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3) Install dependencies
```bash
pip install -r requirements.txt
```

### 4) Run the app
This project uses Streamlit. Start the app with:
```bash
streamlit run app.py
```

Streamlit will print a local URL (usually http://localhost:8501) — open that in your browser.

---

## How it works (high level)
1. User enters a short sentence.
2. The app applies a simple content filter to catch unsafe words.
3. It computes sentiment polarity (via TextBlob).
4. The polarity is mapped to one of three categories: happy / neutral / sad.
5. The UI shows an emoji and a kid-appropriate explanation. In Teacher Mode, the app may display extra details about the steps.

## Educational purpose & learning outcomes
This app is meant for classroom demos and short workshops (about 60 minutes). Students will learn:
- Basic sentiment classification and polarity
- How to build an interactive web tool with Python and Streamlit
- Why safety filters and age-appropriate content matter in educational AI

By the end of the activity, students should be able to:
- Explain how simple sentiment detection works
- Run and modify the app with new example sentences
- Understand limitations of simple approaches (sarcasm, slang, short text)

## Known limitations
- TextBlob (lexicon-based) may misinterpret sarcasm or slang
- Filtering is basic and not a replacement for full moderation systems
- Designed for short, simple sentences only

## Repository contents
| File | Description |
| --- | --- |
| `app.py` | Main Streamlit application |
| `requirements.txt` | Project dependencies |
| `README.md` | This documentation |

## License
This project is intended for educational use. Add a license file (e.g., `LICENSE` with the MIT license) if you plan to publish or share widely.

## Contact
If you have questions or suggestions, please open an issue in the repository or contact the maintainer.

---