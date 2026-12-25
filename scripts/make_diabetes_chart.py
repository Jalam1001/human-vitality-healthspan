#!/usr/bin/env python3
"""Regenerate the corrected flag bar chart for "Diabetes Across the World".

Visual design follows the supplied reference chart (dark navy background, gold title,
horizontal bars with national flags). All numbers come from the verified snapshot
research/diabetes-across-the-world/data/diabetes-prevalence-2024.json.
The 15 countries are the same 15 countries shown in the reference chart, re-ranked by the
verified age-standardized prevalence (selected countries, not a global top-15 ranking).

Flags: flag-icons (https://github.com/lipis/flag-icons), MIT License, stored in
research/diabetes-across-the-world/assets/flags/. Rendered with headless Google Chrome.
Usage: python3 scripts/make_diabetes_chart.py
"""
import json, pathlib, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
ART = ROOT / "research/diabetes-across-the-world"
SNAP = ART / "data/diabetes-prevalence-2024.json"
FLAGS = ART / "assets/flags"
OUT = ART / "diabetes-prevalence-flags-2024.png"

S = 2  # 864x1536 design rendered at 2x -> 1728x3072
W, H = 864 * S, 1536 * S
BG = (16, 22, 32)
GOLD = (255, 208, 78)
WHITE = (255, 255, 255)
LIGHT = (226, 232, 240)
MUTED = (176, 186, 200)
FONT = "/usr/share/fonts/truetype/sand-box/google/Noto Sans/NotoSans-VariableFont_wdth,wght.ttf"

SELECTED = {  # iso3: (chart label, iso2 flag, bar colour)
    "PAK": ("Pakistan", "pk", (7, 81, 46)),
    "EGY": ("Egypt", "eg", (183, 45, 54)),
    "USA": ("USA", "us", (23, 66, 126)),
    "TUR": ("Türkiye", "tr", (200, 16, 46)),
    "CHN": ("China", "cn", (222, 41, 16)),
    "MEX": ("Mexico", "mx", (0, 104, 71)),
    "THA": ("Thailand", "th", (45, 52, 110)),
    "JPN": ("Japan", "jp", (188, 0, 45)),
    "BGD": ("Bangladesh", "bd", (0, 106, 78)),
    "BRA": ("Brazil", "br", (0, 151, 57)),
    "DEU": ("Germany", "de", (240, 138, 36)),
    "IDN": ("Indonesia", "id", (206, 17, 38)),
    "IND": ("India", "in", (242, 140, 40)),
    "IRN": ("Iran", "ir", (35, 159, 64)),
    "RUS": ("Russia", "ru", (30, 80, 162)),
}

def font(size, weight="Regular"):
    f = ImageFont.truetype(FONT, size * S)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f

def render_flag(iso2, w, h, tmp):
    html = pathlib.Path(tmp) / f"{iso2}.html"
    html.write_text(f'<html><body style="margin:0;background:transparent"><img src="{(FLAGS / (iso2 + ".svg")).as_uri()}" style="width:{w}px;height:{h}px;display:block;object-fit:fill"></body></html>')
    png = pathlib.Path(tmp) / f"{iso2}.png"
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                    "--default-background-color=00000000", f"--window-size={w},{h}", f"--screenshot={png}", html.as_uri()],
                   check=True, capture_output=True)
    return Image.open(png).convert("RGBA")

def main():
    snap = json.loads(SNAP.read_text())
    by = {c["iso3"]: c for c in snap["countries"]}
    rows = []
    for iso, (label, iso2, col) in SELECTED.items():
        c = by[iso]
        if c["value"] is None:
            raise SystemExit(f"{iso} missing in snapshot; chart must mark it explicitly")
        rows.append((iso, label, iso2, col, c["value"]))
    rows.sort(key=lambda r: (-r[4], r[1]))

    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    def ctext(y, text, f, fill):
        w = d.textlength(text, font=f)
        d.text(((W - w) / 2, y * S), text, font=f, fill=fill)

    ctext(150, "Diabetes Across the World", font(62, "Black"), GOLD)
    ctext(262, "Age-Standardized Prevalence, Adults 20–79", font(38, "Bold"), WHITE)
    ctext(322, "2024 · Same 15 countries, re-ranked by verified prevalence", font(30, "Medium"), LIGHT)

    top, pitch, bh = 440, 56, 42
    x0 = 236            # bar start
    label_right = 222
    max_bar = 420       # px at design scale for the axis maximum
    axis_max = 35.0
    fl_w, fl_h = 62, 42
    f_lab = font(30, "Medium")
    f_val = font(30, "Bold")
    with tempfile.TemporaryDirectory() as tmp:
        for i, (iso, label, iso2, col, v) in enumerate(rows):
            y = top + i * pitch
            tw = d.textlength(label, font=f_lab)
            d.text((label_right * S - tw, (y + 3) * S), label, font=f_lab, fill=WHITE)
            bw = max_bar * v / axis_max
            d.rectangle([x0 * S, y * S, (x0 + bw) * S, (y + bh) * S], fill=col)
            flag = render_flag(iso2, fl_w * S, fl_h * S, tmp)
            fx = int((x0 + bw + 6) * S)
            img.paste(flag, (fx, y * S), flag)
            d.rectangle([fx, y * S, fx + fl_w * S - 1, (y + fl_h) * S - 1], outline=(90, 100, 116), width=S)
            d.text((fx + (fl_w + 10) * S, (y + 3) * S), f"{v:.1f}%", font=f_val, fill=WHITE)

    ctext(1300, "2024", font(96, "Black"), (214, 222, 234))
    ctext(1432, "Source: World Bank SH.STA.DIAB.ZS · IDF Diabetes Atlas, 11th edition (2025)", font(22, "Medium"), LIGHT)
    ctext(1466, "Age-standardized prevalence, adults aged 20–79", font(22, "Medium"), LIGHT)
    ctext(1500, "Selected countries, not a global top-15 ranking · Retrieved December 25, 2026", font(22, "Medium"), MUTED)
    img.save(OUT, optimize=True)
    print(OUT, img.size)
    for r in rows:
        print(r[1], f"{r[4]:.1f}")

if __name__ == "__main__":
    main()
