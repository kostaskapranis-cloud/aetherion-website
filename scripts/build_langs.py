"""Build /el/ and /tr/ copies of index.html with their own title, description,
canonical and hreflang, so Google indexes each language. Run after editing index.html:
    python3 scripts/build_langs.py
"""
import re, os
BASE = "https://aetherion-elegance.gr"
META = {
 "en": ("Aetherion Urban Elegance | Rooms & Apartments by the Sea, Alexandroupoli",
        "Aetherion Urban Elegance: newly renovated rooms and apartments 100 m from the sea in Nea Chili, Alexandroupoli, Greece. Free parking, self check-in, book direct.", "/", "en_GB"),
 "el": ("Aetherion Urban Elegance | Δωμάτια & Διαμερίσματα δίπλα στη θάλασσα, Αλεξανδρούπολη",
        "Aetherion Urban Elegance: ανακαινισμένα δωμάτια και διαμερίσματα 100 μ. από τη θάλασσα στη Νέα Χηλή Αλεξανδρούπολης. Δωρεάν στάθμευση, αυτόνομο check-in, απευθείας κράτηση.", "/el/", "el_GR"),
 "tr": ("Aetherion Urban Elegance | Dedeağaç'ta Denize Yakın Odalar ve Daireler",
        "Aetherion Urban Elegance: Dedeağaç Nea Chili'de denize 100 m mesafede yenilenmiş odalar ve daireler. Ücretsiz otopark, kendi kendine giriş, doğrudan rezervasyon.", "/tr/", "tr_TR"),
}
ALT = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{m[2]}">\n' for l, m in META.items()) + f'<link rel="alternate" hreflang="x-default" href="{BASE}/">\n'
src = open("index.html", encoding="utf-8").read()
src = re.sub(r'<link rel="alternate" hreflang[^>]*>\n', "", src)
def build(lang):
    t, d, path, loc = META[lang]
    s = re.sub(r'<link rel="alternate" hreflang[^>]*>\n', "", src)
    s = re.sub(r'<html lang="[a-z]+">', f'<html lang="{lang}">', s, count=1)
    s = re.sub(r"<title>.*?</title>", f"<title>{t}</title>", s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{d}">', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{BASE}{path}">\n' + ALT.rstrip("\n"), s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{BASE}{path}">', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{t}">', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{d}">', s, count=1)
    s = re.sub(r'<meta property="og:locale" content="[^"]*">\n?', "", s)
    s = s.replace('<meta property="og:type"', f'<meta property="og:locale" content="{loc}">\n<meta property="og:type"', 1)
    return s
open("index.html", "w", encoding="utf-8").write(build("en"))
src = open("index.html", encoding="utf-8").read()
for lang in ("el", "tr"):
    os.makedirs(lang, exist_ok=True)
    open(f"{lang}/index.html", "w", encoding="utf-8").write(build(lang))
print("built en, el, tr")
