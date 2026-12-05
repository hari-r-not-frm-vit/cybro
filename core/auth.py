import hashlib, hmac, os, re, sqlite3
from core import db, throttle

USER_RE = re.compile(r"^[A-Za-z0-9_]{3,20}$")
_P = dict(n=2**14, r=8, p=1)

def hash_pw(pw):
    salt = os.urandom(16)
    h = hashlib.scrypt(pw.encode(), salt=salt, **_P)
    return salt.hex() + "$" + h.hex()

def check_pw(pw, stored):
    try:
        s, h = stored.split("$")
        x = hashlib.scrypt(pw.encode(), salt=bytes.fromhex(s), **_P)
        return hmac.compare_digest(x.hex(), h)
    except ValueError:
        return False

DUMMY = hash_pw("dummy-password")  # equalises timing for unknown users

def register(username, pw):
    if not USER_RE.match(username or ""):
        return None, "Username: 3-20 letters/digits/underscore"
    if not 8 <= len(pw or "") <= 128:
        return None, "Password: 8-128 characters"
    c = db.conn()
    try:
        cur = c.execute("INSERT INTO users(username,pw) VALUES(?,?)",
                        (username, hash_pw(pw)))
        c.commit()
        return cur.lastrowid, None
    except sqlite3.IntegrityError:
        return None, "Username already taken"
    finally:
        c.close()

def login(username, pw):
    username = (username or "")[:64]
    pw = (pw or "")[:128]
    if throttle.locked(username):
        return None
    c = db.conn()
    r = c.execute("SELECT id,pw FROM users WHERE username=?", (username,)).fetchone()
    c.close()
    ok = check_pw(pw, r["pw"] if r else DUMMY)
    if r and ok:
        throttle.clear(username)
        return r["id"]
    throttle.fail(username)
    return None
