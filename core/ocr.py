import os
# OCR-safe env
os.environ.setdefault("OMP_THREAD_LIMIT", "1")
import io
import io, shutil
from PIL import Image

MAX_BYTES = 3_000_000
MAX_PIXELS = 12_000_000
MAX_CHARS = 5000
FORMATS = {"PNG", "JPEG", "WEBP"}
Image.MAX_IMAGE_PIXELS = MAX_PIXELS

def available():
    try:
        import pytesseract  # noqa: F401
    except ImportError:
        return False
    return shutil.which("tesseract") is not None

def check(data):
    """Return an error string, or None if the bytes are an acceptable image."""
    if not isinstance(data, (bytes, bytearray)) or not data:
        return "No image received."
    if len(data) > MAX_BYTES:
        return "Image too large (max 3 MB)."
    try:
        img = Image.open(io.BytesIO(data))
        if img.format not in FORMATS:
            return "Use a PNG, JPG or WEBP image."
        if img.width * img.height > MAX_PIXELS:
            return "Image resolution too high."
        img.verify()
    except Exception:
        return "That file is not a valid image."
    return None

def extract(data):
    """Return (text, error). Image stays in memory, never saved."""
    err = check(data)
    if err:
        return None, err
    if not available():
        return None, "OCR is not installed on this server."
    import pytesseract
    try:
        img = Image.open(io.BytesIO(data)).convert("L")
        if img.width < 1000:
            img = img.resize((img.width * 2, img.height * 2))
        text = pytesseract.image_to_string(img, config="--psm 6", timeout=30)
    except Exception as e:
        return None, "Could not read the image: " + type(e).__name__ + " " + str(e)[:120]
                 # 1. Make the image larger (upscale 2x) for better OCR on small text
        w, h = img.size
        img = img.resize((w * 2, h * 2), Image.Resampling.LANCZOS)
        
        # 2. Convert to grayscale (removes the dark blue background)
        img = img.convert("L")
        
        # 3. Invert colors if it's a dark mode screenshot (dark background -> white)
        # This checks the average brightness. If it's dark, it flips it.
        import numpy as np
        if np.mean(np.array(img)) < 128:
            from PIL import ImageOps
            img = ImageOps.invert(img)

        # 4. Read with Hindi and English
        text = pytesseract.image_to_string(img, lang="eng+hin", config="--psm 6", timeout=30)
    return (text, None) if text else (None, "No text found in the image.")
