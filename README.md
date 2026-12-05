# CYBRO

Cybersecurity awareness app for Indian students and beginners. Streamlit + SQLite.

## Setup (Linux)
```
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest -q
streamlit run app.py --server.address 127.0.0.1
```
Open http://localhost:8501

## Features
Scam scanner, phishing inbox simulator, password checker, India Scam Shield,
quiz, guides, reporting info, incident news, daily challenge, XP/levels/badges,
certificate. Guest mode (session only) and accounts.

## Layout
- `app.py` entry, login gate, menu
- `pages/` screens | `core/` logic (no UI) | `frontend/` theme | `scanner/` | `news/` | `data/` content | `tests/`

## Config
`CYBRO_DB` path to the SQLite file (default `cybro.db`). See `.env.example`.

## Database
Created automatically on start. Tables: `users`, `progress` (UNIQUE per user/kind/ref),
`login_fail`. XP, levels and badges are computed from `progress`, never stored.

## Tests
`pytest -q`

## Security notes
- Passwords: scrypt + per-user salt. 5 failed logins lock a username for 10 min.
- All SQL is parameterized. User text is HTML-escaped. Submitted URLs are never fetched.
- RSS parsed with defusedxml; only http(s) links are shown.
- Password checker input stays in the Streamlit server process (not saved or logged).
  If you host this, the host sees it. Use HTTPS via a reverse proxy.
- DB file is chmod 600. Never commit `cybro.db` or `.env`.

## Known limitations
- Reloading the browser tab logs you out (no persistent session cookie).
- Scanner is regex heuristics, English only. Scores are estimates, not verdicts.
- Lockout is per username, so an attacker can lock out a victim for 10 min.
- No password reset, no email verification.
- Guest progress and guest certificates: none.
- Certificate is plain HTML, editable by anyone. Not proof.
- Reporting links and news feeds need manual verification before release.
- `stats.json` is empty until you add sourced figures.
- Not load-tested. No concurrency claim.
