---
title: "מערכת הסוכנים שלי"
summary: "מערכת פרטית של סוכני AI שמנהלת את הפרויקטים שלי דרך צ'אט טלגרם אחד, והארכיטקטורה שמאפשרת להריץ אותה כל יום בעלות סבירה."
pitch: "כל הודעה גרמה לסוכן שלי לקרוא מחדש את כל ההיסטוריה. אז מדדתי כמה זה עולה."
role: "זיהיתי את הבעיה, כתבתי את האפיון לארכיטקטורת הזיכרון וקבעתי את היעדים ואת תנאי האישור. דרשתי בדיקה אמיתית של מחזור הסשן, והחלטתי להשאיר את הגרסה הפשוטה אחרי הניסוי. את המדידות, הבנייה והניסויים ביצעו סוכנים."
stack: [{"name":"Claude Code","why":"סוכן האב, הסוכנים הקבועים ותתי־סוכנים טריים"},{"name":"Codex","why":"כוח עבודה נוסף על מכסה נפרדת, בתיקייה מבודדת"},{"name":"Telegram","why":"הערוץ היחיד ביני לבין המערכת"},{"name":"Python (ספרייה סטנדרטית)","why":"מתזמן, כרטיסים ומד הקשר, בלי מודל בלולאה"},{"name":"Raspberry Pi","why":"תשתית ביתית וריצת paper trading שפועלת כל הזמן"},{"name":"faster-whisper","why":"תמלול מקומי וחינמי של הודעות קוליות"}]
coverAlt: "תרשים: המשתמש מדבר בטלגרם עם סוכן אב אחד, שממנו מתפצלים עשרה סוכנים קבועים, ומתחת לכל אחד עובדים זמניים."
heroAlt: "תרשים: המשתמש מדבר בטלגרם עם סוכן אב אחד, שממנו מתפצלים עשרה סוכנים קבועים, ומתחת לכל אחד עובדים זמניים."
caption: "קול אחד, הרבה ידיים: סוכן האב הוא היחיד שמדבר איתי."
---

<p class="hook">ביום גרוע, כל הודעה ששלחתי לסוכן שלי גרמה לו לקרוא מחדש חצי מיליון טוקנים.</p>

אני מנהל את הפרויקטים שלי דרך מערכת פרטית של סוכני AI: סוכן קריירה, סוכן מחקר פיננסי, סוכן לתשתית בבית, סוכן לאתר הזה ועוד. זה לא צ'אט: כל סוכן מקבל משימה, כללים ורף איכות, עובד לבד ומחזיר תוצאה לבדיקה. אני מדבר רק עם אחד מהם, בטלגרם.

## קול אחד, הרבה ידיים

יש **סוכן אב** אחד, והוא היחיד שמדבר איתי: מעביר כל משימה לעובד המתאים, בודק את התוצאה ומדווח.

בהתחלה הוא עשה הרבה בעצמו. אז שאלתי אותו: כל משימת צד, אתה עושה לבד? זה מנפח לך את ההקשר. לא עדיף לפתוח סוכן משנה לכל בקשה, ואתה תנהל? מאז כל משימת צד עוברת לעובד.

מתחתיו יש **סוכנים קבועים**, שהזהות, המשימה והזיכרון שלהם שמורים בקבצים, ומתחתם **עובדים זמניים**: תת־סוכן Claude טרי, או עובד Codex בתיקייה מבודדת.

<div class="beat stacked">
<p>כל העברה עובדת לפי אותו חוזה: למטה יורדים המשימה ורק ההקשר הנחוץ לה, ולמעלה עולה דוח של עמוד לכל היותר.</p>
<figure class="shot"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 560" role="img" aria-labelledby="flowht flowhd" style="display:block;width:100%;max-width:600px;height:auto;margin:0 auto;font-family:inherit" direction="rtl"><title id="flowht">איך בקשה או אירוע מתוזמן עוברים במערכת</title><desc id="flowhd">הודעת טלגרם או בדיקת מתזמן מגיעות לסוכן האב. המתזמן הוא קוד, ושותק אלא אם הבדיקה מסתיימת ב-exit 1. סוכן האב קורא מצב קצר, פותח כרטיס ומעביר את המשימה, רק עם ההקשר הנחוץ, לסוכן קבוע, לתת-סוכן Claude או לעובד Codex. חוזר דוח של עמוד לכל היותר, סוכן האב מאמת אותו ושולח תשובה אחת.</desc><defs><marker id="ahh" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#5cc8a8"/></marker><marker id="ahhm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#9aa3ae"/></marker></defs><rect x="240" y="10" width="190" height="58" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="335" y="35" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">הודעה בטלגרם</text><text x="335" y="53" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">ממני</text><rect x="10" y="10" width="190" height="58" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="105" y="35" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">בדיקת מתזמן</text><text x="105" y="53" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">קוד, פעם בדקה</text><rect x="10" y="92" width="140" height="44" rx="10" fill="#171b1f" stroke="#9aa3ae" stroke-width="1.5" stroke-dasharray="4 4"/><text x="80" y="111" text-anchor="middle" font-size="13" font-weight="600" fill="#e8eaed">exit 0</text><text x="80" y="127" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">שקט · 0 טוקנים</text><path d="M105 68 L80 90" fill="none" stroke="#9aa3ae" stroke-opacity="0.7" stroke-width="1.8" marker-end="url(#ahhm)"/><path d="M335 68 L335 160" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahh)"/><path d="M170 68 L170 160" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahh)"/><rect x="23.039999999999992" y="142.5" width="129.92000000000002" height="20.5" rx="6" fill="#0f1214"/><text x="88" y="156" text-anchor="middle" font-size="11.5" fill="#5cc8a8">exit 1 מעיר את האב</text><rect x="40" y="162" width="360" height="74" rx="10" fill="#143029" stroke="#5cc8a8" stroke-width="2"/><text x="220" y="186" text-anchor="middle" font-size="17" font-weight="600" fill="#e8eaed">סוכן האב</text><text x="220" y="204" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9fd9c6">קורא מצב קצר</text><text x="220" y="222" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9fd9c6">פותח כרטיס · בוחר מי מבצע</text><path d="M220 236 L363 286" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahh)"/><rect x="296" y="288" width="134" height="78" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="363" y="315" text-anchor="middle" font-size="14" font-weight="600" fill="#e8eaed">סוכן קבוע</text><text x="363" y="332" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">זהות וזיכרון</text><text x="363" y="349" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">משלו</text><path d="M220 236 L220 286" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahh)"/><rect x="153" y="288" width="134" height="78" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="220" y="315" text-anchor="middle" font-size="14" font-weight="600" fill="#e8eaed">תת-סוכן Claude</text><text x="220" y="332" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">מופע טרי</text><text x="220" y="349" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">Sonnet לטריאז'</text><path d="M220 236 L77 286" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahh)"/><rect x="10" y="288" width="134" height="78" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="77" y="315" text-anchor="middle" font-size="14" font-weight="600" fill="#e8eaed">עובד Codex</text><text x="77" y="332" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">מכסה נפרדת</text><text x="77" y="349" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">תיקייה מבודדת</text><rect x="136" y="251.5" width="168.00000000000003" height="21.5" rx="6" fill="#0f1214"/><text x="220" y="266" text-anchor="middle" font-size="12.5" fill="#5cc8a8">משימה + רק ההקשר הנחוץ</text><path d="M363 366 L290 418" fill="none" stroke="#9aa3ae" stroke-opacity="0.6" stroke-width="1.8" marker-end="url(#ahhm)"/><path d="M220 366 L220 418" fill="none" stroke="#9aa3ae" stroke-opacity="0.6" stroke-width="1.8" marker-end="url(#ahhm)"/><path d="M77 366 L150 418" fill="none" stroke="#9aa3ae" stroke-opacity="0.6" stroke-width="1.8" marker-end="url(#ahhm)"/><rect x="142.44" y="382" width="155.12" height="21" rx="6" fill="#0f1214"/><text x="220" y="396" text-anchor="middle" font-size="12" fill="#9aa3ae">דוח של עמוד לכל היותר</text><rect x="40" y="420" width="360" height="58" rx="10" fill="#143029" stroke="#5cc8a8" stroke-width="2"/><text x="220" y="445" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">סוכן האב מאמת</text><text x="220" y="463" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9fd9c6">בדיקות עוברות · diff סביר · פריסה נרשמה</text><path d="M220 478 L220 502" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#ahh)"/><rect x="110" y="504" width="220" height="40" rx="20" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="220" y="529" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">תשובה אחת בטלגרם</text></svg><figcaption>הודעה או בדיקה מתוזמנת מגיעות לסוכן האב, יורדות עם הקשר מינימלי וחוזרות כדוח קצר שסוכן האב מאמת.</figcaption></figure>
</div>

## הבעיה: שיחה אחת שלא נגמרה

המערכת עבדה. ואז, ביום רביעי, תקציב הטוקנים השבועי נגמר, ושלושה ימים המערכת שתקה.

בימים האלה כתבתי לה אפיון לזיכרון חדש. העיקרון: לא לדחוס את ההקשר כשהוא מתמלא, אלא למנוע ממנו להצטבר. בסוף כל שלב הסוכן כותב מסקנה מזוקקת, שומר את הנימוקים בנפרד, מסיים את הסשן ומתחיל את הבא בהקשר נקי. מעל זה תכננתי מנהל זיכרון מלא בשכבות, שעלות התחזוקה שלו גדלה לכל היותר לינארית. ציפיתי שהחלק המתוחכם הזה יפתור את הבעיה.

השלב הראשון באפיון היה למדוד, מתוך התמלילים שנשמרים בדיסק. ב־21 הימים שלפני התיקון, סוכן האב עמד בממוצע על **275 אלף טוקנים של הקשר בכל קריאה למודל**, ובשיא על 742 אלף. ביום הגרוע ביותר הוא קרא כ־113 מיליון טוקני קלט כדי לכתוב כ־110 אלף.

כמעט כל זה היה קריאה חוזרת. המפעיל המשיך כל פעם את אותה שיחה, כך שכל הודעה, כל התראה מהמתזמן וכל קריאה לכלי טענו מחדש את כל ההיסטוריה.

> ההחלטה היקרה ביותר במערכת הייתה דגל הפעלה אחד.

כשאישרתי את המימוש, קבעתי יעד של 30–60 אלף טוקנים של הקשר, ו־150 אלף כחריג ולא כיעד. להמשיך לבנות את הארכיטקטורה המלאה גם אם השינוי הראשון יחסוך 90%. ולהראות לי לפני ואחרי, במספרים.

## התיקון: מצב קטן, סשנים קצרים

התיקון הוא העיקרון מהאפיון, מיושם על הסיבה האמיתית, בשלוש שכבות זיכרון. **‏L1** הוא המצב הנוכחי, עד כ־4.5KB, ונטען לכל סשן חדש. **‏L2** הוא היומן וההחלטות, ונפתח רק לפי צורך. **‏L3** הוא הארכיון, כולל ההתכתבות המלאה איתי, מילה במילה.

בכל גבול משימה סוכן האב מעדכן את L1 ואת היומן, ואז **מסיים את הסשן של עצמו בכוונה**. המפעיל פותח סשן טרי, שמתחיל רק מ־L1. מד הקשר מזכיר ב־60 אלף טוקנים ומתעקש ב־150 אלף.

הבדיקה החיה של המחזור נכשלה, ואז שוב: הטרמינל נתקע ולא הגיעה תשובה בטלגרם, אף שהבדיקות שדימו קריסה עברו. אז הגדרתי מחדש מה זו הצלחה: הסשן החדש עולה, טוען את הזיכרון, מפעיל את המתזמן ועונה לי בטלגרם. ודרשתי שכשל במנגנון הזיכרון יעביר את הסוכן למצב עבודה מוגבל, ולא ישבית אותו.

## הגרסה המפוארת הפסידה

לפני שמנהל הזיכרון המלא נבנה לתוך סוכן האב, הוא נבדק בסביבה מבודדת מול גרסה פשוטה, על אותן משימות. הגרסה השכבתית קיצרה את הקשר הפתיחה בכ־77% ועברה את כל הבדיקות. היא גם צרכה **92% יותר טוקני קלט בסך הכול**, כי שליפת השכבות העמוקות עלתה יותר ממה שחסכה. זה מבחן קטן, שני תרחישים והרצה אחת לכל גרסה, ולכן הוא מוכיח מעט.

זו הייתה הגרסה שציפיתי שתנצח, והיא הפסידה. החלטתי להשאיר את הפשוטה בשימוש, ואת המנהל המלא כניסוי להמשך. העיקרון שכתבתי לפני המדידה החזיק, הציפייה שלי לא, ורק המדידה הפרידה ביניהם.

## מה השתנה, במספרים

אותה מדידה, אותה שיחה ראשית, השבוע שאחרי השינוי מול 21 הימים שלפניו:

- **הקשר ממוצע לקריאה:** 275 אלף ← 74 אלף.
- **שיא הקשר:** 742 אלף ← 204 אלף.
- **טוקני קלט לכל טוקן פלט:** 496 ← 175.

הממוצע עדיין מעל יעד ה־30–60 אלף, אבל כ־98% מקריאות המד נשארו מתחת לתקרה של 150 אלף. העבודה של Codex רצה על מכסה משלה ואינה כלולה במספרים האלה.

## שקט צריך להיות חינם

המתזמן הוא קוד שבודק פעם בדקה: **‏exit 0 אומר שלא קרה כלום ועולה אפס טוקנים; ‏exit 1 מעיר את סוכן האב.** 22 מתוך 57 הטריגרים הפעילים הם קוד בלבד. ריצת נתוני המניות הלילית, למשל, צריכה מודל רק כשהיא נכשלת.

## עדיין מתוכנן

מנהל הזיכרון המלא, לבדיקה חוזרת עם היסטוריה גדולה יותר, והחלפה אוטומטית של סוכן האב, שנשארת ידנית עד שתוכח מסירת הודעות אמינה בטלגרם. עד אז, כל סשן חדש מתחיל מקובץ של כ־4.5KB, ולא מחצי מיליון טוקנים של היסטוריה.
