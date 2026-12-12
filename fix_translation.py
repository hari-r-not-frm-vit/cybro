import re
from pathlib import Path

# 1. Create the new translate.py
print("Updating frontend/translate.py...")
translate_code = '''import streamlit as st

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
'''
Path("frontend/translate.py").write_text(translate_code, encoding="utf-8")

# 2. Update app.py
print("Updating app.py...")
app_path = Path("app.py")
app_code = app_path.read_text(encoding="utf-8")

if "st.selectbox" not in app_code:
    app_code = app_code.replace(
        'st.sidebar.markdown("### 🛡️ CYBRO")',
        'st.sidebar.markdown("### 🛡️ CYBRO")\n    if "lang" not in st.session_state:\n        st.session_state.lang = "English"\n    st.sidebar.selectbox("Language", ["English", "Kannada"], key="lang")'
    )

# Wrap st.Page titles
app_code = re.sub(r'title="([^"]+)"', lambda m: f'title=t("{m.group(1)}")' if not m.group(1).startswith("t(") else m.group(0), app_code)
# Wrap sidebar buttons
app_code = re.sub(r'st\.sidebar\.button\("([^"]+)"', lambda m: f'st.sidebar.button(t("{m.group(1)}")' if not m.group(1).startswith("t(") else m.group(0), app_code)
app_path.write_text(app_code, encoding="utf-8")

# 3. Update views
print("Updating files in views/...")
for path in Path("views").glob("*.py"):
    code = path.read_text(encoding="utf-8")
    if "from frontend.translate import t" not in code:
        code = "from frontend.translate import t\n" + code
    
    # Wrap standard text outputs
    code = re.sub(r'st\.(header|subheader|title|write|info|warning|error|success)\("([^"]+)"\)', 
                  lambda m: f'st.{m.group(1)}(t("{m.group(2)}"))' if not m.group(2).startswith("{") else m.group(0), 
                  code)
    
    # Wrap labels
    code = re.sub(r'label="([^"]+)"', 
                  lambda m: f'label=t("{m.group(1)}")' if not m.group(1).startswith("t(") else m.group(0), 
                  code)
                  
    path.write_text(code, encoding="utf-8")

print("✅ Done! All files updated.")
