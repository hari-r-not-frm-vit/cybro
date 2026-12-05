import time
from core import db

MAX, WINDOW = 5, 600  # 5 failures per 10 minutes

def locked(username, now=None):
    now = now or time.time()
    c = db.conn()
    n = c.execute("SELECT COUNT(*) FROM login_fail WHERE username=? AND ts>?",
                  (username, now - WINDOW)).fetchone()[0]
    c.close()
    return n >= MAX

def fail(username, now=None):
    now = now or time.time()
    c = db.conn()
    c.execute("DELETE FROM login_fail WHERE ts<?", (now - WINDOW,))
    c.execute("INSERT INTO login_fail(username,ts) VALUES(?,?)", (username, now))
    c.commit(); c.close()

def clear(username):
    c = db.conn()
    c.execute("DELETE FROM login_fail WHERE username=?", (username,))
    c.commit(); c.close()
