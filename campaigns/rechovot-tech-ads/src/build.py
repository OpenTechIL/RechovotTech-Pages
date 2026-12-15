#!/usr/bin/env python3
"""Build the Rehovot Tech launch ads.

  python3 src/build.py [--no-render | --force-render]

Writes, per ad:
  ads/<group>/<slug>.html          poster (1080x1350) + copy-ready post text
  images/ads/<group>-<slug>.png    the poster rendered with headless Chrome
and index.html. Copy lives in src/ads.py; artwork in images/gen/.
"""
import html
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from ads import GROUPS  # noqa: E402

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
W, H = 1080, 1350

UI = {
    "he": {"dir": "rtl", "brand": "רחובות טק", "brand2": "Rehovot Tech",
           "tag": "קהילת ההייטק של רחובות והסביבה",
           "cta": "הצטרפו לקהילה · ללא תשלום",
           "copy": "העתקת הטקסט", "copied": "הועתק ✓",
           "link": "קישור להצטרפות (יחליף את {{LINK_JOIN}} בהעתקה)",
           "png": "הורדת התמונה (PNG)", "post": "טקסט הפוסט", "back": "כל המודעות"},
    "ru": {"dir": "ltr", "brand": "Rehovot Tech", "brand2": "רחובות טק",
           "tag": "Сообщество хайтека Реховота и окрестностей",
           "cta": "Вступайте · бесплатно",
           "copy": "העתקת הטקסט", "copied": "הועתק ✓",
           "link": "קישור להצטרפות (יחליף את {{LINK_JOIN}} בהעתקה)",
           "png": "הורדת התמונה (PNG)", "post": "טקסט הפוסט (רוסית)", "back": "כל המודעות"},
}

CSS = """
:root{--navy:#0b1e2d;--navy2:#12304a;--orange:#ff8a1f;--teal:#1fb8a8;--ink:#13212c;--paper:#f6f4ef;--muted:#5d6b75}
*{box-sizing:border-box}
html,body{margin:0;background:var(--paper);color:var(--ink);font-family:'Rubik','Arial Hebrew',Arial,sans-serif}
.poster{position:relative;width:1080px;height:1350px;overflow:hidden;background:var(--navy) center/cover no-repeat;color:#fff}
.poster::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,20,32,.55) 0%,rgba(8,20,32,.05) 16%,rgba(8,20,32,.10) 34%,rgba(8,20,32,.78) 52%,rgba(8,20,32,.96) 70%,#08141f 100%)}
.poster>*{position:relative}
.top{display:flex;align-items:center;gap:20px;padding:54px 64px 0}
.mark{width:84px;height:84px;border-radius:22px;background:linear-gradient(135deg,var(--orange),#ffb347);display:grid;place-items:center;box-shadow:0 8px 30px rgba(0,0,0,.35)}
.mark svg{width:52px;height:52px}
.brand b{display:block;font-size:46px;font-weight:800;letter-spacing:-.5px;line-height:1}
.brand span{display:block;font-size:22px;opacity:.85;margin-top:6px}
.body{position:absolute;inset:auto 0 0 0;padding:0 64px 56px}
.kicker{display:inline-block;background:var(--orange);color:#1b1206;font-weight:700;font-size:30px;padding:10px 24px;border-radius:999px;margin-bottom:26px}
h1{font-size:74px;line-height:1.08;font-weight:800;margin:0 0 24px;letter-spacing:-1px;text-wrap:balance}
.sub{font-size:31px;line-height:1.35;opacity:.92;margin:0 0 28px;max-width:920px}
.chips{display:flex;flex-wrap:wrap;gap:12px;margin-bottom:34px}
.chips span{border:2px solid rgba(31,184,168,.9);color:#c9fff7;font-size:25px;font-weight:600;padding:8px 20px;border-radius:999px;background:rgba(31,184,168,.12)}
.cta{display:flex;justify-content:space-between;align-items:center;gap:20px;background:#fff;color:var(--navy);border-radius:22px;padding:22px 30px}
.cta b{font-size:34px;font-weight:800}
.page{display:grid;grid-template-columns:minmax(0,648px);gap:32px;padding:32px;justify-content:center}
.panel{background:#fff;border-radius:18px;box-shadow:0 4px 24px rgba(0,0,0,.08);padding:28px;max-width:640px;width:100%;direction:rtl}
.panel h2{margin:0 0 4px;font-size:22px}.panel .meta{color:var(--muted);font-size:14px;margin-bottom:18px}
.panel .note{background:#fff6ec;border-radius:10px;padding:12px 14px;font-size:14px;color:#7a4a14;margin-bottom:16px}
.text{white-space:pre-wrap;font-size:16px;line-height:1.6;background:#f3f6f8;border-radius:12px;padding:18px;border:1px solid #e3e8ec}
.text[dir=ltr]{text-align:left}
.translation{margin-top:24px;padding-top:20px;border-top:1px solid #dce4e8}
.translation h3{font-size:18px;margin:0 0 10px}
label{display:block;font-size:13px;color:var(--muted);margin:16px 0 6px}
input{width:100%;font:inherit;font-size:15px;padding:10px 12px;border:1px solid #cfd8de;border-radius:10px;direction:ltr}
.btns{display:flex;gap:10px;margin-top:14px;flex-wrap:wrap}
.btns a,.btns button{font:inherit;font-size:15px;font-weight:600;border:0;border-radius:10px;padding:11px 18px;cursor:pointer;text-decoration:none}
.btns button{background:var(--navy);color:#fff}.btns a{background:#eef2f5;color:var(--navy)}
.poster-wrap{width:100%;max-width:648px;aspect-ratio:4/5;overflow:hidden;border-radius:18px;box-shadow:0 8px 30px rgba(0,0,0,.18)}
.poster-wrap img{display:block;width:100%;height:100%;object-fit:contain}
@media (min-width:1360px){.page{grid-template-columns:minmax(0,648px) minmax(0,640px);align-items:start}}
@media (max-width:700px){.page{padding:16px}.poster-wrap{width:100%}}
"""

MARK = ('<svg viewBox="0 0 52 52" fill="none" stroke="#0b1e2d" stroke-width="4" stroke-linecap="round">'
        '<circle cx="14" cy="16" r="6"/><circle cx="38" cy="16" r="6"/><circle cx="26" cy="38" r="6"/>'
        '<path d="M19 19l4 13M33 19l-4 13M20 16h12"/></svg>')

JS = """
const KEY=document.body.dataset.storage;const TOKEN=document.body.dataset.token;const inp=document.getElementById('link');
try{inp.value=localStorage.getItem(KEY)||''}catch(e){}
inp.addEventListener('input',()=>{try{localStorage.setItem(KEY,inp.value)}catch(e){}});
document.querySelectorAll('[data-copy-target]').forEach(btn=>btn.addEventListener('click',async e=>{
  const link=inp.value.trim();
  if(!(link.startsWith('https://')||link.startsWith('http://'))){inp.focus();alert('יש להזין קישור תקין לפני ההעתקה');return;}
  const t=document.getElementById(btn.dataset.copyTarget).innerText.replaceAll(TOKEN,link);
  try{await navigator.clipboard.writeText(t)}catch(err){
    const ta=document.createElement('textarea');ta.value=t;document.body.appendChild(ta);ta.select();document.execCommand('copy');ta.remove();
  }
  const b=e.currentTarget,o=b.textContent;b.textContent=b.dataset.ok;setTimeout(()=>b.textContent=o,1500)}));
"""


def poster(ad: dict, ui: dict, img: str) -> str:
    chips = "".join(f"<span>{html.escape(c)}</span>" for c in ad["chips"])
    cta = ad.get("cta", ui["cta"])
    cta_html = f'<div class="cta"><b>{html.escape(cta)}</b></div>' if cta else ""
    return f"""<div class="poster" dir="{ui['dir']}" style="background-image:url('{img}')">
  <div class="top"><div class="mark">{MARK}</div>
    <div class="brand"><b>{ui['brand']}</b><span>{ui['brand2']} · {ui['tag']}</span></div></div>
  <div class="body">
    <div class="kicker">{html.escape(ad['kicker'])}</div>
    <h1>{ad['headline']}</h1>
    <p class="sub">{html.escape(ad['sub'])}</p>
    <div class="chips">{chips}</div>
    {cta_html}
  </div>
</div>"""


def head(title: str, lang: str, dir_: str) -> str:
    return (f'<!doctype html><html lang="{lang}" dir="{dir_}"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{html.escape(title)}</title>'
            f'<style>{CSS}</style></head>')


def ad_page(group: dict, i: int, ad: dict) -> str:
    ui = UI[group["lang"]]
    img = f"../../images/gen/{ad.get('background', group['id'])}.png"
    png = f"../../images/ads/{group['id']}-{ad['slug']}.png"
    tdir = "ltr" if group["lang"] == "ru" else "rtl"
    token = group.get("link_placeholder", "{{LINK_JOIN}}")
    storage_key = group.get("storage_key", "rt-join-link")
    link_label = group.get("link_label", ui["link"])
    translation = (
        '<div class="translation"><h3>תרגום לעברית</h3>'
        f'<div class="text" id="translation" dir="rtl">{html.escape(ad["translation"])}</div>'
        '<div class="btns"><button data-copy-target="translation" data-ok="הועתק ✓">העתקת התרגום לעברית</button></div></div>'
    ) if ad.get("translation") else ""
    return head(f"רחובות טק · {group['name']} · {i}", "he", "rtl") + f"""<body data-token="{html.escape(token)}" data-storage="{html.escape(storage_key)}">
{poster(ad, ui, img)}
<div class="page">
  <div class="poster-wrap"><img src="{png}" alt="תצוגה מקדימה של המודעה"></div>
  <div class="panel">
    <h2>{html.escape(group['name'])} · מודעה {i} מתוך {len(group['ads'])}</h2>
    <div class="meta">{ad['slug']} · <a href="../../index.html">{ui['back']}</a></div>
    <div class="note">{html.escape(group['note'])}</div>
    <div><b>{ui['post']}</b></div>
    <div class="text" id="post" dir="{tdir}">{html.escape(ad['text'])}</div>
    <label for="link">{html.escape(link_label)}</label>
    <input id="link" placeholder="https://…">
    <div class="btns"><button id="copy" data-copy-target="post" data-ok="{ui['copied']}">{ui['copy']}</button>
      <a href="{png}" download>{ui['png']}</a></div>
    {translation}
  </div>
</div>
<style>body>.poster{{display:none}}body.render>.poster{{display:block}}body.render>.page{{display:none}}</style>
<script>if(location.hash==='#render')document.body.classList.add('render');{JS}</script>
</body></html>"""


def index_page() -> str:
    rows = []
    for g in GROUPS:
        cards = "".join(
            f'<a class="card" href="ads/{g["id"]}/{ad["slug"]}.html"><img src="images/ads/{g["id"]}-{ad["slug"]}.png" alt="">'
            f'<span>{i}. {"שגרירים · " if i == 6 and g["id"] != "06-founding" else ""}{html.escape(ad["kicker"])}</span></a>'
            for i, ad in enumerate(g["ads"], 1))
        rows.append(f'<section><h2>{html.escape(g["name"])}</h2><p>{html.escape(g["note"])}</p><div class="grid">{cards}</div></section>')
    css = """body{padding:32px;max-width:1400px;margin:auto}h1{font-size:34px;margin:0 0 6px}section{margin:36px 0}
h2{margin:0 0 4px}p{color:var(--muted);margin:0 0 14px}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:16px}
.card{background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 3px 14px rgba(0,0,0,.08);text-decoration:none;color:var(--ink);display:flex;flex-direction:column}
.card img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block}.card span{padding:10px 12px;font-size:14px;font-weight:600}
@media (max-width:700px){body{padding:16px}}"""
    return head("רחובות טק · מודעות השקה", "he", "rtl") + f"""<body><style>{css}</style>
<h1>רחובות טק · מודעות השקה, צוות הקמה והתנדבות</h1><p>50 מודעות: 30 לקהלי הפרסום, 10 לגיבוש צוות ההקמה ו־10 לגיוס מתנדבים. למודעות ברוסית יש גם תרגום לעברית. לחיצה על מודעה פותחת את הטקסט להעתקה ואת התמונה להורדה.</p>
<p><a href="logos/index.html">חמש וריאציות ללוגו קבוצת הוואטסאפ</a> · <a href="group-description.txt">תיאור הקבוצה, הכללים והסרת האחריות</a></p>
{''.join(rows)}</body></html>"""


def render(src: Path, out: Path) -> None:
    import tempfile
    with tempfile.TemporaryDirectory() as prof:
        _render(src, out, prof)


def _render(src: Path, out: Path, prof: str) -> None:
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={prof}",
                    "--no-first-run", "--no-default-browser-check",
                    "--force-device-scale-factor=1", "--virtual-time-budget=1000",
                    f"--window-size={W},{H}", f"--screenshot={out}", src.as_uri() + "#render"],
                   check=True, capture_output=True, timeout=120)


def main() -> None:
    do_render = "--no-render" not in sys.argv
    force_render = "--force-render" in sys.argv
    (ROOT / "images/ads").mkdir(parents=True, exist_ok=True)
    jobs = []
    for g in GROUPS:
        assert len(g["ads"]) == (5 if g["id"] in ("06-founding", "07-founding-ru", "08-volunteers-he", "09-volunteers-ru") else 6), g["id"]
        d = ROOT / "ads" / g["id"]
        d.mkdir(parents=True, exist_ok=True)
        for i, ad in enumerate(g["ads"], 1):
            assert g.get("link_placeholder", "{{LINK_JOIN}}") in ad["text"], ad["slug"]
            background = ad.get("background", g["id"])
            assert (ROOT / f"images/gen/{background}.png").exists(), background
            p = d / f"{ad['slug']}.html"
            p.write_text(ad_page(g, i, ad), encoding="utf-8")
            jobs.append((p, ROOT / f"images/ads/{g['id']}-{ad['slug']}.png"))
    (ROOT / "index.html").write_text(index_page(), encoding="utf-8")
    if do_render:
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(5) as ex:
            list(ex.map(lambda j: render(*j), (j for j in jobs if force_render or not j[1].exists())))
    print(json.dumps({"ads": len(jobs), "rendered": do_render}))


if __name__ == "__main__":
    main()
