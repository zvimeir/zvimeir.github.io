---
title: "הטלוויזיה בבית והשלט בטלפון"
summary: "טלוויזיה חכמה ישנה, בית שרואה בעיקר פרקים, ושלט שהפך את ההגעה לפרק לחלק הקשה. אז הפכתי את הטלפון לשלט."
pitch: "הטלוויזיה הייתה בסדר. להגיע לפרק לא היה. היום אני פשוט מבקש."
role: "[להשלמה]"
stack: [{"name":"Raspberry Pi 4","why":"קופסה קטנה מאחורי הטלוויזיה"},{"name":"אפליקציית ווב בטלפון","why":"השלט"},{"name":"Python","why":"השרת בפיי, הרכיב שפותח את האפליקציות והבדיקה של כל תוכנית"},{"name":"JavaScript","why":"השלט בטלפון ותוסף קטן בדפדפן של הטלוויזיה"}]
coverAlt: "איור: טלפון שמשמש כשלט שולח בקשות ל־Raspberry Pi, שמעביר תמונה וקול לטלוויזיה בכבל HDMI אחד ומתקן את עצמו כשהקול נעלם."
heroAlt: "איור: טלפון שמשמש כשלט שולח בקשות ל־Raspberry Pi, שמעביר תמונה וקול לטלוויזיה בכבל HDMI אחד ומתקן את עצמו כשהקול נעלם."
coverSrc: "/home-tv-remote/hero-he.webp"
heroSrc: "/home-tv-remote/hero-he.webp"
caption: "מבקשים בטלפון, רואים בטלוויזיה."
card: {"short": "הטלוויזיה הייתה בסדר, להגיע לפרק לא. קופסה קטנה מאחורי המסך והטלפון כשלט: אני מבקש תוכנית, והיא מתחילה לפעול."}
---

<p class="hook">הטלוויזיה בסלון שלנו היא טלוויזיה "חכמה" מעשור אחר. המסך בסדר גמור. האפליקציות שלה הפסיקו להתעדכן מזמן.</p>

הפתרון המתבקש היה טלוויזיה חדשה. אבל כשבדקתי מה באמת הפריע לנו, זה לא היה המסך. זו הייתה הדרך להגיע למה שרצינו לראות.

<!-- Story video (self-hosted). A YouTube embed can replace or sit next to this <video> later, in this same figure. -->
<figure class="shot" style="margin:32px 0"><video controls preload="metadata" playsinline poster="/home-tv-remote/story-video-poster.webp" width="1920" height="1080" aria-label="סרטון: הטלוויזיה בבית והשלט בטלפון" style="display:block;width:100%;height:auto;border-radius:12px;border:1px solid var(--border);background:#000"><source src="/home-tv-remote/story-video-en.mp4" type="video/mp4" /><track kind="subtitles" src="/home-tv-remote/story-video.he.vtt" srclang="he" label="עברית" default /><track kind="subtitles" src="/home-tv-remote/story-video.en.vtt" srclang="en" label="English" /></video><figcaption>הסיפור בפחות משתי דקות. קריינות באנגלית, כתוביות בעברית ובאנגלית. <a href="https://youtu.be/ptOAFK8BxBo" target="_blank" rel="noopener">לצפייה ביוטיוב</a></figcaption></figure>

## מה הייתה הבעיה באמת

אצלנו בבית רואים בעיקר את כאן 11, ‏12 ו־13, כפרקים שכבר שודרו. שידור חי זה לגמרים ולתחרויות. אז רוב הערבים מתחילים אותו דבר: למצוא את התוכנית, את העונה, את הפרק. בשלט של טלוויזיה זה אומר חיצים, תפריטים, ואיות שם של תוכנית אות אחר אות במקלדת על המסך, בעברית.

לא הייתי צריך טלוויזיה חכמה יותר. הייתי צריך להגיע לפרק בלי מאבק.

## מה בניתי

השארתי את הטלוויזיה והחלפתי את מה שבתוכה: קופסה קטנה יושבת עכשיו מאחוריה, מחוברת בכבל אחד. ואז הפכתי את הטלפון שלי לשלט.

<div class="beat">
<p>יש בו את הכפתורים הרגילים, אבל מה שחשוב הוא מה ששלט רגיל לא יודע לעשות. אני מקליד בעברית או באנגלית ישר לתוך מה שפתוח בטלוויזיה. המסך משמש כמשטח מגע לאתרים שאף פעם לא נבנו לשלט. ושורה בתחתית פותחת את הדפים שלי, כמו רשימת הספרים או מגדיר הציפורים, במסך מלא בהקשה אחת.</p>
<figure class="phone"><img src="/home-tv-remote/phone-remote.webp" alt="השלט בטלפון: נקודת מחובר, לשוניות שלט, סוכן ובנייה, משטח מגע עם כפתור מקלדת, חיצים עם OK, חזרה, בית ונגן/השהה, כפתור חזרה לסטרמיו, פס עוצמת קול על 29%, שורת אפליקציות של הטלוויזיה ושורת הדפים שלי כמו ספרים ומגדיר ציפורים" width="260" height="772" loading="lazy" /><figcaption>השלט בטלפון שלי. הוא שולט בטלוויזיה דרך ה־Pi.</figcaption></figure>
</div>

יש גם לשונית שבה אני מבקש שינויי עיצוב בשלט או במסך הבית של הטלוויזיה. כל שינוי נשמר כגרסה. ״בטל שינוי אחרון״ מחזיר אותו אחורה, לחיצה נוספת מחזירה אותו שוב, ושינוי בטלוויזיה מחכה עד שאף אחד לא צופה.

עד עכשיו רוב השינויים הגיעו בדרך הפשוטה: אני מבקש בהודעה [ממערכת הסוכנים שלי](/he/projects/agent-system/). ב־24 בדצמבר ביקשתי בהודעה קולית שורה של הדפים שלי. באותו ערב היא כבר הייתה בטלפון, אבל מעורבבת עם האפליקציות של הטלוויזיה ובלי סמלים. הטלפון עוד הריץ עותק ישן של הקוד של השלט. אחרי שזה תוקן, היא הפכה לשורה נפרדת, זו שבצילום המסך.

## פשוט לבקש

החלק שאני משתמש בו הכי הרבה הוא לשונית שבה אני פשוט מבקש. אני כותב או אומר "חפש מוזיקת קנטרי ביוטיוב", או תוכנית עם עונה ופרק. היא פותחת את האפליקציה הנכונה, מגיעה לשם ובודקת שהניגון באמת התחיל.

היא גם יודעת מה על המסך. בהתחלה שאלתי "יש לסדרה הזו עונה שנייה מדובבת?" והיא ענתה שאין לה מושג מה אני רואה. היום היא רואה מה מתנגן ועונה על זה.

## מה מודל השפה רשאי לעשות

מודל השפה רק כותב תוכנית קצרה. השלט בודק את כולה לפני שהוא מריץ צעד אחד. בתוכנית יש עד 12 צעדים, וכל צעד חייב להיות מתוך רשימה סגורה: מסך הבית, לחיצת מקש, עוצמת קול, השתקה, הדלקה או כיבוי של הטלוויזיה, פתיחת אפליקציה מהרשימה המותקנת, חיפוש ביוטיוב, פתיחת קישור, הפעלת תוכנית, או תשובה במילים. קישורים נפתחים רק בשישה אתרים: יוטיוב, כאן, mako, ‏13tv, ‏Stremio וויקיפדיה. אם משהו בתוכנית חורג מהרשימה, שום דבר לא רץ.

הפיי בודק בעצמו אם הניגון התחיל. ביוטיוב ובכאן הוא מחפש זרם שמע פעיל מהדפדפן שלוש פעמים ברצף, בהפרש של שלוש שניות (גם פרסומת נחשבת). כשפרק עובר ל־Kodi, הוא שואל את Kodi אם הווידאו באמת מתקדם. אם בדיקה נכשלת, הטלפון מראה באיזה שלב זה נעצר: חיפוש, עונה, פרק או ניגון.

<figure class="shot" style="margin:32px 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 472" role="img" aria-labelledby="tvht tvhd" style="display:block;width:100%;max-width:520px;height:auto;margin:0 auto;font-family:inherit" direction="rtl"><title id="tvht">איך בקשה הופכת לניגון בטלוויזיה</title><desc id="tvhd">בקשה מהטלפון מגיעה למודל השפה, שרק כותב תוכנית קצרה. קוד בודק את כל התוכנית: עד 12 צעדים, כל צעד מרשימה סגורה של פעולות, וקישורים רק בשישה אתרים. אם משהו חורג מהרשימה, שום דבר לא רץ. אחרת הפיי מריץ את הצעדים ואז בודק בעצמו שהניגון התחיל: זרם שמע מהדפדפן שלוש פעמים ברצף, או Kodi שמדווח שהווידאו מתקדם. אם הבדיקה נכשלת, הטלפון מראה באיזה שלב זה נעצר.</desc><defs><marker id="tva" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#5cc8a8"/></marker><marker id="tvm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#9aa3ae"/></marker></defs><rect x="160" y="10" width="270" height="52" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="295.0" y="32" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">בקשה מהטלפון</text><text x="295.0" y="50" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">בכתב או בקול</text><path d="M295.0 62 L295.0 84" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#tva)"/><rect x="160" y="86" width="270" height="52" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="295.0" y="108" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">מודל השפה</text><text x="295.0" y="126" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">כותב תוכנית קצרה, ולא יותר</text><path d="M295.0 138 L295.0 160" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#tva)"/><rect x="160" y="162" width="270" height="68" rx="10" fill="#143029" stroke="#5cc8a8" stroke-width="2"/><text x="295.0" y="183" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">בדיקת התוכנית</text><text x="295.0" y="201" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9fd9c6">עד 12 צעדים</text><text x="295.0" y="218" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9fd9c6">רשימה סגורה · 6 אתרים</text><path d="M295.0 230 L295.0 252" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#tva)"/><rect x="10" y="169" width="120" height="54" rx="10" fill="#171b1f" stroke="#9aa3ae" stroke-width="1.5" stroke-dasharray="4 4"/><text x="70.0" y="192" text-anchor="middle" font-size="13" font-weight="600" fill="#e8eaed">חורג מהרשימה</text><text x="70.0" y="210" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">שום דבר לא רץ</text><path d="M160 196 L132 196" fill="none" stroke="#9aa3ae" stroke-opacity="0.7" stroke-width="1.8" marker-end="url(#tvm)"/><rect x="160" y="254" width="270" height="52" rx="10" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="295.0" y="276" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">הפיי מריץ את הצעדים</text><text x="295.0" y="294" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">פותח אפליקציה, מחפש, מנגן</text><path d="M295.0 306 L295.0 328" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#tva)"/><rect x="160" y="330" width="270" height="68" rx="10" fill="#143029" stroke="#5cc8a8" stroke-width="2"/><text x="295.0" y="351" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">בדיקת ניגון</text><text x="295.0" y="369" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9fd9c6">שמע מהדפדפן, 3 פעמים ברצף</text><text x="295.0" y="386" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9fd9c6">או Kodi מאשר שהווידאו מתקדם</text><path d="M295.0 398 L295.0 420" fill="none" stroke="#5cc8a8" stroke-opacity="0.8" stroke-width="1.8" marker-end="url(#tva)"/><rect x="10" y="330" width="120" height="68" rx="10" fill="#171b1f" stroke="#9aa3ae" stroke-width="1.5" stroke-dasharray="4 4"/><text x="70.0" y="351" text-anchor="middle" font-size="13" font-weight="600" fill="#e8eaed">הבדיקה נכשלה</text><text x="70.0" y="369" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">הטלפון מראה</text><text x="70.0" y="386" text-anchor="middle" font-size="12.5" font-weight="400" fill="#9aa3ae">איפה זה נעצר</text><path d="M160 364 L132 364" fill="none" stroke="#9aa3ae" stroke-opacity="0.7" stroke-width="1.8" marker-end="url(#tvm)"/><rect x="195.0" y="422" width="200" height="40" rx="20" fill="#171b1f" stroke="#2f3a40" stroke-width="1.5"/><text x="295.0" y="447" text-anchor="middle" font-size="15" font-weight="600" fill="#e8eaed">מתנגן בטלוויזיה</text></svg><figcaption>המודל רק מציע. קוד בודק את התוכנית לפני שמשהו רץ, והפיי בודק את התוצאה.</figcaption></figure>

## מה שאף אחד לא שם לב אליו

חלק מזה דרש עבודה של ממש, והעיקר שאף אחד בבית לא רואה אותה. אם הטלוויזיה מאבדת את הקול, הוא חוזר לבד. וידאו שפעם קפץ מתנגן חלק. עדכונים והפעלות מחדש מחכים עד שאין ניגון, כך שאף אחד לא נקטע באמצע פרק.

הגמגום הוא דוגמה טובה לאיך שאני רודף אחרי דברים כאלה. בערב הראשון עם הנגן החדש שמתי לב לקפיצה קטנה כל כמה שניות, וביקשתי לתקן מיד, באמצע הפרק. המדידות פסלו את החשודים הרגילים: אין פריימים שנזרקו בפענוח, כמעט עשר דקות בבאפר, מעבד קריר. הסיבה הייתה חשבון. התוכנית רצה ב־23.976 פריימים בשנייה והטלוויזיה ב־60, והם לא מתחלקים זה בזה. היום הפיי מחליף את קצב הרענון של הטלוויזיה לפי כל וידאו. התיקון הזה יצר גמגום חדש: בין פרקים הוא התהפך הלוך ושוב ארבע פעמים. אז עכשיו הוא מחכה דקה לפני שהוא חוזר, ואף פעם לא כשפרק טעון.

## איך משתמשים בזה היום

זו אותה טלוויזיה. מה שהשתנה הוא הערב: אומרים את שם התוכנית, והיא מתחילה. מקלידים בעברית, וזה מופיע על המסך.

זה פרויקט לסלון אחד, לא מוצר. בגלל זה היה שווה לבנות אותו: הוא מותאם לאיך שרואים אצלנו בבית, ולא לאיך שיצרן הטלוויזיה ניחש שנראה.
