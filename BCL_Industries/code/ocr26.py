import subprocess, sys, os, glob
from concurrent.futures import ThreadPoolExecutor

F = sys.argv[1]
OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)

def chars(p):
    r = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), F, "-"], capture_output=True, text=True)
    return len(r.stdout)

def ocr(p):
    base = os.path.join(OUT, f"p{p:03d}")
    subprocess.run(["pdftoppm", "-f", str(p), "-l", str(p), "-r", "150", "-gray", "-png", "-singlefile", F, base], capture_output=True)
    img = base + ".png"
    if os.path.exists(img):
        subprocess.run(["tesseract", img, os.path.join(OUT, f"t{p:03d}")], capture_output=True)
    return p

n = int(sys.argv[3])
pages = [p for p in range(1, n + 1) if chars(p) < 300]
print(len(pages), "pages to OCR")
with ThreadPoolExecutor(2) as ex:
    list(ex.map(ocr, pages))
print("done", len(glob.glob(os.path.join(OUT, "t*.txt"))))
