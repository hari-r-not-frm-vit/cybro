from scanner.analyze import analyze, category, MAX_LEN
from scanner import safe_url

def test_boundaries():
    assert category(0) == "Low" and category(19) == "Low"
    assert category(20) == "Medium" and category(44) == "Medium"
    assert category(45) == "High" and category(69) == "High"
    assert category(70) == "Critical" and category(100) == "Critical"

def test_clean_message_low():
    r = analyze("Hi, lunch at 1pm tomorrow?")
    assert r["score"] == 0 and r["category"] == "Low"

def test_upi_collect():
    r = analyze("Approve the request and enter UPI PIN to receive Rs 500")
    assert any(f["flag"] == "UPI collect / PIN" for f in r["findings"])

def test_kyc():
    r = analyze("Your SBI KYC expired. Update immediately or account blocked")
    assert r["category"] in ("High", "Critical")

def test_challan():
    assert any(f["flag"] == "Fake challan" for f in analyze("Pay your e-challan pending now")["findings"])

def test_digital_arrest():
    r = analyze("This is CBI. Parcel with drugs found, you are under digital arrest. Stay on video call")
    assert r["category"] == "Critical"

def test_remote_app():
    assert any(f["flag"] == "Remote-access app" for f in analyze("Install AnyDesk to fix refund")["findings"])

def test_job_scam():
    assert any(f["flag"] == "Job / task scam" for f in analyze("Part-time job, earn 5000 daily, join Telegram group")["findings"])

def test_lookalike_url():
    r = analyze("Login: http://sbi-secure-login.xyz/verify")
    flags = [f["flag"] for f in r["findings"]]
    assert "Look-alike domain" in flags

def test_real_domain_not_lookalike():
    assert not [x for x in safe_url.check("https://www.sbi.co.in") if x[0] == "Look-alike domain"]

def test_ip_and_at():
    flags = [x[0] for x in safe_url.check("http://192.168.1.1@evil.com")]
    assert "IP-address link" in flags or "'@' in link" in flags

def test_score_capped():
    msg = "urgent digital arrest anydesk share otp http://1.2.3.4/x kyc update lottery"
    assert analyze(msg)["score"] <= 100

def test_malformed_inputs():
    for bad in ["", "   ", None, 123]:
        assert "error" in analyze(bad)
    assert "error" in analyze("a" * (MAX_LEN + 1))
    analyze("http://[::1 \x00 garbage")  # must not raise

def test_never_fetches(monkeypatch):
    import urllib.request, socket
    def boom(*a, **k): raise AssertionError("network used")
    monkeypatch.setattr(urllib.request, "urlopen", boom)
    monkeypatch.setattr(socket, "socket", boom)
    analyze("click http://evil.xyz now")

def test_wrapped_lines_still_match():
    r = analyze("Please work from\nhome and earn\ndaily, join Telegram group")
    assert any(f["flag"] == "Job / task scam" for f in r["findings"])

def test_ocr_style_job_scam_not_low():
    msg = ("been shortlisted for a job\nbriefing with our company.\nThe role pays $75/hour and\n"
           "allows you to work from\nhome and choose your own\nhours. Are you interested?")
    r = analyze(msg)
    assert r["category"] in ("High", "Critical")

def test_structural_phishing_email():
    msg = ("important (re: Student Christmas Market) RYAN K <bil0063@bilborough.ac.uk> "
           "To: Academic Associate <academicassociate@cardiffmet.ac.uk> View message")
    r = analyze(msg)
    flags = {f["flag"] for f in r["findings"]}
    assert {"Hidden-link button", "Fake reply subject", "Sender and recipient differ"} <= flags
    assert r["category"] in ("Medium", "High", "Critical")
