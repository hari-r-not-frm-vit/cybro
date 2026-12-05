import re
from urllib.parse import urlparse

# Never fetches anything. Only parses text.
URL_RE = re.compile(r"(?:https?://|www\.)[^\s<>\"']+", re.I)
SHORT = {"bit.ly", "tinyurl.com", "t.co", "goo.gl", "cutt.ly", "rb.gy", "is.gd", "shorturl.at"}
BAD_TLD = {"xyz", "top", "click", "loan", "work", "icu", "live", "cfd", "sbs", "online", "site"}
BRANDS = {"sbi": "sbi.co.in", "hdfc": "hdfcbank.com", "icici": "icicibank.com",
          "axis": "axisbank.com", "paytm": "paytm.com", "phonepe": "phonepe.com",
          "npci": "npci.org.in", "amazon": "amazon.in", "google": "google.com",
          "flipkart": "flipkart.com"}
MAX_URLS = 10

def extract(text):
    return [u.rstrip(".,);") for u in URL_RE.findall(text or "")][:MAX_URLS]

def check(url):
    """Return list of (flag, why, weight)."""
    out = []
    u = url if "://" in url else "http://" + url
    try:
        p = urlparse(u)
        host = (p.hostname or "").lower()
    except ValueError:
        return [("Malformed link", "Link is badly formed.", 15)]
    if not host:
        return [("Malformed link", "Link is badly formed.", 15)]
    if re.fullmatch(r"[\d.]+", host) or ":" in host:
        out.append(("IP-address link", "Real sites use names, not raw IPs.", 25))
    if p.scheme == "http":
        out.append(("No HTTPS", "Link is not encrypted.", 8))
    if "@" in p.netloc:
        out.append(("'@' in link", "Hides the real destination.", 25))
    if "xn--" in host:
        out.append(("Punycode domain", "May imitate a real site with odd characters.", 25))
    if host in SHORT:
        out.append(("Shortened link", "Hides where it goes.", 15))
    if host.rsplit(".", 1)[-1] in BAD_TLD:
        out.append(("Risky domain ending", "Often used for throwaway scam sites.", 10))
    if host.count(".") >= 4:
        out.append(("Many subdomains", "Long chains are used to fake trust.", 10))
    for b, dom in BRANDS.items():
        if b in host and not (host == dom or host.endswith("." + dom)):
            out.append(("Look-alike domain", f"Uses '{b}' but is not {dom}.", 30))
            break
    return out
