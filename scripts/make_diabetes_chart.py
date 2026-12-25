#!/usr/bin/env python3
"""Generate the two flag bar charts for "Diabetes Across the World".

Both charts are computed from the verified snapshot
research/diabetes-across-the-world/data/diabetes-prevalence-2024.json (never modified here).

  Chart 1 (lead image): diabetes-prevalence-top15-2024.png
      Global top 15 countries/economies by 2024 age-standardized prevalence, calculated
      programmatically (missing values and aggregates excluded). Ties share a rank
      (competition ranking) and tied rows are marked "=".
  Chart 2: diabetes-prevalence-flags-2024.png
      The 15 selected major countries of the original design reference, re-ranked.

Both use the same layout, a tighter vertical frame, and a vertical reference line at the
IDF 2024 global age-standardized benchmark of 11.1%.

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
OUT_TOP = ART / "diabetes-prevalence-top15-2024.png"
OUT_SEL = ART / "diabetes-prevalence-flags-2024.png"
MANIFEST = ART / "data/chart-manifest.json"

S = 2
W = 800 * S
BG = (16, 22, 32)
GOLD = (255, 208, 78)
AMBER = (255, 196, 0)
WHITE = (255, 255, 255)
LIGHT = (226, 232, 240)
MUTED = (176, 186, 200)
FONT = "/usr/share/fonts/truetype/sand-box/google/Noto Sans/NotoSans-VariableFont_wdth,wght.ttf"
BENCHMARK = 11.1
AXIS_MAX = 35.0

SELECTED = ["PAK", "EGY", "USA", "TUR", "CHN", "MEX", "THA", "JPN", "BGD", "BRA", "DEU", "IDN", "IND", "IRN", "RUS"]
LABEL = {"USA": "USA", "TUR": "Türkiye", "EGY": "Egypt", "IRN": "Iran", "RUS": "Russia"}
COLOR = {
    "PAK": (7, 81, 46), "EGY": (183, 45, 54), "USA": (23, 66, 126), "TUR": (200, 16, 46),
    "CHN": (222, 41, 16), "MEX": (0, 104, 71), "THA": (45, 52, 110), "JPN": (188, 0, 45),
    "BGD": (0, 106, 78), "BRA": (0, 151, 57), "DEU": (240, 138, 36), "IDN": (206, 17, 38),
    "IND": (242, 140, 40), "IRN": (35, 159, 64), "RUS": (30, 80, 162),
    "MHL": (0, 82, 147), "KWT": (0, 122, 61), "WSM": (206, 17, 38), "KIR": (200, 16, 46),
    "QAT": (138, 21, 56), "SAU": (0, 108, 53), "PYF": (206, 17, 38), "BHR": (206, 17, 38),
    "NCL": (0, 102, 179), "NRU": (0, 45, 114), "MYS": (1, 40, 110), "ARE": (0, 115, 47),
    "JOR": (0, 122, 61),
}

def font(size, weight="Regular"):
    f = ImageFont.truetype(FONT, size * S)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f

def render_flag(iso2, w, h, tmp):
    src = FLAGS / (iso2 + ".svg")
    if not src.exists():
        raise SystemExit(f"missing flag {src}")
    html = pathlib.Path(tmp) / f"{iso2}.html"
    html.write_text(f'<html><body style="margin:0;background:transparent"><img src="{src.as_uri()}" style="width:{w}px;height:{h}px;display:block;object-fit:fill"></body></html>')
    png = pathlib.Path(tmp) / f"{iso2}.png"
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                    "--default-background-color=00000000", f"--window-size={w},{h}", f"--screenshot={png}", html.as_uri()],
                   check=True, capture_output=True)
    return Image.open(png).convert("RGBA")

def ranked(countries):
    """Sort by value descending, then name; competition ranking (ties share a rank)."""
    rows = sorted(countries, key=lambda c: (-c["value"], c["name"]))
    out, rank, prev = [], 0, None
    for i, c in enumerate(rows, 1):
        if c["value"] != prev:
            rank, prev = i, c["value"]
        out.append(dict(c, chart_rank=rank))
    counts = {}
    for r in out:
        counts[r["chart_rank"]] = counts.get(r["chart_rank"], 0) + 1
    for r in out:
        r["tied"] = counts[r["chart_rank"]] > 1
    return out

def global_top15(snap):
    avail = [c for c in snap["countries"] if c["value"] is not None]
    allr = ranked(avail)
    # include every economy tied with the 15th place
    cutoff = allr[14]["value"]
    return [r for r in allr if r["value"] >= cutoff]

def selected15(snap):
    by = {c["iso3"]: c for c in snap["countries"]}
    rows = []
    for iso in SELECTED:
        c = by[iso]
        if c["value"] is None:
            raise SystemExit(f"{iso} missing in snapshot")
        rows.append(dict(c, name=LABEL.get(iso, c["name"])))
    return ranked(rows)

def draw_chart(rows, subtitle, foot_last, out, show_rank):
    title_y = 40
    sub1_y = title_y + 84
    sub2_y = sub1_y + 52
    bench_label_y = sub2_y + 52
    plot_top = bench_label_y + 44
    pitch, bh = 46, 36
    plot_bottom = plot_top + (len(rows) - 1) * pitch + bh
    year_y = plot_bottom + 26
    foot_y = year_y + 92
    H = (foot_y + 4 * 34 + 30) * S

    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    def ctext(y, text, f, fill):
        w = d.textlength(text, font=f)
        d.text(((W - w) / 2, y * S), text, font=f, fill=fill)
        return w

    ctext(title_y, "Diabetes Across the World", font(54, "Black"), GOLD)
    ctext(sub1_y, "Age-Standardized Prevalence, Adults 20–79", font(36, "Bold"), WHITE)
    ctext(sub2_y, subtitle, font(27, "Medium"), LIGHT)

    x0 = 352 if show_rank else 262
    label_right = x0 - 14
    max_bar = 290
    fl_w, fl_h = 54, 36
    f_lab = font(28, "Medium")
    f_val = font(28, "Bold")
    f_rank = font(22, "Bold")

    # benchmark label above the plot
    bx = (x0 + max_bar * BENCHMARK / AXIS_MAX) * S
    bl = "Global benchmark: 11.1% (IDF 2024)"
    f_b = font(22, "Bold")
    bw = d.textlength(bl, font=f_b)
    lx = min(max(bx - bw / 2, 16 * S), W - bw - 16 * S)
    d.text((lx, bench_label_y * S), bl, font=f_b, fill=AMBER)
    # small pointer from label to line
    d.line([bx, (bench_label_y + 32) * S, bx, plot_top * S - 4 * S], fill=AMBER, width=2 * S)

    with tempfile.TemporaryDirectory() as tmp:
        for i, r in enumerate(rows):
            y = plot_top + i * pitch
            label = r["name"]
            tw = d.textlength(label, font=f_lab)
            if tw > (label_right - (44 if show_rank else 10)) * S:
                raise SystemExit(f"label too wide: {label}")
            d.text((label_right * S - tw, (y + 4) * S), label, font=f_lab, fill=WHITE)
            if show_rank:
                rk = f'{r["chart_rank"]}{"=" if r["tied"] else ""}'
                d.text((14 * S, (y + 9) * S), rk, font=f_rank, fill=GOLD if r["tied"] else MUTED)
            v = r["value"]
            bwid = max_bar * v / AXIS_MAX
            d.rectangle([x0 * S, y * S, (x0 + bwid) * S, (y + bh) * S], fill=COLOR.get(r["iso3"], (60, 110, 170)))
            iso2 = r["iso2"].lower()
            flag = render_flag(iso2, fl_w * S, fl_h * S, tmp)
            fx = int((max(x0 + bwid, x0 + max_bar * BENCHMARK / AXIS_MAX + 5) + 6) * S)  # keep flags clear of the benchmark line
            img.paste(flag, (fx, y * S), flag)
            d.rectangle([fx, y * S, fx + fl_w * S - 1, (y + fl_h) * S - 1], outline=(90, 100, 116), width=S)
            vx = fx + (fl_w + 10) * S
            vt = f"{v:.1f}%"
            if vx + d.textlength(vt, font=f_val) > W - 12 * S:
                raise SystemExit(f"value label clipped: {label}")
            d.text((vx, (y + 4) * S), vt, font=f_val, fill=WHITE)

    # benchmark line across the plot, dashed, with dark casing for contrast over bars
    y_a = (plot_top - 6) * S
    y_b = (plot_bottom + 6) * S
    dash, gap = 14 * S, 9 * S
    yy = y_a
    while yy < y_b:
        y2 = min(yy + dash, y_b)
        d.line([bx, yy, bx, y2], fill=(10, 12, 18), width=7 * S)
        d.line([bx, yy, bx, y2], fill=AMBER, width=3 * S)
        yy += dash + gap

    ctext(year_y, "2024", font(64, "Black"), (214, 222, 234))
    ctext(foot_y, "Source: World Bank SH.STA.DIAB.ZS · IDF Diabetes Atlas, 11th edition (2025)", font(21, "Medium"), LIGHT)
    ctext(foot_y + 34, "Age-standardized prevalence, adults aged 20–79", font(21, "Medium"), LIGHT)
    ctext(foot_y + 68, "Dashed line: IDF 2024 global benchmark 11.1%", font(21, "Medium"), LIGHT)
    ctext(foot_y + 102, foot_last, font(21, "Medium"), MUTED)
    img.save(out, optimize=True)
    return img.size

def main():
    snap = json.loads(SNAP.read_text(encoding="utf-8"))
    top = global_top15(snap)
    sel = selected15(snap)
    size_top = draw_chart(top, "2024 · Global top 15 countries and territories",
                          "Global top 15 · “=” marks a tie · Retrieved December 25, 2026", OUT_TOP, True)
    size_sel = draw_chart(sel, "2024 · 15 selected major countries, ranked by prevalence",
                          "Selected countries, not a global top 15 · Retrieved December 25, 2026", OUT_SEL, False)
    manifest = {
        "snapshot": "data/diabetes-prevalence-2024.json",
        "benchmark": {"value": BENCHMARK, "label": "Global benchmark: 11.1% (IDF 2024)",
                      "source": "https://diabetesatlas.org/data-by-location/global/"},
        "top15": {"file": OUT_TOP.name, "width": size_top[0], "height": size_top[1],
                  "rows": [{"rank": r["chart_rank"], "tied": r["tied"], "iso3": r["iso3"], "name": r["name"], "value": r["value"]} for r in top]},
        "selected15": {"file": OUT_SEL.name, "width": size_sel[0], "height": size_sel[1],
                       "rows": [{"rank": r["chart_rank"], "tied": r["tied"], "iso3": r["iso3"], "name": r["name"], "value": r["value"]} for r in sel]},
    }
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(OUT_TOP, size_top)
    for r in top:
        print(" ", r["chart_rank"], "=" if r["tied"] else " ", r["iso3"], r["name"], r["value"])
    print(OUT_SEL, size_sel)
    for r in sel:
        print(" ", r["chart_rank"], r["iso3"], r["name"], r["value"])

if __name__ == "__main__":
    main()
