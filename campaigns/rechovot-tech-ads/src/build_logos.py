#!/usr/bin/env python3
"""Create the chosen Rehovot Tech logo (4. Science & entrepreneurship) as SVG and a 1024 px PNG."""
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "logos"
OUT.mkdir(exist_ok=True)

variants = [
    ("04-science", "מדע ויזמות", "#082735", "#165e78", "#ffd069", "#6df1df", '''
      <circle cx="512" cy="447" r="75" fill="#ffd069"/>
      <ellipse cx="512" cy="447" rx="285" ry="126" fill="none" stroke="#6df1df" stroke-width="25" transform="rotate(-30 512 447)"/>
      <ellipse cx="512" cy="447" rx="285" ry="126" fill="none" stroke="#6df1df" stroke-width="25" transform="rotate(30 512 447)"/>
      <ellipse cx="512" cy="447" rx="275" ry="119" fill="none" stroke="#ffd069" stroke-width="18" transform="rotate(90 512 447)" opacity=".9"/>
      <circle cx="278" cy="357" r="36" fill="#ffd069"/><circle cx="735" cy="349" r="36" fill="#ffd069"/><circle cx="512" cy="717" r="36" fill="#6df1df"/>
    '''),
]

for slug, title, dark, light, accent, mint, art in variants:
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024" role="img" aria-label="רחובות טק — {title}">
      <defs><radialGradient id="bg" cx="50%" cy="38%" r="70%"><stop stop-color="{light}"/><stop offset="1" stop-color="{dark}"/></radialGradient></defs>
      <rect width="1024" height="1024" fill="url(#bg)"/>
      <circle cx="512" cy="512" r="468" fill="none" stroke="{mint}" stroke-opacity=".35" stroke-width="8"/>
      <circle cx="512" cy="512" r="431" fill="none" stroke="{accent}" stroke-opacity=".28" stroke-width="5" stroke-dasharray="12 27"/>
      {art}
      <text x="512" y="855" text-anchor="middle" direction="rtl" style="font-family:Arial, sans-serif;font-size:91px;font-weight:800;fill:#ffffff">רחובות טק</text>
    </svg>'''
    source = OUT / f"{slug}.svg"
    source.write_text(svg, encoding="utf-8")
    subprocess.run(["rsvg-convert", "-w", "1024", "-h", "1024", "-o", str(OUT / f"{slug}.png"), str(source)], check=True)

cards = "".join(f'<article><img src="{slug}.png" alt="{title}"><h2>{title}</h2><p><a href="{slug}.png" download>PNG</a> · <a href="{slug}.svg" download>SVG</a></p></article>' for slug, title, *_rest in variants)
(OUT / "index.html").write_text(f'''<!doctype html><html lang="he" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>רחובות טק — הלוגו</title><style>body{{font-family:Arial,sans-serif;background:#f3f5f7;color:#102332;max-width:1400px;margin:auto;padding:24px}}h1{{font-size:34px}}.grid{{display:grid;grid-template-columns:minmax(0,420px);gap:22px}}article{{background:white;padding:18px;border-radius:18px;box-shadow:0 4px 18px #0001}}img{{width:100%;border-radius:50%}}h2{{font-size:20px}}a{{color:#087e79}}</style><h1>רחובות טק — הלוגו</h1><p>הלוגו שנבחר: <b>מדע ויזמות</b>. הקובץ זמין כ־PNG בגודל 1024×1024 וכ־SVG לעריכה.</p><div class="grid">{cards}</div></html>''', encoding="utf-8")
print("Created the chosen logo (SVG + PNG)")
