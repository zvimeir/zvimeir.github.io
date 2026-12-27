---
title: "מערכת הסוכנים שלי"
summary: "מערכת פרטית של סוכני AI שמנהלת את הפרויקטים שלי דרך צ'אט טלגרם אחד, והארכיטקטורה שמאפשרת להריץ אותה כל יום בעלות סבירה."
pitch: "כל הודעה גרמה לסוכן שלי לקרוא מחדש את כל ההיסטוריה. אז מדדתי כמה זה עולה."
role: "[להשלמה]"
stack: [{"name":"Claude Code","why":"סוכן האב, הסוכנים הקבועים ותתי־סוכנים טריים"},{"name":"Codex","why":"כוח עבודה נוסף על מכסה נפרדת, בתיקייה מבודדת"},{"name":"Telegram","why":"הערוץ היחיד ביני לבין המערכת"},{"name":"Python (ספרייה סטנדרטית)","why":"מתזמן, כרטיסים ומד הקשר, בלי מודל בלולאה"},{"name":"Raspberry Pi","why":"תשתית ביתית וריצת paper trading שפועלת כל הזמן"},{"name":"faster-whisper","why":"תמלול מקומי וחינמי של הודעות קוליות"}]
coverAlt: "תרשים: המשתמש מדבר בטלגרם עם סוכן אב אחד, שממנו מתפצלים עשרה סוכנים קבועים, ומתחת לכל אחד עובדים זמניים."
heroAlt: "תרשים: המשתמש מדבר בטלגרם עם סוכן אב אחד, שממנו מתפצלים עשרה סוכנים קבועים, ומתחת לכל אחד עובדים זמניים."
caption: "קול אחד, הרבה ידיים: סוכן האב הוא היחיד שמדבר איתי."
---

<p class="hook">ביום גרוע, כל הודעה ששלחתי לסוכן שלי גרמה לו לקרוא מחדש חצי מיליון טוקנים.</p>

אני מנהל את הפרויקטים שלי דרך מערכת פרטית של סוכני AI: סוכן קריירה, סוכן מחקר פיננסי שסוחר ב־paper trading, סוכן לתשתית ה־Raspberry Pi בבית, סוכן לאתר הזה, סוכן לרעיונות ועוד כמה. אני מדבר רק עם אחד מהם, בטלגרם. הדף הזה עוסק בארכיטקטורה, ובכמה החלטות שהפכו את המערכת לזולה ושקטה מספיק כדי לרוץ כל יום.

## קול אחד, הרבה ידיים

יש **סוכן אב** אחד. הוא היחיד שמדבר איתי. תפקידו להבין מה אני רוצה, להעביר את זה לעובד המתאים, לבדוק את התוצאה ולדווח.

מתחתיו יש **סוכנים קבועים**, ולכל אחד זהות, קובץ משימה וזיכרון משלו. סוכן קבוע הוא זהות, לא מופע של מודל: אפשר להחליף את המופע בכל רגע, כי כל מה שהוא צריך נמצא בקבצים. מתחתם יש **עובדים זמניים**, תת־סוכן Claude טרי או עובד Codex על מנוי נפרד, שמוגבל לתיקיית המשימה שלו.

<div class="beat stacked">
<p>כל העברה עובדת לפי אותו חוזה: למטה יורדים המשימה ורק ההקשר הנחוץ לה, ולמעלה עולה דוח של עמוד לכל היותר.</p>
<figure class="shot"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 560" role="img" aria-labelledby="flowht flowhd" style="display:block;width:100%;max-width:600px;height:auto;margin:0 auto;font-family:inherit" direction="rtl"><title id="flowht">איך בקשה או אירוע מתוזמן עוברים במערכת</title><desc id="flowhd">הודעת טלגרם או בדיקת מתזמן מגיעות לסוכן האב. המתזמן הוא קוד, ושותק אלא אם הבדיקה מסתיימת ב-exit 1. סוכן האב קורא מצב קצר, פותח כרטיס ומעביר את המשימה, רק עם ההקשר הנחוץ, לסוכן קבוע, לתת-סוכן Claude או לעובד Codex. חוזר דוח של עמוד לכל היותר, סוכן האב מאמת אותו ושולח תשובה אחת.</desc><defs><marker id="ahh" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#5cc8a8"/></marker><marker id="ahhm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#9aa3ae"/></marker></defs><rect x="240" y="10" width="190" height="58" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="335" y="35" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">הודעה בטלגרם</text><text x="335" y="53" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">ממני</text><rect x="10" y="10" width="190" height="58" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="105" y="35" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">בדיקת מתזמן</text><text x="105" y="53" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">קוד, פעם בדקה</text><rect x="10" y="92" width="140" height="44" rx="10" fill="#171b1f" stroke="#9aa3ae" stroke-width="1.5" stroke-dasharray="4 4"/><text x="80" y="111" text-anchor="middle" font-size="13" font-weight="600" fill="#e8eaed">exit 0</text><text x="80" y="127" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">שקט · 0 טוקנים</text><path d="M105 68 L80 90" fill="none" stroke="#9aa3ae" stroke-opacity="0.7" stroke-width="1.8" marker-end="url(#ahhm)"/><path d="M335 68 L335 160" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahh)"/><path d="M170 68 L170 160" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahh)"/><rect x="23.039999999999992" y="142.5" width="129.92000000000002" height="20.5" rx="6" fill="#0f1214"/><text x="88" y="156" text-anchor="middle" font-size="11.5" fill="#5cc8a8">exit 1 מעיר את האב</text><rect x="40" y="162" width="360" height="74" rx="10" fill="#143029" stroke="#5cc8a8" stroke-width="2"/><text x="220" y="186" text-anchor="middle" font-size="17" font-weight="600" fill="#e8eaed">סוכן האב</text><text x="220" y="204" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9fd9c6">קורא מצב קצר</text><text x="220" y="222" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9fd9c6">פותח כרטיס · בוחר מי מבצע</text><path d="M220 236 L363 286" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahh)"/><rect x="296" y="288" width="134" height="78" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="363" y="315" text-anchor="middle" font-size="14" font-weight="600" fill="#e8eaed">סוכן קבוע</text><text x="363" y="332" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">זהות וזיכרון</text><text x="363" y="349" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">משלו</text><path d="M220 236 L220 286" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahh)"/><rect x="153" y="288" width="134" height="78" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="220" y="315" text-anchor="middle" font-size="14" font-weight="600" fill="#e8eaed">תת-סוכן Claude</text><text x="220" y="332" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">מופע טרי</text><text x="220" y="349" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">Sonnet לטריאז'</text><path d="M220 236 L77 286" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahh)"/><rect x="10" y="288" width="134" height="78" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="77" y="315" text-anchor="middle" font-size="14" font-weight="600" fill="#e8eaed">עובד Codex</text><text x="77" y="332" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">מכסה נפרדת</text><text x="77" y="349" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">תיקייה מבודדת</text><rect x="136" y="251.5" width="168.00000000000003" height="21.5" rx="6" fill="#0f1214"/><text x="220" y="266" text-anchor="middle" font-size="12.5" fill="#5cc8a8">משימה + רק ההקשר הנחוץ</text><path d="M363 366 L290 418" fill="none" stroke="#9aa3ae" stroke-opacity="0.6" stroke-width="1.8" marker-end="url(#ahhm)"/><path d="M220 366 L220 418" fill="none" stroke="#9aa3ae" stroke-opacity="0.6" stroke-width="1.8" marker-end="url(#ahhm)"/><path d="M77 366 L150 418" fill="none" stroke="#9aa3ae" stroke-opacity="0.6" stroke-width="1.8" marker-end="url(#ahhm)"/><rect x="142.44" y="382" width="155.12" height="21" rx="6" fill="#0f1214"/><text x="220" y="396" text-anchor="middle" font-size="12" fill="#9aa3ae">דוח של עמוד לכל היותר</text><rect x="40" y="420" width="360" height="58" rx="10" fill="#143029" stroke="#5cc8a8" stroke-width="2"/><text x="220" y="445" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">סוכן האב מאמת</text><text x="220" y="463" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9fd9c6">בדיקות עוברות · diff סביר · פריסה נרשמה</text><path d="M220 478 L220 502" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahh)"/><rect x="110" y="504" width="220" height="40" rx="20" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="220" y="529" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">תשובה אחת בטלגרם</text></svg><figcaption>הודעה או בדיקה מתוזמנת מגיעות לסוכן האב, יורדות עם הקשר מינימלי וחוזרות כדוח קצר שסוכן האב מאמת.</figcaption></figure>
</div>

סוכן האב לא מסתפק במילה של העובד. לפני שהוא אומר לי שמשהו תוקן, הבדיקות צריכות לעבור, השינוי צריך להיות הגיוני והפריסה צריכה להירשם. וסוכנים חדשים לא צצים סתם: סוכן האב כותב אפיון קצר, אני מאשר, והסוכן עובר משימת ניסיון לפני שהוא מסומן כפעיל.

## הבעיה: שיחה אחת שלא נגמרה

המערכת עבדה. ואז תקציב הטוקנים השבועי שלי נגמר באמצע השבוע.

הנחתי שהסיבה מתוחכמת, למשל זיכרון שצריך לדחוס. אז מדדתי, מתוך התמלילים ש־Claude Code כבר שומר בדיסק. ב־21 הימים שלפני התיקון, סוכן האב עמד בממוצע על **275 אלף טוקנים של הקשר בכל קריאה למודל**, ובשיא על 742 אלף. ביום הגרוע ביותר הוא קרא כ־113 מיליון טוקני קלט כדי לכתוב כ־110 אלף.

כמעט כל זה היה קריאה חוזרת. המפעיל המשיך כל פעם את אותה שיחה, כך שכל הודעת טלגרם, כל התראה מהמתזמן וכל קריאה לכלי טענו מחדש את כל ההיסטוריה.

> ההחלטה היקרה ביותר במערכת הייתה דגל הפעלה אחד.

## התיקון: מצב קטן, סשנים קצרים

לתיקון היו שני חלקים: לשמור את המצב קטן, ולמנוע מהשיחה לחיות לנצח.

לזיכרון יש היום שלוש שכבות. **‏L1** הוא המצב הנוכחי (מה בעבודה, מה מחכה לי, כללי עבודה קבועים), מוגבל לכ־4.5KB ונטען לכל סשן חדש. **‏L2** הוא היומן וההחלטות, ונפתח רק כשמשימה צריכה אותם. **‏L3** הוא הארכיון, כולל ההתכתבות המלאה איתי, שנשמרת מילה במילה.

בכל גבול משימה סוכן האב מעדכן את L1 ואת היומן, ואז **מסיים את הסשן של עצמו בכוונה**. המפעיל פותח סשן טרי, שמתחיל רק מ־L1. מד הקשר מזכיר ב־60 אלף טוקנים ומתעקש ב־150 אלף.

## הגרסה המפוארת הפסידה

התוכנית על הנייר הייתה מנהל זיכרון מלא, עם שליפה בשכבות ומצב בגרסאות. לפני שבניתי אותו לתוך סוכן האב, בדקתי אותו בסביבה מבודדת מול גרסה פשוטה יותר, על אותן משימות.

הגרסה השכבתית קיצרה את הקשר הפתיחה בכ־77% ונשארה נכונה. היא גם צרכה **92% יותר טוקני קלט בסך הכול**, כי שליפת השכבות העמוקות עלתה יותר ממה שחסכה. זה היה מבחן קטן, שני תרחישים, ולכן הוא מוכיח מעט. אבל זה הספיק כדי להשאיר את הגרסה הפשוטה בשימוש, ואת המנהל המלא כניסוי להמשך.

## מה השתנה, במספרים

אותה מדידה, אותה שיחה ראשית, השבוע שאחרי השינוי מול 21 הימים שלפניו:

- **הקשר ממוצע לקריאה:** 275 אלף ← 74 אלף.
- **שיא הקשר:** 742 אלף ← 204 אלף.
- **טוקני קלט לכל טוקן פלט:** 496 ← 175.
- **ביום פעיל:** בערך פי שניים פלט, עם 25% פחות קלט.

הממוצע עדיין מעל יעד ה־30–60 אלף, אבל כ־98% מקריאות המד נשארו מתחת לתקרה של 150 אלף. העבודה של Codex רצה על מכסה משלה ואינה כלולה במספרים האלה.

## שקט צריך להיות חינם

עבודה מתוזמנת נהגה להעיר את סוכן האב עם הנחיות ארוכות. היום המתזמן הוא קוד פשוט שבודק פעם בדקה, עם חוזה פשוט: **‏exit 0 אומר שלא קרה כלום ועולה אפס טוקנים; ‏exit 1 מעיר את סוכן האב עם הפלט של הפקודה.** מתוך 56 הטריגרים הפעילים, 22 הם קוד בלבד. ריצת נתוני המניות הלילית, למשל, צריכה מודל רק כשהיא נכשלת.

אותו רעיון עובר בכל המערכת: אם סקריפט יכול לעשות את זה, סקריפט עושה את זה, ועבודה שגרתית הולכת למודל הזול ביותר שמתאים.

## מה למדתי

**למדוד לפני שמייעלים.** העלות האמיתית הייתה דגל הפעלה אחד, לא תכנון הזיכרון.

**לתת לגרסה הפשוטה קרב הוגן.** מורכבות צריכה לנצח אותה על אותן משימות. כאן היא עוד לא ניצחה.

**מה שלא כתוב במקום עם אינדקס, לא קיים.** פעם משימה נשכחה כי היא הייתה רשומה רק בהערה צדדית. היום כל העברה מקבלת כרטיס.

**האדם שומר את ההחלטות הבלתי הפיכות.** סוכנים מציעים, בונים ומאמתים. אני מאשר את מה שאי אפשר לבטל: לשלוח, לפרסם, לקנות, למחוק או לשנות את הכללים.

## עדיין מתוכנן

מנהל הזיכרון השכבתי המלא, לבדיקה חוזרת עם היסטוריה גדולה יותר, והחלפה אוטומטית של סוכן האב עצמו, שנשארת ידנית עד שתוכח מסירת הודעות אמינה, כי טלגרם הוא הממשק היחיד שלי.
