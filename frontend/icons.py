from pathlib import Path

IMG = Path(__file__).resolve().parent.parent / "data" / "img"
BY_ID = {
 "upi":"smartphone","qr":"qr-code","kyc":"id-card","loanapp":"hand-coins","invest":"trending-up",
 "lottery":"dices","digarrest":"siren","vishing":"phone-call","voice":"audio-lines",
 "techsupport":"monitor-smartphone","job":"briefcase","romance":"heart-crack","phishing":"fish",
 "ransomware":"lock-keyhole","malware":"bug","social":"drama","bully":"ban","sextortion":"triangle-alert",
 "password":"key-round","wifi":"wifi","deepfake":"clapperboard","footprint":"footprints",
 "aeps":"fingerprint","atm":"banknote","cards":"credit-card","ewallet":"wallet","onlinebank":"landmark",
 "pension":"heart-handshake","panupgrade":"file-text","mistake":"repeat","rentacct":"tag",
 "pigbutcher":"piggy-bank","discount":"percent","easytask":"puzzle"}
BY_CAT = {"Payments":"banknote","Calls and impersonation":"phone-call","Jobs and relationships":"briefcase",
 "Attacks":"bug","Personal safety":"triangle-alert","Devices and accounts":"key-round","Privacy and law":"footprints"}
PAGES = {"scanner":"scan-search","inbox":"mail-warning","password":"key-round","shield":"shield-check",
         "quiz":"brain","report":"megaphone","daily":"target","guides":"book-open","progress":"trophy",
         "certificate":"award","news":"newspaper","pledge":"pen-line","resources":"link","tutor":"bot"}
FALLBACK = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/></svg>')

def _read(name):
    try:
        s = (IMG / f"{name}.svg").read_text(encoding="utf-8")
    except OSError:
        return None
    s = " ".join(s.split())
    s = " ".join(s.split())
    return s if s.lstrip().startswith("<svg") and "<script" not in s.lower() else None

def svg(tid, cat=""):
    return _read(BY_ID.get(tid, "")) or _read(BY_CAT.get(cat, "")) or FALLBACK

def names():
    return sorted(set(BY_ID.values()) | set(BY_CAT.values()) | set(PAGES.values()))

def icon(key, size=28):
    s = _read(PAGES.get(key, key)) or FALLBACK
    s = s.replace("<svg ", f'<svg width="{int(size)}" height="{int(size)}" ', 1)
    return (
        f'<span style="display:inline-block;width:{int(size)}px;height:{int(size)}px;color:#00ff41;'
        f'vertical-align:middle;filter:drop-shadow(0 0 5px #00ff41)">{s}</span>'
    )
