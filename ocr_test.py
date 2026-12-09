import sys, pytesseract
from PIL import Image
print("tesseract:", pytesseract.get_tesseract_version())
print("langs:", pytesseract.get_languages())
p = input("Path to the screenshot: ").strip()
img = Image.open(p).convert("L")
img = img.resize((img.width * 2, img.height * 2))
print(pytesseract.image_to_string(img, timeout=20)[:300])
