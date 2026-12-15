#!/usr/bin/env python3
"""Create five vector WhatsApp avatar concepts and 1024 px PNG exports."""
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "logos"
OUT.mkdir(exist_ok=True)

variants = [
    ("01-connected", "חיבורים", "#071b2b", "#123f57", "#ff9b2f", "#48decf", '''
      <path d="M326 409 512 289 698 409 512 576Z" fill="none" stroke="#48decf" stroke-width="26" stroke-linejoin="round"/>
      <path d="M326 409h372M512 289v287" stroke="#48decf" stroke-width="20" opacity=".7"/>
      <circle cx="512" cy="289" r="49" fill="#ff9b2f"/><circle cx="326" cy="409" r="49" fill="#ff9b2f"/>
      <circle cx="698" cy="409" r="49" fill="#ff9b2f"/><circle cx="512" cy="576" r="49" fill="#ff9b2f"/>
      <circle cx="512" cy="409" r="60" fill="#071b2b" stroke="#fff6e7" stroke-width="22"/>
    '''),
    ("02-local-signal", "אות מקומי", "#082a35", "#0e716d", "#ffb347", "#c5fff3", '''
      <path d="M512 222c-124 0-224 100-224 224 0 165 224 325 224 325s224-160 224-325c0-124-100-224-224-224Z" fill="none" stroke="#ffb347" stroke-width="35"/>
      <circle cx="512" cy="441" r="112" fill="#083b48" stroke="#c5fff3" stroke-width="24"/>
      <circle cx="512" cy="441" r="35" fill="#ffb347"/>
      <path d="M455 385c32-33 82-33 114 0M419 351c51-52 135-52 186 0" fill="none" stroke="#c5fff3" stroke-width="22" stroke-linecap="round"/>
    '''),
    ("03-open-code", "קוד פתוח", "#141d38", "#364277", "#ffae4c", "#78e8da", '''
      <rect x="240" y="238" width="544" height="397" rx="65" fill="#0b1830" stroke="#78e8da" stroke-width="25"/>
      <path d="m414 359-85 76 85 76M610 359l85 76-85 76" fill="none" stroke="#ffae4c" stroke-width="38" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="m561 323-95 226" stroke="#78e8da" stroke-width="34" stroke-linecap="round"/>
      <circle cx="288" cy="676" r="22" fill="#ffae4c"/><circle cx="512" cy="676" r="22" fill="#78e8da"/><circle cx="736" cy="676" r="22" fill="#ffae4c"/>
      <path d="M310 676h180m44 0h180" stroke="#78e8da" stroke-width="12" opacity=".7"/>
    '''),
    ("04-science", "מדע ויזמות", "#082735", "#165e78", "#ffd069", "#6df1df", '''
      <circle cx="512" cy="447" r="75" fill="#ffd069"/>
      <ellipse cx="512" cy="447" rx="285" ry="126" fill="none" stroke="#6df1df" stroke-width="25" transform="rotate(-30 512 447)"/>
      <ellipse cx="512" cy="447" rx="285" ry="126" fill="none" stroke="#6df1df" stroke-width="25" transform="rotate(30 512 447)"/>
      <ellipse cx="512" cy="447" rx="275" ry="119" fill="none" stroke="#ffd069" stroke-width="18" transform="rotate(90 512 447)" opacity=".9"/>
      <circle cx="278" cy="357" r="36" fill="#ffd069"/><circle cx="735" cy="349" r="36" fill="#ffd069"/><circle cx="512" cy="717" r="36" fill="#6df1df"/>
    '''),
    ("05-growth", "צמיחה", "#132636", "#2f5862", "#ff9d42", "#9ce8ca", '''
      <path d="M512 690V369M512 477 378 391M512 477l134-86M512 574 330 505M512 574l182-69" fill="none" stroke="#9ce8ca" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="512" cy="344" r="57" fill="#ff9d42"/><circle cx="378" cy="391" r="47" fill="#9ce8ca"/><circle cx="646" cy="391" r="47" fill="#9ce8ca"/>
      <circle cx="330" cy="505" r="41" fill="#ff9d42"/><circle cx="694" cy="505" r="41" fill="#ff9d42"/>
      <path d="M399 695h226" stroke="#ff9d42" stroke-width="27" stroke-linecap="round"/>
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

cards = "".join(f'<article><img src="{slug}.png" alt="{title}"><h2>{i}. {title}</h2><p><a href="{slug}.png" download>PNG</a> · <a href="{slug}.svg" download>SVG</a></p></article>' for i, (slug, title, *_rest) in enumerate(variants, 1))
(OUT / "index.html").write_text(f'''<!doctype html><html lang="he" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>רחובות טק — לוגואים לקבוצת וואטסאפ</title><style>body{{font-family:Arial,sans-serif;background:#f3f5f7;color:#102332;max-width:1400px;margin:auto;padding:24px}}h1{{font-size:34px}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:22px}}article{{background:white;padding:18px;border-radius:18px;box-shadow:0 4px 18px #0001}}img{{width:100%;border-radius:50%}}h2{{font-size:20px}}a{{color:#087e79}}</style><h1>רחובות טק — חמש וריאציות ללוגו הקבוצה</h1><p>כל וריאציה בפורמט PNG בגודל 1024×1024 וב־SVG לעריכה.</p><div class="grid">{cards}</div></html>''', encoding="utf-8")
print("Created 5 SVG and 5 PNG logos")
