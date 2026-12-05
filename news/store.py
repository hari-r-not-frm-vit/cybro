from core import db

def _ensure(c):
    c.execute("""CREATE TABLE IF NOT EXISTS news_items(
      link TEXT PRIMARY KEY, title TEXT NOT NULL, source TEXT,
      summary TEXT, ts TEXT NOT NULL)""")

def save(items):
    rows = [(i["link"], i["title"], i["source"], i.get("summary", ""), i["ts"])
            for i in items if i.get("ts")]
    c = db.conn()
    _ensure(c)
    c.executemany("INSERT OR IGNORE INTO news_items VALUES(?,?,?,?,?)", rows)
    c.commit(); c.close()

def load():
    c = db.conn()
    _ensure(c)
    rows = c.execute("SELECT link,title,source,summary,ts FROM news_items "
                     "ORDER BY ts DESC").fetchall()
    c.close()
    return [dict(r) for r in rows]
