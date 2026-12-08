import io, json, re, sys, tarfile
from pathlib import Path
from urllib.request import urlopen
sys.path.insert(0, ".")
from frontend import icons

meta = json.load(urlopen("https://registry.npmjs.org/lucide-static/latest", timeout=30))
data = urlopen(meta["dist"]["tarball"], timeout=120).read()
tf = tarfile.open(fileobj=io.BytesIO(data))
out = Path("data/img"); out.mkdir(parents=True, exist_ok=True)
miss = []
for n in icons.names():
    try:
        s = tf.extractfile(f"package/icons/{n}.svg").read().decode("utf-8")
    except Exception:
        miss.append(n); continue
    s = re.sub(r"^\s*<!--.*?-->\s*", "", s, flags=re.S)
    s = re.sub(r"(<svg\b[^>]*?)\swidth=\"24\"\s+height=\"24\"", r"\1", s, count=1)
    (out / f"{n}.svg").write_text(s, encoding="utf-8")
try:
    (out / "LICENSE-lucide.txt").write_bytes(tf.extractfile("package/LICENSE").read())
except Exception:
    pass
print("version:", meta["version"], "| missing:", miss or "none")
