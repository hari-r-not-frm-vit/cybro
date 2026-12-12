import streamlit as st

DICTS = {
    "Kannada": {
        "Home": "ಮುಖಪುಟ",
        "Daily": "ದೈನಂದಿನ",
        "Scanner": "ಸ್ಕ್ಯಾನರ್",
        "Incidents": "ಘಟನೆಗಳು",
        "Inbox Simulator": "ಇನ್ಬಾಕ್ಸ್ ಸಿಮ್ಯುಲೇಟರ್",
        "Password Check": "ಪಾಸ್ವರ್ಡ್ ಪರಿಶೀಲನೆ",
        "Scam Shield": "ಸ್ಕ್ಯಾಮ್ ಶೀಲ್ಡ್",
        "Topics A-Z": "ವಿಷಯಗಳು A-Z",
        "AI Tutor": "AI ಬೋಧಕ",
        "Pledge": "ಪ್ರತಿಜ್ಞೆ",
        "Resources": "ಸಂಪನ್ಮೂಲಗಳು",
        "Quiz": "ರಸಪ್ರಶ್ನೆ",
        "Guides": "ಮಾರ್ಗದರ್ಶಿಗಳು",
        "Report": "ವರದಿ ಮಾಡಿ",
        "Progress": "ಪ್ರಗತಿ",
        "Certificate": "ಪ್ರಮಾಣಪತ್ರ",
        "Logout": "ಲಾಗ್ ಔಟ್",
        "Daily challenge": "ದೈನಂದಿನ ಸವಾಲು",
        "Scam Scanner": "ಸ್ಕ್ಯಾಮ್ ಸ್ಕ್ಯಾನರ್",
        "Inbox Simulator": "ಇನ್ಬಾಕ್ಸ್ ಸಿಮ್ಯುಲೇಟರ್",
        "Password Check": "ಪಾಸ್ವರ್ಡ್ ಪರಿಶೀಲನೆ",
        "Welcome": "ಸ್ವಾಗತ",
        "Search": "ಹುಡುಕು",
        "Category": "ವರ್ಗ",
        "Topics": "ವಿಷಯಗಳು",
        "Mark as read": "ಓದಿದೆ ಎಂದು ಗುರುತಿಸಿ",
        "What it is": "ಅದು ಏನು",
        "Warning signs": "ಎಚ್ಚರಿಕೆಯ ಚಿಹ್ನೆಗಳು",
        "What to do": "ಏನು ಮಾಡಬೇಕು",
        "Submit": "ಸಲ್ಲಿಸು",
        "Next": "ಮುಂದೆ",
        "Previous": "ಹಿಂದೆ",
        "Score": "ಅಂಕ",
        "Correct": "ಸರಿ",
        "Wrong": "ತಪ್ಪು",
        "Start": "ಪ್ರಾರಂಭಿಸು"
    }
}

def t(text):
    lang = st.session_state.get("lang", "English")
    if lang == "English" or not isinstance(text, str):
        return text
    return DICTS.get(lang, {}).get(text, text)
