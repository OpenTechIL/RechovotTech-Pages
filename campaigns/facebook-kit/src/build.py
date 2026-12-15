#!/usr/bin/env python3
"""Build the Rehovot Tech Facebook kit.

  python3 src/build.py [--no-render]

Writes templates/<image>-<lang>.html, renders each to images/<image>-<lang>.png
with headless Chrome, copies the profile picture, and writes index.html.
Copy lives in src/content.py. Artwork and posts come from ../rechovot-tech-ads.
"""
import html
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ADS = ROOT.parent / "rechovot-tech-ads"
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ADS / "src"))
from content import (AD_LIMITS, ADS as META_ADS, AUDIENCE, BRAND, CALENDAR, IMAGES,  # noqa: E402
                     LINK, LINK_SHORT, RULES, TEXTS)
from ads import GROUPS  # noqa: E402

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
LANGS = ("he", "ru")
LANG_NAME = {"he": "עברית", "ru": "Русский"}
esc = html.escape

BASE_CSS = """
:root{--navy:#0b1e2d;--navy2:#12304a;--orange:#ff8a1f;--teal:#1fb8a8;--mint:#6df1df;--gold:#ffd069}
*{box-sizing:border-box}html,body{margin:0}
body{font-family:'Rubik','Arial Hebrew',Arial,sans-serif;color:#fff;background:var(--navy)}
.c{position:relative;overflow:hidden;background:var(--navy) center/cover no-repeat}
.c::before{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at center,rgba(8,20,32,.62) 0%,rgba(8,20,32,.82) 60%,rgba(8,20,32,.94) 100%)}
.c>*{position:relative}
.chips{display:flex;flex-wrap:wrap;gap:14px}.col[style*="center"] .chips,.story .chips{justify-content:center}
.chips span{border:2px solid rgba(109,241,223,.85);color:#d4fff9;font-weight:600;border-radius:999px;background:rgba(31,184,168,.14)}
.url{display:inline-block;background:#fff;color:var(--navy);font-weight:800;border-radius:999px;direction:ltr}
.kicker{display:inline-block;background:var(--orange);color:#1b1206;font-weight:700;border-radius:999px}
h1{margin:0;font-weight:800;letter-spacing:-1px;line-height:1.08;text-wrap:balance}
.brand b{display:block;font-weight:800;line-height:1}.brand span{display:block;opacity:.8}
"""


def bg(name: str) -> str:
    return f"../../rechovot-tech-ads/images/gen/{name}.png"


LOGO = "../../rechovot-tech-ads/logos/04-science.svg"


def chips(items, size):
    return '<div class="chips">' + "".join(
        f'<span style="font-size:{size}px;padding:{size // 3}px {size - 4}px">{esc(c)}</span>' for c in items) + "</div>"


def tpl_cover(img, lang):
    b, t, w, h = BRAND[lang], img[lang], img["w"], img["h"]
    tall = h > 700
    logo = 300
    # A page shows the profile picture (the logo) next to its cover, so the page cover has no logo
    # and keeps everything centered; the group cover carries the logo itself.
    with_logo = img.get("logo", True)
    logo_html = (f'<img src="{LOGO}" style="width:{logo}px;height:{logo}px;border-radius:50%;'
                 f'box-shadow:0 12px 40px rgba(0,0,0,.45)">') if with_logo else ""
    align = "" if with_logo else "align-items:center;text-align:center;"
    return f"""<div class="c" style="width:{w}px;height:{h}px;background-image:url({bg(img['bg'])});
 display:flex;align-items:center;justify-content:center">
 <div style="display:flex;align-items:center;gap:56px;max-width:1120px">
  {logo_html}
  <div class="col" style="display:flex;flex-direction:column;{align}gap:{22 if tall else 16}px">
   <div class="brand"><b style="font-size:{104 if tall else 92}px">{esc(b['name'])}</b>
     <span style="font-size:30px;margin-top:10px">{esc(b['name2'])}</span></div>
   <div style="font-size:{44 if tall else 38}px;font-weight:600;opacity:.95">{esc(b['tag'])}</div>
   {chips(t['chips'], 28)}
   <div><span class="url" style="font-size:28px;padding:10px 26px">{LINK_SHORT}</span></div>
  </div>
 </div></div>"""


def tpl_event(img, lang):
    b, t, w, h = BRAND[lang], img[lang], img["w"], img["h"]
    return f"""<div class="c" style="width:{w}px;height:{h}px;background-image:url({bg(img['bg'])});
 display:flex;flex-direction:column;justify-content:center;padding:0 200px;gap:34px">
 <div style="display:flex;align-items:center;gap:22px">
  <img src="{LOGO}" style="width:120px;height:120px;border-radius:50%">
  <div class="brand"><b style="font-size:52px">{esc(b['name'])}</b><span style="font-size:24px;margin-top:6px">{esc(b['tag'])}</span></div>
 </div>
 <div><span class="kicker" style="font-size:38px;padding:12px 30px">{esc(t['kicker'])}</span></div>
 <h1 style="font-size:112px;max-width:1500px">{esc(t['headline'])}</h1>
 <div style="font-size:46px;opacity:.92;max-width:1400px">{esc(t['sub'])}</div>
 <div style="font-size:34px;font-weight:700;color:var(--gold)">{esc(t['foot'])}</div>
</div>"""


def tpl_story(img, lang):
    b, t, w, h = BRAND[lang], img[lang], img["w"], img["h"]
    return f"""<div class="c story" style="width:{w}px;height:{h}px;background-image:url({bg(img['bg'])});
 display:flex;flex-direction:column;align-items:center;text-align:center;padding:250px 80px 340px">
 <img src="{LOGO}" style="width:240px;height:240px;border-radius:50%;box-shadow:0 12px 40px rgba(0,0,0,.45)">
 <div class="brand" style="margin-top:24px"><b style="font-size:64px">{esc(b['name'])}</b><span style="font-size:28px;margin-top:8px">{esc(b['tag'])}</span></div>
 <div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:36px">
  <span class="kicker" style="font-size:38px;padding:12px 30px">{esc(t['kicker'])}</span>
  <h1 style="font-size:{88 if lang == 'ru' else 96}px">{esc(t['headline'])}</h1>
  <div style="font-size:44px;opacity:.92">{esc(t['sub'])}</div>
  <div style="justify-content:center;display:flex">{chips(t['chips'], 32)}</div>
 </div>
 <span class="url" style="font-size:40px;padding:16px 40px">{LINK_SHORT}</span>
</div>"""


TEMPLATES = {"cover": tpl_cover, "event": tpl_event, "story": tpl_story}


def template_page(img, lang):
    b = BRAND[lang]
    body = TEMPLATES[img["kind"]](img, lang)
    return f"""<!doctype html><html lang="{lang}" dir="{b['dir']}"><head><meta charset="utf-8">
<title>{esc(img['title'])} · {lang}</title><style>{BASE_CSS}</style></head><body>{body}</body></html>"""


def render(src: Path, out: Path, w: int, h: int) -> None:
    with tempfile.TemporaryDirectory() as prof:
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={prof}",
                        "--no-first-run", "--no-default-browser-check", "--force-device-scale-factor=1",
                        "--virtual-time-budget=1000", f"--window-size={w},{h}", f"--screenshot={out}", src.as_uri()],
                       check=True, capture_output=True, timeout=120)


# ---------------------------------------------------------------- index page
def fb_text(text: str, token: str) -> str:
    """Facebook does not render WhatsApp *bold*: drop the asterisks and fill the link."""
    return re.sub(r"\*([^*\n]+)\*", r"\1", text).replace(token, LINK)


def find_ad(group_id, slug):
    g = next(g for g in GROUPS if g["id"] == group_id)
    ad = next(a for a in g["ads"] if a["slug"] == slug)
    return g, ad


_n = 0


def copy_block(text, lang, label="העתקה", limit=None):
    global _n
    _n += 1
    d = BRAND[lang]["dir"]
    count = len(text)
    meter = ""
    if limit:
        cls = "ok" if count <= limit else "over"
        meter = f'<span class="meter {cls}">{count}/{limit}</span>'
    return (f'<div class="tb"><div class="text" id="t{_n}" dir="{d}" lang="{lang}">{esc(text)}</div>'
            f'<div class="row"><button data-copy="t{_n}">{label}</button>{meter}</div></div>')


def pair(he_html, ru_html):
    return (f'<div class="pair"><div><div class="lang">עברית</div>{he_html}</div>'
            f'<div><div class="lang">Русский · התרגום הוא הגרסה העברית</div>{ru_html}</div></div>')


def index_page() -> str:
    parts = []
    # images
    cards = []
    profile = ('<figure class="img"><img src="images/profile-picture.png" alt="" style="border-radius:50%">'
               '<figcaption><b>תמונת פרופיל</b><span>עמוד וקבוצה · 1024×1024. פייסבוק מציג אותה בעיגול. '
               'הלוגו שנבחר: מדע ויזמות.</span><a href="images/profile-picture.png" download>הורדה</a></figcaption></figure>')
    cards.append(profile)
    for img in IMAGES:
        for lang in LANGS:
            f = f"images/{img['id']}-{lang}.png"
            cards.append(f'<figure class="img {img["kind"]}"><img src="{f}" alt="" loading="lazy"><figcaption>'
                         f'<b>{esc(img["title"])} · {LANG_NAME[lang]}</b><span>{esc(img["where"])} · {esc(img["spec"])}</span>'
                         f'<a href="{f}" download>הורדה</a></figcaption></figure>')
    parts.append(f'<section id="images"><h2>תמונות</h2><p>פרופיל, קאברים, אירוע וסטוריז, בעברית וברוסית.</p>'
                 f'<div class="imgs">{"".join(cards)}</div></section>')

    # texts
    blocks = []
    for t in TEXTS:
        lim = t.get("limit")
        blocks.append(f'<h3>{esc(t["title"])} <small>{esc(t["where"])}{f" · עד {lim} תווים" if lim else ""}</small></h3>'
                      + pair(copy_block(t["he"], "he", limit=lim), copy_block(t["ru"], "ru", limit=lim)))
    rules = {lang: "\n\n".join(f"{i}. {a}\n{b}" for i, (a, b) in enumerate(RULES[lang], 1)) for lang in LANGS}
    blocks.append('<h3>כללי הקבוצה <small>קבוצה · בפייסבוק מוסיפים כל כלל בנפרד: כותרת ופירוט</small></h3>'
                  + pair(copy_block(rules["he"], "he", "העתקת כל הכללים"), copy_block(rules["ru"], "ru", "העתקת כל הכללים")))
    parts.append(f'<section id="texts"><h2>טקסטים לעמוד ולקבוצה</h2><p>מוכנים להדבקה. בפייסבוק אין הדגשה עם כוכביות, '
                 f'ולכן הטקסטים כתובים בלי עיצוב.</p>{"".join(blocks)}</section>')

    # calendar
    rows = []
    for c in CALENDAR:
        if not c["posts"]:
            cell = '<td colspan="2">הטקסטים בסעיף <a href="#texts">טקסטים לעמוד ולקבוצה</a>. אפשר לצרף את הקאבר של הקבוצה.</td>'
        else:
            cells = []
            for gid, slug in c["posts"]:
                g, ad = find_ad(gid, slug)
                token = g.get("link_placeholder", "{{LINK_JOIN}}")
                lang = g["lang"]
                png = f"../rechovot-tech-ads/images/ads/{gid}-{slug}.png"
                cells.append(f'<td><a class="thumb" href="{png}" download><img src="{png}" alt="" loading="lazy"></a>'
                             f'<details><summary dir="{BRAND[lang]["dir"]}">{esc(ad["kicker"])}</summary>{copy_block(fb_text(ad["text"], token), lang, "העתקת הפוסט")}'
                             f'</details><a href="{png}" download>הורדת התמונה</a></td>')
            cell = "".join(cells)
        rows.append(f'<tr><th>יום {c["day"]}</th><td class="what">{esc(c["what"])}</td>{cell}</tr>')
    parts.append('<section id="calendar"><h2>לוח פרסום להשקה: שבועיים</h2><p>הימים יחסיים: יום 1 הוא היום שבו פותחים את העמוד ואת '
                 'הקבוצה. כל פוסט מגיע עם תמונה מחבילת המודעות (1080×1350, מתאים לפיד). מפרסמים בעמוד ומשתפים לקבוצה, '
                 'בעברית ובמקביל ברוסית.</p><div class="scroll"><table class="cal"><thead><tr><th>מתי</th><th>נושא</th>'
                 '<th>עברית</th><th>Русский</th></tr></thead><tbody>' + "".join(rows) + '</tbody></table></div></section>')

    # meta ads
    ads = []
    for a in META_ADS:
        cols = {}
        for lang in LANGS:
            gid, slug = a["image"][lang]
            png = f"../rechovot-tech-ads/images/ads/{gid}-{slug}.png"
            story = f"images/{a['story']}-{lang}.png"
            fields = a[lang]
            cols[lang] = (
                f'<div class="adimgs"><a href="{png}" download><img src="{png}" alt=""></a>'
                f'<a href="{story}" download><img src="{story}" alt=""></a></div>'
                f'<div class="fl">טקסט ראשי (Primary text)</div>{copy_block(fields["primary"], lang, limit=AD_LIMITS["primary"])}'
                f'<div class="fl">כותרת (Headline)</div>{copy_block(fields["headline"], lang, limit=AD_LIMITS["headline"])}'
                f'<div class="fl">תיאור (Description)</div>{copy_block(fields["description"], lang, limit=AD_LIMITS["description"])}'
                f'<div class="fl">כפתור · קישור</div><p class="kv">{esc(fields["cta"])} · <span dir="ltr">{LINK}</span></p>')
        ads.append(f'<h3>{esc(a["title"])}</h3>' + pair(cols["he"], cols["ru"]))
    aud = "".join(f"<li>{esc(x)}</li>" for x in AUDIENCE)
    parts.append(f'<section id="ads"><h2>מודעות ממומנות (Meta Ads)</h2><p>שלוש מודעות בעברית וברוסית, בשדות של מנהל '
                 f'המודעות. המונה מציג את האורך המומלץ של Meta. כל מודעה מגיעה עם תמונה לפיד (1080×1350) ותמונה לסטורי (1080×1920).</p>'
                 f'{"".join(ads)}<h3>הצעות לקהל יעד</h3><ul class="aud">{aud}</ul></section>')
    return PAGE.format(body="".join(parts))


PAGE = """<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>רחובות טק · ערכת פייסבוק</title>
<link rel="icon" href="images/profile-picture.png"><style>
:root{{--navy:#0b1e2d;--navy2:#12304a;--orange:#ff8a1f;--teal:#1fb8a8;--ink:#13212c;--paper:#f6f4ef;--muted:#5d6b75;--line:#e2e0d9}}
*{{box-sizing:border-box}}html,body{{margin:0}}
body{{background:var(--paper);color:var(--ink);font-family:'Rubik','Arial Hebrew',Arial,sans-serif;line-height:1.55}}
header{{background:var(--navy);color:#fff}}.wrap{{max-width:1240px;margin:0 auto;padding:0 24px}}
header .wrap{{padding:40px 24px 34px;display:flex;gap:22px;align-items:center}}
header img{{width:88px;height:88px;border-radius:50%}}header h1{{margin:0;font-size:34px}}header p{{margin:6px 0 0;opacity:.85}}
header a{{color:#c9fff7}}
nav{{display:flex;gap:8px;flex-wrap:wrap;padding:14px 0}}nav a{{text-decoration:none;font-weight:600;font-size:14px;padding:7px 14px;border-radius:999px;background:#fff;color:var(--navy2);box-shadow:0 1px 4px rgba(0,0,0,.06)}}
section{{margin:26px 0 48px}}h2{{font-size:26px;margin:0 0 4px}}section>p{{color:var(--muted);margin:0 0 18px;max-width:860px}}
h3{{font-size:19px;margin:30px 0 10px}}h3 small{{font-weight:400;color:var(--muted);font-size:14px;margin-inline-start:8px}}
.imgs{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px}}
figure.img{{margin:0;background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 2px 12px rgba(11,30,45,.07);display:flex;flex-direction:column}}
figure.img img{{width:100%;display:block;background:var(--navy);object-fit:contain}}figure.story img{{max-height:420px}}
figure.img:first-child img{{width:60%;margin:20px auto}}
figcaption{{padding:12px 16px 16px;display:flex;flex-direction:column;gap:4px;font-size:14px}}figcaption span{{color:var(--muted)}}
figcaption a,td>a,.kv{{font-size:14px}}a{{color:var(--navy2)}}
.pair{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}.lang{{font-size:13px;font-weight:700;color:var(--muted);margin-bottom:6px}}
.tb{{margin-bottom:8px}}.text{{white-space:pre-wrap;background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 16px;font-size:15px}}
.text[dir=ltr]{{text-align:left}}.row{{display:flex;gap:10px;align-items:center;margin-top:8px}}
button{{font:inherit;font-size:14px;font-weight:600;border:0;border-radius:10px;padding:8px 16px;background:var(--navy);color:#fff;cursor:pointer}}
.meter{{font-size:13px;font-weight:700;padding:3px 10px;border-radius:999px}}.meter.ok{{background:#e3f7f3;color:#0b6d61}}.meter.over{{background:#ffe5e0;color:#a2271a}}
.fl{{font-size:13px;font-weight:700;margin:10px 0 4px}}.kv{{margin:0}}
.adimgs{{display:flex;gap:10px;margin-bottom:6px}}.adimgs img{{height:220px;border-radius:10px;display:block}}
.scroll{{overflow-x:auto}}table.cal{{border-collapse:collapse;width:100%;min-width:900px;background:#fff;border-radius:16px;overflow:hidden}}
.cal th,.cal td{{border-bottom:1px solid var(--line);padding:12px;text-align:start;vertical-align:top}}.cal thead th{{background:var(--navy);color:#fff}}
.cal td.what{{font-weight:600;width:180px}}.cal tbody th{{white-space:nowrap}}.thumb img{{width:120px;border-radius:8px;display:block;margin-bottom:6px}}
details summary{{cursor:pointer;font-weight:600;margin-bottom:6px}}
.aud li{{margin-bottom:6px;max-width:900px}}
footer{{border-top:1px solid var(--line);color:var(--muted);font-size:14px;padding:22px 0 40px}}
@media (max-width:800px){{.pair{{grid-template-columns:1fr}}header .wrap{{flex-direction:column;align-items:flex-start}}}}
</style></head><body>
<header><div class="wrap"><img src="images/profile-picture.png" alt=""><div><h1>רחובות טק · ערכת שיווק לפייסבוק</h1>
<p>תמונות, טקסטים, לוח פרסום ומודעות ממומנות לעמוד ולקבוצה, בעברית וברוסית. כל הקישורים מובילים ל־<span dir="ltr">linktr.ee/rehovotech</span>.
<a href="../../">חזרה לדף הבית</a></p></div></div></header>
<main class="wrap"><nav><a href="#images">תמונות</a><a href="#texts">טקסטים</a><a href="#calendar">לוח פרסום</a><a href="#ads">מודעות ממומנות</a></nav>
{body}</main>
<footer><div class="wrap">התוכן והמיתוג: כל הזכויות שמורות. קוד הבנייה: AGPL-3.0. ראו <a href="LICENSE.md">LICENSE.md</a>.
מידות התמונות מבוססות על ההמלצות של Meta, וכדאי לבדוק אותן מול הממשק לפני ההעלאה.</div></footer>
<script>
document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',async()=>{{
 const t=document.getElementById(b.dataset.copy).innerText;
 try{{await navigator.clipboard.writeText(t)}}catch(e){{const a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();document.execCommand('copy');a.remove()}}
 const o=b.textContent;b.textContent='הועתק ✓';setTimeout(()=>b.textContent=o,1500)}}));
</script></body></html>"""


def main() -> None:
    do_render = "--no-render" not in sys.argv
    (ROOT / "templates").mkdir(exist_ok=True)
    (ROOT / "images").mkdir(exist_ok=True)
    shutil.copyfile(ADS / "logos/04-science.png", ROOT / "images/profile-picture.png")
    jobs = []
    for img in IMAGES:
        for lang in LANGS:
            src = ROOT / "templates" / f"{img['id']}-{lang}.html"
            src.write_text(template_page(img, lang), encoding="utf-8")
            jobs.append((src, ROOT / "images" / f"{img['id']}-{lang}.png", img["w"], img["h"]))
    for a in META_ADS:
        for lang in LANGS:
            for k, lim in AD_LIMITS.items():
                assert len(a[lang][k]) <= lim, (a["id"], lang, k, len(a[lang][k]))
    for t in TEXTS:
        if t.get("limit"):
            assert all(len(t[lang]) <= t["limit"] for lang in LANGS), t["id"]
    (ROOT / "index.html").write_text(index_page(), encoding="utf-8")
    if do_render:
        with ThreadPoolExecutor(4) as ex:
            list(ex.map(lambda j: render(*j), jobs))
    print({"images": len(jobs), "rendered": do_render})


if __name__ == "__main__":
    main()
