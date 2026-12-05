import os, sqlite3

DB = os.environ.get("CYBRO_DB", "cybro.db")

def conn():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    c.execute("PRAGMA foreign_keys=ON")
    return c

def init():
    c = conn()
    c.executescript("""CREATE TABLE IF NOT EXISTS users(
      id INTEGER PRIMARY KEY,
      username TEXT UNIQUE NOT NULL COLLATE NOCASE,
      pw TEXT NOT NULL,
      created TEXT DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS progress(
      id INTEGER PRIMARY KEY,
      user_id INTEGER NOT NULL REFERENCES users(id),
      kind TEXT NOT NULL,
      ref TEXT NOT NULL,
      score INTEGER DEFAULT 0,
      created TEXT DEFAULT CURRENT_TIMESTAMP,
      UNIQUE(user_id, kind, ref));
    CREATE TABLE IF NOT EXISTS login_fail(
      id INTEGER PRIMARY KEY,
      username TEXT NOT NULL COLLATE NOCASE,
      ts REAL NOT NULL);
    """)
    c.commit(); c.close()
    try:
        os.chmod(DB, 0o600)
    except OSError:
        pass

def save_progress(user_id, kind, ref, score=0):
    c = conn()
    cur = c.execute(
        "INSERT OR IGNORE INTO progress(user_id,kind,ref,score) VALUES(?,?,?,?)",
        (user_id, kind, ref, int(score)))
    c.commit(); c.close()
    return cur.rowcount == 1  # False = duplicate

def get_progress(user_id):
    c = conn()
    rows = c.execute(
        "SELECT kind,ref,score,created FROM progress WHERE user_id=?",
        (user_id,)).fetchall()
    c.close()
    return [dict(r) for r in rows]
