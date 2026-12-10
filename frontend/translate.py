# frontend/translate.py
# Dictionary mapping English UI text to Kannada
T = {
    "Scam Scanner": "ಸ್ಕ್ಯಾಮ್ ಸ್ಕ್ಯಾನರ್",
    "Inbox Simulator": "ಇನ್ಬಾಕ್ಸ್ ಸಿಮ್ಯುಲೇಟರ್",
    "Password Check": "ಪಾಸ್ವರ್ಡ್ ಪರೀಕ್ಷೆ",
    "India Scam Shield": "ಭಾರತ ಸ್ಕ್ಯಾಮ್ ಶೀಲ್ಡ್",
    "Quiz": "ಕ್ವಿಜ್",
    "Report Fraud": "ವಂಚನೆ ವರದಿ ಮಾಡಿ",
    "Awareness Topics": "ಜಾಗೃತಿ ವಿಷಯಗಳು",
    "Daily Challenge": "ದೈನಂದಿನ ಸವಾಲು",
    "Guides": "ಮಾರ್ಗದರ್ಶಿಗಳು",
    "Progress": "ಪ್ರಗತಿ",
    "Certificate": "ಪ್ರಮಾಣಪತ್ರ",
    "News": "ಸುದ್ದಿ",
    "Pledge": "ಪ್ರತಿಜ್ಞೆ",
    "Resources": "ಸಂಪನ್ಮೂಲಗಳು",
    "Tutor": "ಬೋಧಕ",
    "Home": "ಮುಖಪುಟ",
    "Paste text": "ಪಠ್ಯ ಅಂಟಿಸಿ",
    "Upload screenshot": "ಸ್ಕ್ರೀನ್ಶಾಟ್ ಅಪ್ಲೋಡ್ ಮಾಡಿ",
    "Analyze": "ವಿಶ್ಲೇಷಿಸಿ",
    "Read and analyze": "ಓದಿ ಮತ್ತು ವಿಶ್ಲೇಷಿಸಿ",
    "Search": "ಹುಡುಕಿ",
    "Category": "ವರ್ಗ",
    "All": "ಎಲ್ಲಾ",
    "Mark as read": "ಓದಿದೆ ಎಂದು ಗುರುತಿಸಿ",
    "Risk score": "ಅಪಾಯದ ಅಂಕ",
    "Message": "ಸಂದೇಶ",
    "Links are never opened. Nothing you submit is stored.": "ಲಿಂಕ್‌ಗಳನ್ನು ಎಂದಿಗೂ ತೆರೆಯಲಾಗುವುದಿಲ್ಲ. ನೀವು ಸಲ್ಲಿಸಿದ ಯಾವುದನ್ನೂ ಸಂಗ್ರಹಿಸಲಾಗುವುದಿಲ್ಲ.",
    "Guest mode: progress is lost when the tab closes.": "ಅತಿಥಿ ಮೋಡ್: ಟ್ಯಾಬ್ ಮುಚ್ಚಿದಾಗ ಪ್ರಗತಿ ಕಳೆದುಹೋಗುತ್ತದೆ.",
    "Pick a tool and start": "ಒಂದು ಸಾಧನವನ್ನು ಆರಿಸಿ ಮತ್ತು ಪ್ರಾರಂಭಿಸಿ",
    "Your toolkit": "ನಿಮ್ಮ ಪರಿಕರಗಳು",
    "What it is:": "ಇದು ಏನು:",
    "Warning signs:": "ಎಚ್ಚರಿಕೆಯ ಚಿಹ್ನೆಗಳು:",
    "What to do:": "ಏನು ಮಾಡಬೇಕು:"
}

def t(text):
    """Translate a given string to Kannada, or return it as-is if no translation exists."""
    return T.get(text, text)
