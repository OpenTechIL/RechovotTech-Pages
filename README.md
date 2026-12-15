# RechovotTech-Pages

דפים, כלים וחומרי קהילה של **רחובות טק**, קהילת ההייטק של רחובות והסביבה. האתר מתפרסם ב־GitHub Pages:
**https://opentechil.github.io/RechovotTech-Pages/**

## מבנה

| תיקייה | מה יש בה |
|---|---|
| `index.html` | דף הבית: כל הקטגוריות |
| `campaigns/` | קמפיינים וחומרי קהילה: [חבילת מודעות ההשקה](campaigns/rechovot-tech-ads/) ו[ערכת השיווק לפייסבוק](campaigns/facebook-kit/) |
| `tools/` | כלי ווב (בקרוב) |
| `links/` | קישורים שימושיים (בקרוב) |
| `wiki/` | בסיס הידע: LLM Wiki בפורמט [OKF v0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md), כולל קטלוג של הדפים באתר |
| `raw/` | מקורות גולמיים שה־wiki נבנה מהם. אף אחד לא עורך אותם |
| `AGENTS.md` | הכללים לסוכני AI שמתחזקים את ה־wiki ואת האתר |
| `LICENSES/` | הטקסטים המלאים של הרישיונות |

## רישיונות: המאגר מעורב

**אין למאגר רישיון אחד.** כל תיקייה מציינת את הרישיון שלה בקובץ `LICENSE.md`.

- **קוד פתוח** מתפרסם ברישיון **AGPL-3.0** ([LICENSES/AGPL-3.0.txt](LICENSES/AGPL-3.0.txt)), אלא אם צוין אחרת.
- **תוכן ומיתוג** (טקסטים, תמונות, לוגואים) מתפרסמים לפי הרישיון שמצוין בתיקייה. למשל, התוכן של [חבילת מודעות ההשקה](campaigns/rechovot-tech-ads/LICENSE.md) מוגן: כל הזכויות שמורות.
- `raw/okf-spec-v0.3.md` הוא עותק של מפרט OKF, ברישיון Apache-2.0.
- תיקייה שאין בה `LICENSE.md`: **כל הזכויות שמורות**, עד שיוחלט אחרת.

## הוספת דף או כלי

1. יוצרים תיקייה תחת הקטגוריה המתאימה, עם `index.html` משלה. משתמשים בנתיבים יחסיים בלבד.
2. מוסיפים `LICENSE.md` לתיקייה.
3. מוסיפים כרטיס לדף הבית (`index.html`).
4. מוסיפים מושג קטלוג ב־`wiki/catalog/` ומריצים את הבודק:
   ```bash
   agentry sync   # מתקין את כישורי ה־OKF אל .claude/skills
   python3 .claude/skills/okf-generate/scripts/validate.py wiki
   ```

---

**English:** Pages, web tools and community material for Rechovot Tech, published with GitHub Pages. This is a **mixed-license** repository. Open-source code is AGPL-3.0, and each folder's `LICENSE.md` states the license for its content. A folder without a `LICENSE.md` is all rights reserved.
