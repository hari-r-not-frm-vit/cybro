import os
from core import password

def test_empty():
    assert password.check("") is None

def test_common_is_very_weak():
    assert password.check("password")["score"] == 0
    assert password.check("Password123")["score"] == 0

def test_short_weak():
    assert password.check("abc")["score"] <= 1

def test_long_passphrase_strong():
    assert password.check("correct horse battery staple 9")["score"] == 4

def test_repeated_penalised():
    assert password.check("aaaaaaaaaaaa")["score"] <= 1

def test_password_not_in_output():
    r = password.check("Zx9!unique-secret-pw")
    assert "unique-secret" not in str(r)

def test_nothing_written_to_disk(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    password.check("Zx9!unique-secret-pw")
    assert os.listdir(tmp_path) == []
