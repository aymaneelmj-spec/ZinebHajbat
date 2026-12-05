"""Builds zineb-qr.png, favicon.svg, favicon.png.
Run:  pip install "qrcode[pil]"   then   python make_assets.py
Or point the QR at her live site:  python make_assets.py https://her-site.com
"""
import sys, glob, qrcode
from qrcode.constants import ERROR_CORRECT_H
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers import RoundedModuleDrawer
from qrcode.image.styles.colormasks import RadialGradiantColorMask
from PIL import Image, ImageDraw, ImageFont

# ---- EDIT ME ----
NAME = "Zineb Zreidi"
TITLE = "Pharmaceutical Supply Chain"
EMAIL = "zineb.hajbat@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/zineb-hajbat"
INSTAGRAM = "https://instagram.com/zinebhajbat"
PHONE = ""  # real number like +212612345678, leave empty until you have it
# -----------------

NAVY, SEA, MIST = "#0e2133", "#a9d6cf", "#eaf1f3"
first, last = NAME.split(" ", 1)
data = sys.argv[1] if len(sys.argv) > 1 else "\n".join(filter(None, [
    "BEGIN:VCARD", "VERSION:3.0", f"N:{last};{first};;;", f"FN:{NAME}", f"TITLE:{TITLE}",
    f"EMAIL:{EMAIL}", f"TEL:{PHONE}" if PHONE else "", f"URL:{LINKEDIN}", f"URL:{INSTAGRAM}", "END:VCARD"]))

fp = next(iter(glob.glob("/usr/share/fonts/**/DejaVuSerif-Italic.ttf", recursive=True)), None)
def font(n): return ImageFont.truetype(fp, n) if fp else ImageFont.load_default()

def badge(n, square=False):
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if square: d.rounded_rectangle((0, 0, n - 1, n - 1), n // 4, fill=NAVY)
    else:
        d.ellipse((0, 0, n - 1, n - 1), fill=NAVY)
        d.ellipse((n // 24, n // 24, n - n // 24 - 1, n - n // 24 - 1), outline=SEA, width=max(2, n // 50))
    d.text((n / 2, n / 2 + n * .03), "Z", font=font(int(n * .62)), fill=SEA, anchor="mm")
    return im

qr = qrcode.QRCode(error_correction=ERROR_CORRECT_H, box_size=20, border=0)
qr.add_data(data); qr.make(fit=True)
img = qr.make_image(image_factory=StyledPilImage, module_drawer=RoundedModuleDrawer(),
    color_mask=RadialGradiantColorMask(back_color=(234, 241, 243), center_color=(20, 96, 118), edge_color=(14, 33, 51))).get_image().convert("RGBA")
w = img.width; b = badge(int(w * .2)); img.paste(b, ((w - b.width) // 2, (w - b.width) // 2), b)
pad = 110; card = Image.new("RGBA", (w + pad * 2, w + pad * 2), (0, 0, 0, 0))
ImageDraw.Draw(card).rounded_rectangle((0, 0, card.width - 1, card.height - 1), 90, fill=MIST)
card.paste(img, (pad, pad), img); card.resize((720, 720), Image.LANCZOS).save("zineb-qr.png")

badge(180, True).save("favicon.png")
open("favicon.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="{NAVY}"/><text x="32" y="45" text-anchor="middle" font-family="Georgia,serif" font-style="italic" font-size="42" fill="{SEA}">Z</text></svg>')
print("done")
