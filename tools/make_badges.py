# -*- coding: utf-8 -*-
"""Distintivos y certificaciones del footer: convierte cada logo de tools/logo_src/ en
silueta blanca con transparencia (el footer es oscuro). Uso: python tools/make_badges.py"""
import os
from PIL import Image, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "assets", "img", "badges")
BADGES = ["esr", "aegisward", "intertek", "dnb"]

def main():
    os.makedirs(OUT, exist_ok=True)
    for slug in BADGES:
        im = Image.open(os.path.join(HERE, "logo_src", f"{slug}.png")).convert("RGBA")
        flat = Image.new("RGBA", im.size, "white"); flat.alpha_composite(im); flat = flat.convert("RGB")
        r, g, b = flat.split()
        ink = ImageChops.invert(ImageChops.darker(ImageChops.darker(r, g), b))   # 255 - min(r,g,b): tinta o color
        a = ink.point(lambda v: 0 if v < 24 else min(255, int((v - 24) * 1.5)))
        a = a.crop(a.getbbox())
        out = Image.new("RGBA", a.size, (255, 255, 255, 0)); out.putalpha(a)
        out.save(os.path.join(OUT, f"{slug}.png"), optimize=True)
        print(f"{slug:10} {a.size}")

if __name__ == "__main__":
    main()
