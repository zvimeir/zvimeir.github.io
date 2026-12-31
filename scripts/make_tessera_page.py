"""Builds the TesseraSense case page (v5, T143; --preview adds pending-approval candidates for local review only, never commit that output) (HE + EN Markdown bodies of raw HTML) and
the cover image. Run from the repo root: python scripts/make_tessera_page.py
Content rules (owner spec 3237): public-level information only."""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import tessera_svg as F
from tessera_svg import Lang

ROOT = Path(__file__).resolve().parent.parent
EMAIL, LINKEDIN = "zvimeir.lab@gmail.com", "https://www.linkedin.com/in/zvimeir"


def page(L, preview=False):
    he = L.he
    pre = "/he" if he else ""
    o = []
    A = o.append
    A('<div class="ts">')
    # ------------------------------------------------------------ hero
    A('<header class="ts-hero"><div class="ts-hero-text">')
    A(f'<span class="eyebrow">{L("מיזם Deep Tech עצמאי · מחקר ופיתוח · חישה אלחוטית · הנדסת מערכות", "Independent deep-tech venture · R&amp;D · Wireless sensing · Systems engineering")}</span>')
    A('<h1>TesseraSense</h1>')
    A(f'<p class="ts-tagline">{L("לראות את מה שהעין לא יכולה.", "Seeing what the eye cannot.")}</p>')
    A(f'<p class="sub">{L("פיתוח טכנולוגיית חישה אלחוטית שנועדה לזהות נוכחות אנושית מעבר למכשולים, גם כשאין קשר עין ישיר.", "Developing a wireless sensing technology meant to detect human presence beyond obstacles, even with no direct line of sight.")}</p>')
    A(f'<p class="lede">{L("מיזם שהקמתי ואני מוביל לבד, מהשאלה הראשונה ועד מערכות הניסוי.", "A venture I founded and lead on my own, from the first question to the test systems.")}</p>')
    A(f'<ul class="pills"><li class="ts-status">{L("פרויקט בפיתוח", "Project in development")}</li><li>{L("מייסד ומוביל המחקר", "Founder and research lead")}</li><li><span dir="ltr">{L("2025 – היום", "2025 – today")}</span></li></ul>')
    A('</div>')
    A(f'<figure class="ts-hero-fig">{F.hero(L)}<figcaption>{L("חלל מוסתר ואזור מועמד לחיפוש.", "A hidden void and a candidate search area.")}</figcaption></figure>')
    A('</header>')

    # ------------------------------------------------------------ achievements band
    band = [("15", L("חודשי מחקר ופיתוח במשרה מלאה", "months of full-time R&amp;D"), L("מסתיו 2025. את כ־12 החודשים הראשונים עשיתי לבד, לפני שמערכת הסוכנים הצטרפה.", "From autumn 2025. I worked alone for about 12 months before bringing in my AI agent system.")),
            ("2", L("דורות של מערכות ניסוי", "generations of test systems"), L("תכננתי ובניתי אותם. השני נבנה על המסקנות מהראשון.", "I designed and built them. The second was built on what the first taught me.")),
            ("16", L("תרחישי בדיקה בסדרת הניסויים הראשונה", "test scenarios in the first experiment series alone"), L("כל תרחיש הוגדר מראש, וכולם תועדו בדוח של 101 עמודים.", "Each one defined in advance, all documented in a 101-page report.")),
            (L("הודגם", "Shown"), L("בתנאי ניסוי", "under test conditions"), L("זיהוי אדם בקו ראייה, ודופק בתוך אותו חדר. מבעד לקיר: עוד לא.", "Detecting a person in line of sight, and heart rate in the same room. Through a wall: not yet."))]
    A(f'<section class="ts-band" aria-label="{L("המיזם במספרים", "The venture in numbers")}"><ul>')
    for big, h, p in band:
        A(f'<li><b class="ts-bnum">{big}</b><span class="ts-bh">{h}</span><span class="ts-bp">{p}</span></li>')
    A('</ul></section>')

    def sec(id_, num, eyebrow, h2, lead=None, cls=""):
        A(f'<section class="case-sec{(" " + cls) if cls else ""}" id="{id_}"><header><span class="eyebrow">{num} · {eyebrow}</span><h2>{h2}</h2>')
        if lead:
            for p in (lead if isinstance(lead, list) else [lead]):
                A(f'<p>{p}</p>')
        A('</header>')

    # ------------------------------------------------------------ 01 need + vision
    sec("need", "01", L("הצורך והחזון", "The need and the vision"), L("כשמה שאי אפשר לראות הוא דווקא הדבר החשוב ביותר", "When what you can’t see is the thing that matters most"),
        [L("דמיינו צוות חילוץ שמגיע למבנה שקרס. מולו קירות, שכבות של בטון וחללים שאין דרך לראות לתוכם. אחת השאלות החשובות ביותר היא גם אחת הקשות ביותר: האם נמצא שם אדם?",
           "Picture a rescue team arriving at a collapsed building. In front of them: walls, layers of concrete and voids there is no way to see into. One of the most important questions is also one of the hardest: is someone in there?")])
    qs = [(F.q_wall(L), L("האם יש שם אדם?", "Is someone there?"), L("אדם לכוד לא תמיד יכול לזוז או לקרוא לעזרה, ומבחוץ אי אפשר לראות אותו.", "A trapped person can’t always move or call for help, and from outside you can’t see them.")),
          (F.q_map(L), L("איפה כדאי למקד את החיפוש?", "Where should the search focus?"), L("באתר הרס גדול הזמן והידיים מוגבלים. כל מידע שמצמצם את אזור החיפוש עוזר להחליט מאיפה להתחיל.", "On a large collapse site, time and hands are limited. Anything that narrows the search area helps decide where to start.")),
          (F.q_rubble(L), L("איך יודעים בלי להגיע לכל חלל?", "How do you know without reaching every void?"), L("להגיע פיזית לחלל פירושו לחפור, לקדוח או להכניס ציוד. זה לוקח זמן, ולא תמיד אפשר.", "Reaching a void physically means digging, drilling or inserting equipment. It takes time, and isn’t always possible."))]
    A('<div class="ts-q">')
    for fig, h, p in qs:
        A(f'<article><figure>{fig}</figure><h3>{h}</h3><p>{p}</p></article>')
    A('</div>')
    A(f'<p class="ts-big">{L("החזון: כלי שמביאים לשטח, ושנותן תמונה פשוטה של איפה כדאי לחפש קודם ועד כמה המידע ודאי. לא מכשיר מעבדה שמפעיל מומחה לעיבוד אותות, אלא כלי שמשלים את אמצעי החילוץ הקיימים ולא מחליף אותם.", "The vision: a tool you bring to the field that gives a simple picture of where to search first and how certain that is. Not a lab instrument run by a signal-processing expert, and a complement to existing rescue tools, not a replacement.")}</p>')
    A('</section>')

    # ------------------------------------------------------------ 02 market gap
    sec("existing", "02", L("הפער בשוק", "The gap"), L("היכולת קיימת. האתגר הוא להפוך אותה לשימושית ונגישה יותר.", "The capability exists. The challenge is making it more usable and accessible."),
        L("צוותי חיפוש והצלה כבר עובדים עם מגוון אמצעים, ויש גם מערכות מכ״ם שמזהות תנועה ונשימה מבעד לקירות ולהריסות. TesseraSense לא ממציא את הרעיון. כל שיטה עובדת תחת אילוצים אחרים, ושם נשאר מקום.",
          "Search and rescue teams already use a range of tools, and there are radar systems that detect motion and breathing through walls and rubble. TesseraSense did not invent the idea. Each method works under different constraints, and that is where room remains."))
    rows = [(L("מצלמות ואמצעים אופטיים", "Cameras and optical tools"), L("תמונה ברורה ומיידית", "A clear, immediate picture"), L("צריכים קשר עין. לא רואים מבעד לקיר או להריסות.", "Need line of sight. Can’t see through a wall or rubble."), [L("קשר עין", "Line of sight")]),
            (L("מצלמות תרמיות", "Thermal cameras"), L("חום גוף, גם בעשן ובחושך", "Body heat, even in smoke and darkness"), L("כשהנפגע מוסתר בחומר צפוף, ההצלחה מוגבלת.", "Limited when the person is hidden by dense material."), [L("קשר עין", "Line of sight"), L("תנאי סביבה", "Conditions")]),
            (L("האזנה וחישה אקוסטית", "Listening and acoustic sensing"), L("קולות ונקישות מעומק ההריסות", "Voices and tapping from deep in the rubble"), L("הלכוד צריך להשמיע קול, ורעש באתר מסתיר אותו.", "The trapped person must make a sound, and site noise can mask it."), [L("תגובה מהנפגע", "Victim response"), L("שקט באתר", "Quiet site")]),
            (L("מצלמות וגשושים לחללים", "Search cameras and probes"), L("מראה ישיר של החלל", "A direct view inside the void"), L("צריך פתח או קידוח, ורואים רק את מה שהגשוש מגיע אליו.", "Need an opening or a drilled hole, and show only what the probe reaches."), [L("גישה פיזית", "Physical access")]),
            (L("מכ״ם וחישה מבעד למכשולים", "Radar and through-obstacle sensing"), L("תנועה ונשימה מבעד לקירות ולהריסות", "Motion and breathing through walls and rubble"), L("מתכת חוסמת, העלות יכולה להיות גבוהה, ודגמים פשוטים מראים רק שיש תנועה.", "Metal blocks them, cost can be high, and simple models only show that something moves."), [L("עלות", "Cost"), L("פענוח", "Interpretation"), L("חומרים", "Materials")]),
            (L("כלבי חיפוש", "Search dogs"), L("ריח אנושי בשטח נרחב", "Human scent across a wide area"), L("צריכים צוות מאומן, והזמינות שלהם מוגבלת.", "Need a trained team, and availability is limited."), [L("צוות מיומן", "Trained team")])]
    A(f'<div class="ts-compare" role="table" aria-label="{L("השוואת אמצעי חישה", "Sensing methods compared")}"><div class="ts-crow ts-chead" role="row"><span role="columnheader">{L("שיטה", "Method")}</span><span role="columnheader">{L("מה היא מאפשרת", "What it enables")}</span><span role="columnheader">{L("איפה היא מוגבלת", "Where it is limited")}</span><span role="columnheader">{L("תלויה ב־", "Depends on")}</span></div>')
    for name, good, lim, deps in rows:
        A(f'<div class="ts-crow" role="row"><b role="cell">{name}</b><span role="cell">{good}</span><span role="cell">{lim}</span><span role="cell" class="ts-deps">{"".join(f"<i>{d}</i>" for d in deps)}</span></div>')
    A('</div>')
    A(f'<p class="ts-note">{L("סיכום כללי ממקורות ציבוריים: FEMA, NIJ, NFCC ו־Fire Engineering. צוותים משלבים כמה שיטות.", "General summary from public sources: FEMA, NIJ, NFCC and Fire Engineering. Teams combine several methods.")}</p>')
    A(f'<p class="ts-big">{L("ההזדמנות: איזון חדש בין יכולת חישה, ניידות, מחיר ופשטות שימוש. זו מטרת מחקר, לא טענה לעליונות.", "The opportunity: a new balance between sensing ability, portability, price and ease of use. That is a research goal, not a claim of superiority.")}</p>')
    A('</section>')

    # ------------------------------------------------------------ 03 challenge
    sec("challenge", "03", L("האתגר הטכנולוגי", "The technical challenge"), L("למדוד אות זה דבר אחד. להבין מה הוא מספר לנו זה דבר אחר.", "Measuring a signal is one thing. Understanding what it tells us is another."))
    A('<div class="split ts-chal"><div>')
    A(f'<p>{L("קירות, עצמים, תנועה ונוכחות אנושית משנים גלים אלקטרומגנטיים. אבל המדידה מערבבת החזרים מכמה מקורות, רעש והשפעות של מערכת המדידה עצמה, והיא לא עונה ישירות על השאלה מה יש מעבר למכשול.", "Walls, objects, motion and human presence all change electromagnetic waves. But a measurement mixes reflections from many sources, noise and effects of the measuring system itself, and doesn’t directly answer what is beyond the obstacle.")}</p>')
    A(f'<p>{L("האתגר הוא לחלץ את הרכיבים שחשובים, ולדעת מה אפשר להסיק מהם באופן אמין. לשם כך הייתי צריך לשלב כמה תחומים, ואת חלקם למדתי לבד מאפס:", "The challenge is to pull out the parts that matter, and to know what can reliably be concluded from them. That meant combining several fields, some of which I taught myself from scratch:")}</p><ul class="tags">' + "".join(f"<li>{x}</li>" for x in [L("פיזיקה של גלים", "Wave physics"), L("עיבוד אותות", "Signal processing"), L("חומרה", "Hardware"), L("תוכנה", "Software"), L("ניתוח נתונים", "Data analysis"), L("תכנון ניסויים", "Experiment design")]) + '</ul>')
    A(f'</div><figure>{F.challenge(L)}</figure></div></section>')

    # ------------------------------------------------------------ 04 journey
    sec("research", "04", L("מסע המחקר והפיתוח", "The R&amp;D journey"), L("15 חודשים, שני דורות, ושיטת עבודה שהתפתחה בדרך", "15 months, two generations, and a way of working that evolved along the way"))
    me, both = L("אני", "Me"), L("אני + מערכת הסוכנים", "Me + agent system")
    tl = [(L("סתיו 2025", "Autumn 2025"), L("מחקר", "Research"), me,
           L("למדתי לעומק 20 מחקרים שפורסמו. כתבתי מסמך דרישות ראשון, בניתי מטריצה של 19 יכולות אפשריות מול 5 תחומי יישום, ועשיתי חיפוש פטנטים ראשוני.", "I studied 20 published papers in depth, wrote a first requirements document, built a matrix of 19 possible capabilities against 5 fields of use, and ran an initial patent search.")),
          (L("נובמבר–דצמבר 2025", "Nov–Dec 2025"), L("דור 1", "Generation 1"), me,
           L("מערכת הניסוי הראשונה, מרכיבים זולים וזמינים. היא זיהתה תנועה ונוכחות.", "The first test system, from cheap available parts. It detected motion and presence.")),
          (L("מדצמבר 2025 עד קיץ 2026", "Dec 2025 – summer 2026"), L("דור 2", "Generation 2"), me,
           L("דרישות חדשות מתוך מגבלות הדור הראשון, כלי איסוף נתונים שבניתי, ותוכנית שלבים עם מדדים.", "New requirements from Generation 1’s limits, a data-capture tool I built, and a staged plan with metrics.")),
          (L("ספטמבר 2026", "September 2026"), L("מערכת הסוכנים מצטרפת", "The agent system joins"), both,
           L(f"בשלב מתקדם של הדור השני שילבתי את <a href=\"{pre}/projects/agent-system/\">מערכת הסוכנים שבניתי</a>. אני כתבתי את האפיון ואת חוקי העבודה. הסוכנים מריצים ניתוחים וביקורות ושולחים דוח כל יום, וכל שינוי בחומרה או בתצורה עובר דרכי.", f"At an advanced stage of Generation 2 I brought in <a href=\"{pre}/projects/agent-system/\">the agent system I built</a>. I wrote the spec and the working rules. The agents run analyses and reviews and report daily, and every change to hardware or configuration goes through me.")),
          (L("אוקטובר–דצמבר 2026", "Oct–Dec 2026"), L("אבחון ודרישות", "Diagnosis and requirements"), both,
           L("איתרתי את מקור המגבלה מבעד לקיר, כשהסוכנים מריצים את הניתוחים, ותרגמתי את הממצאים לדרישות למערכת ייעודית ולתוכנית מחקר מעודכנת.", "I traced the source of the through-wall limit, with the agents running the analyses, and translated the findings into requirements for a dedicated system and an updated research plan.")),
          (L("היום", "Today"), L("ממשיך לצד העבודה", "Continuing alongside my job"), both,
           L("המחקר ממשיך, והסוכנים עוזרים לשמור על הקצב.", "The research continues, and the agents help keep up the pace."))]
    A('<ol class="ts-tl">')
    for when, h, who, p in tl:
        cls = " ts-tl-ai" if who == both else ""
        A(f'<li class="ts-tl-i{cls}"><span class="ts-tl-when">{when}</span><div><h3>{h}</h3><span class="ts-tl-who">{who}</span><p>{p}</p></div></li>')
    A('</ol>')
    cyc = [L("שאלה", "Question"), L("ניסוי", "Experiment"), L("ביקורת", "Review"), L("החלטה", "Decision")]
    cyc_txt = [L("מפרקים בעיה גדולה לשאלה אחת שאפשר לענות עליה, עם השערה: מה אני מצפה לראות, ולמה.", "Break a big problem into one answerable question, with a hypothesis: what I expect to see, and why."),
               L("מטרה, שיטה ומדד הצלחה נקבעים לפני המדידה, לא אחריה.", "Goal, method and success criterion are set before measuring, not after."),
               L("תוצאה נחשבת רק אחרי שהיא עוברת ביקורת. השאלה היא אם היא עוברת אותה, לא אם היא נראית טוב.", "A result counts only once it beats a control. The question is whether it passes, not whether it looks good."),
               L("להמשיך, לשנות או לעצור, וכל תשובה פותחת את השאלה הבאה.", "Continue, change or stop, and every answer opens the next question.")]
    A(f'<div class="split ts-cycle"><figure>{F.cycle(L, cyc)}</figure><div><h3 class="ts-h3">{L("ככה מתקבלת כל החלטה", "How every decision gets made")}</h3><ol>' + "".join(f"<li><b>{c}.</b> {x}</li>" for c, x in zip(cyc, cyc_txt)) + '</ol></div></div>')
    A(f'<figure class="ts-report"><img src="/tessera-sense/gen1-report.webp" width="1800" height="640" loading="lazy" decoding="async" alt="{L("101 עמודי דוח הסיכום של דור 1, מוקטנים כך שאי אפשר לקרוא אותם", "The 101 pages of the Generation 1 summary report, shrunk so they can’t be read")}"><figcaption>{L("דוח הסיכום של הדור הראשון: 101 עמודים, 16 תרחישים. מוקטן בכוונה כך שאי אפשר לקרוא.", "The Generation 1 summary report: 101 pages, 16 scenarios. Deliberately shrunk so it can’t be read.")}</figcaption></figure>')
    A('</section>')

    # ------------------------------------------------------------ 05 decisions
    sec("decisions", "05", L("החלטות ששינו את הפרויקט", "Decisions that changed the project"), L("חמש נקודות שבהן שיניתי כיוון", "Five points where I changed course"),
        L("בסדר כרונולוגי. בחלקן בחרתי להתקדם, ובאחרות לעצור.", "In chronological order. Some worked out; some were decisions to stop."))
    K = lambda he_, en_: L(he_, en_)
    stories = [
        (L("סתיו 2025", "Autumn 2025"), L("שוק ראשון: משתמש אחד, לא רשימה", "First market: one user, not a list"),
         [(K("הבעיה", "Problem"), L("הרשימה הראשונה שכתבתי נמתחה מחילוץ ועד ביטחון ומחקר החלל. מוצר שמנסה לשרת את כולם לא מגדיר דרישות לאף אחד.", "My first list stretched from rescue to security to space. A product that tries to serve everyone sets requirements for no one.")),
          (K("ההשערה", "Hypothesis"), L("מוצר ראשון צריך משתמש אחד שהכאב שלו ברור ושאפשר להגדיר את תנאי העבודה שלו.", "A first product needs one user whose pain is clear and whose working conditions can be defined.")),
          (K("הבדיקה", "Test"), L("מטריצה של 19 יכולות אפשריות מול 5 תחומי יישום, מחקר לקוחות, ומחקר על אמצעי החיפוש הקיימים ועל המגבלות שלהם.", "A matrix of 19 possible capabilities against 5 fields of use, customer research, and a study of existing search tools and their limits.")),
          (K("ההחלטה", "Decision"), L("להתחיל מחיפוש והצלה, ולא מביטחון, ניטור רפואי או רובוטיקה. לחילוץ היה הצורך הברור ביותר, ותנאי עבודה שאפשר להפוך לכללי בדיקה.", "Start with search and rescue, not security, medical monitoring or robotics. Rescue had the clearest need, and working conditions that could be turned into test rules.")),
          (K("מה זה נתן", "Outcome"), L("כללי בדיקה מחייבים. צוות חילוץ לא יכול להקליט קודם את המבנה הריק או להציב מכשיר בצד השני, ולכן שיטה שצריכה את זה לא נחשבת, גם אם היא עובדת יפה במעבדה.", "Binding test rules. A rescue team can’t record the empty building first or place a device on the far side, so a method that needs either doesn’t count, however well it works in the lab."))]),
        (L("דצמבר 2025", "December 2025"), L("מעבר בין דורות: מה שהדור הראשון לימד", "Between generations: what the first one taught"),
         [(K("הבעיה", "Problem"), L("הדור הראשון הוכיח שאפשר למדוד תנועה ונוכחות ברכיבים זולים. 16 התרחישים הראו גם איפה הוא נעצר.", "Generation 1 proved motion and presence can be measured with cheap parts. Its 16 scenarios also showed where it stopped.")),
          (K("הניתוח", "Analysis"), L("הדור הראשון ידע לומר שמשהו זז, אבל לא מאיזה כיוון. כדי להתקדם לשאלה הבאה הייתי צריך יכולות שהוא לא סיפק.", "Generation 1 could tell that something moved, but not from which direction. To move on to the next question I needed abilities it didn’t provide.")),
          (K("ההחלטה", "Decision"), L("לכתוב דרישות לדור חדש ולבחור פלטפורמה שעומדת בהן, בפשרה מודעת: ויתרתי על יכולת אחת תמורת אחרות שהיו חשובות יותר למדידה. הכלי הקיים לאיסוף לא רץ עליה, אז כתבתי כלי משלי.", "Write requirements for a new generation and choose a platform that meets them, as a conscious trade-off: I gave up one capability for others that mattered more to the measurement. The existing capture tool wouldn’t run on it, so I wrote my own.")),
          (K("מה זה נתן", "Outcome"), L("מידע על כיוון, ובתוך החדר גם דופק.", "Direction information, and heart rate inside the room."))]),
        (L("אוקטובר 2026", "October 2026"), L("תוצאה טובה שנפסלה", "A good result, thrown out"),
         [(K("המצב", "Situation"), L("מאחורי קיר הופיע רמז עקבי לנוכחות. אחרי חודשים של ״יש או אין״, זה נראה כמו פריצה.", "A consistent hint of presence showed up behind a wall. After months stuck at “someone or no one”, it looked like a breakthrough.")),
          (K("הספק", "Doubt"), L("לפני שחוגגים, בתהליך הביקורת שבניתי נבדק מה עוד יכול לייצר את אותו רמז.", "Before celebrating, the review process I built checked what else could produce the same hint.")),
          (K("מה התגלה", "Finding"), L("הרמז נבע מסחיפה קטנה במערכת המדידה, לא מאדם. כשהסחיפה טופלה, הוא נעלם.", "The hint came from a small drift in the measurement system, not from a person. Once the drift was accounted for, it disappeared.")),
          (K("ההחלטה", "Decision"), L("פסלתי את התוצאה והוספתי כלל ביקורת קבוע שמונע את הטעות הזו בכל ניתוח מאז.", "I threw the result out and added a permanent control rule that blocks this mistake in every analysis since."))]),
        (L("אוקטובר–דצמבר 2026", "Oct–Dec 2026"), L("המגבלה בחומרה, לא באלגוריתם", "The limit is in the hardware, not the algorithm"),
         [(K("הבעיה", "Problem"), L("מבעד לקיר התוצאות נעצרו ב״יש או אין״. הפיתוי היה לנסות עוד אלגוריתם.", "Through a wall, results stopped at “someone or no one”. The temptation was another algorithm.")),
          (K("ההשערה", "Hypothesis"), L("אם גישות שונות נעצרות כולן באותו גבול, ייתכן שמערכת המדידה עצמה היא המגבלה.", "If different approaches hit the same limit, the measuring system itself may be the constraint.")),
          (K("הבדיקה", "Test"), L("נבדקו 11 משפחות שיטות, ואף אחת לא עברה את הביקורת. אז עצרתי את הוספת השיטות ואפיינתי את מערכת המדידה עצמה, כדי לדעת מה היא בכלל מסוגלת להבחין בו.", "11 method families were tested, and none passed the control. So I stopped adding methods and characterised the measuring system itself, to establish what it could reliably distinguish.")),
          (K("ההחלטה", "Decision"), L("לתכנן את מערכת החישה כמכלול, חומרה ותוכנה יחד. מהמדידה הזו נגזרות הדרישות למערכת הבאה.", "Design the sensing system as a whole, hardware and software together. The requirements for the next system come from that measurement."))]),
        (L("נובמבר 2026", "November 2026"), L("לעצור כיוון מעניין", "Stopping an interesting direction"),
         [(K("המצב", "Situation"), L("כשהגילוי מאחורי קיר נתקע, משכתי את העבודה למיפוי של החדר. כעשרה ימים של עבודה נתנו תוצאות מבטיחות.", "When through-wall detection stalled, I pulled the work toward mapping the room. About ten days of work gave promising results.")),
          (K("הבדיקה", "Check"), L("בסקירה של התקופה שאלתי שאלה פשוטה: האם זה מקרב אותי לאדם מאחורי קיר? התשובה הייתה לא.", "Reviewing the period, I asked one simple question: does this get me closer to a person behind a wall? The answer was no.")),
          (K("ההחלטה", "Decision"), L("לעצור את הכיוון, גם כשהוא נראה טוב. מאז כל צעד נבדק מול המטרה האחת.", "I stopped pursuing room mapping, even though it looked good. Since then every step is checked against the one goal."))])]
    A('<ol class="ts-stories">')
    for i, (when, h, rows_) in enumerate(stories):
        A(f'<li><header><span class="ts-n">0{i + 1}</span><span class="ts-when">{when}</span><h3>{h}</h3></header><dl>' + "".join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rows_) + '</dl></li>')
    A('</ol></section>')

    # ------------------------------------------------------------ 06 potential
    sec("potential", "06", L("הפוטנציאל", "The potential"), L("למה השקעתי בבעיה הזו שנה ורבע", "Why I gave this problem fifteen months"),
        L("כי הפער אמיתי: בחילוץ, דקות של חיפוש במקום הלא נכון עלולות לעלות בחיים. היום, ראייה מעבר לקיר דורשת בעיקר כלים יקרים או מוגבלים. אם אפשר לפתח כלי נייד, פשוט להפעלה ובמחיר נגיש, יותר צוותים יוכלו להשתמש בו. חיפוש והצלה הוא נקודת ההתחלה, לא בהכרח הגבול.",
          "Because the gap is real: in rescue, minutes spent searching in the wrong place can cost lives. Today, seeing beyond a wall mostly takes expensive or limited tools. If a portable, simple, affordable tool can be developed, more teams will be able to use it. Search and rescue is the starting point, not necessarily the limit."))
    A('<div class="ts-defense">')
    A(f'<div class="ts-defense-text"><span class="eyebrow">{L("כיוון עתידי", "Future direction")}</span><h3>{L("שימוש צבאי ומשטרתי: אנשים וחללים מאחורי קירות", "Military and police use: people and voids behind walls")}</h3>')
    A(f'<p>{L("לפני כניסה למבנה, כוח צבאי או משטרתי שואל את אותן שאלות: האם יש מישהו בחדר הבא, ואיפה יש חלל מוסתר. מידע כזה לפני שעוברים את הדלת יכול לשנות את ההחלטה איך ומתי להיכנס.", "Before entering a building, a military or police unit asks the same questions: is anyone in the next room, and where is a hidden space? Knowing this before entering can change how and when to go in.")}</p>')
    A(f'<ul class="ts-uses"><li>{L("זיהוי אנשים מאחורי קיר לפני כניסה", "Detecting people behind a wall before entry")}</li><li>{L("איתור חללים ומסתורים בתוך מבנה", "Finding voids and hiding places inside a building")}</li></ul>')
    A(f'<p>{L("מערכות כאלה לכוחות אכיפה כבר קיימות, וגם שם העלות, היכולת והפענוח הם שאלות פתוחות. העקרונות של TesseraSense (נגישות, ניידות ופשטות) רלוונטיים גם כאן.", "Such systems already exist for law enforcement, and there too cost, capability and interpretation are open questions. TesseraSense’s principles (affordability, portability, simplicity) are relevant here too.")}</p>')
    A(f'<p class="ts-flag">{L("כיוון אפשרי לעתיד, לא מוצר קיים. המיקוד כרגע: חיפוש והצלה.", "A possible future direction, not an existing product. The current focus is search and rescue.")}</p></div>')
    A(f'<figure>{F.defense(L)}</figure>')
    A('</div>')
    A(f'<p class="ts-principles-line"><b>{L("עקרונות המוצר. אלה יעדי פיתוח, לא ביצועים שנמדדו:", "Product principles. These are development goals, not measured performance:")}</b> {L("נגישות כלכלית · ניידות · פשטות תפעולית · אמינות בסביבות מורכבות · התאמה לצורך אמיתי.", "Affordability · Portability · Simple operation · Reliability in complex settings · Fit to a real need.")}</p>')
    A('</section>')

    # ------------------------------------------------------------ 07 role + status
    sec("status", "07", L("התפקיד שלי ומצב המיזם", "My role and where it stands"), L("להוביל פרויקט שאין לו הוראות הרכבה", "Leading a project with no assembly instructions"),
        [L("ב־TesseraSense אין צוות שאפשר להעביר אליו חלק מהעבודה. את השאלה, את הדרישות, את מחקר השוק, את מערכות הניסוי, את הניסויים ואת ההחלטות עשיתי אני, כולל בתחומים שלא למדתי לפני כן. בדור הראשון וברוב הדור השני הובלתי את המחקר והפיתוח.",
           "At TesseraSense there is no team to hand work to. The question, the requirements, the market research, the test systems, the experiments and the decisions were mine, including in fields I hadn’t studied before. In Generation 1 and most of Generation 2, I led the research and development."),
         L("מערכת הסוכנים מאיצה את הניתוח והביקורת, לא מחליפה את ההחלטות, וגם היא הישג של הפרויקט.",
           "The agent system speeds up analysis and review without replacing the decisions, and it is an achievement of the project too.")])
    hon = [("built", L("נבנה בפועל", "Built"), L("שני דורות של מערכות ניסוי, כלי איסוף וניתוח משלי, ותהליך ביקורת אוטומטי שרץ בהנחייתי.", "Two generations of test systems, my own capture and analysis tools, and an automated review process that runs under my direction.")),
           ("shown", L("הודגם בניסוי", "Shown in experiments"), L("זיהוי אמין של אדם באותו חדר, עם קשר עין. מידע על כיוון. דופק בתוך החדר.", "Reliable detection of a person in the same room, with line of sight. Direction information. Heart rate inside the room.")),
           ("failed", L("נבדק ולא הצליח", "Tried and failed"), L("זיהוי אמין של אדם מבעד לקיר. נבדקו 11 משפחות שיטות, ואף אחת לא עברה את הביקורת.", "Reliable detection of a person through a wall. 11 method families were tested; none passed the control.")),
           ("limit", L("מגבלה שהתגלתה", "Limit found"), L("המגבלה מבעד לקיר נובעת ממערכת המדידה, לא מהאלגוריתם.", "The through-wall limit comes from the measuring system, not the algorithm.")),
           ("now", L("המיקוד כעת", "Current focus"), L("פיתוח מערכת חישה ייעודית לפי הדרישות החדשות ותוכנית המחקר המעודכנת.", "Developing a dedicated sensing system based on the new requirements and the updated research plan.")),
           ("vision", L("חזון", "Vision"), L("כלי נייד ונגיש לצוותי חילוץ, שמראה איפה לחפש קודם ועד כמה זה ודאי.", "A portable, affordable tool for rescue teams that shows where to search first and how certain that is."))]
    A(f'<div class="ts-honest" role="list" aria-label="{L("מה קיים ומה עדיין לא", "What exists and what doesn’t yet")}">' + "".join(f'<div class="ts-h-{c}" role="listitem"><b>{h}</b><p>{p}</p></div>' for c, h, p in hon) + '</div>')
    A(f'<p class="ts-note">{L("TesseraSense הוא מיזם פעיל בשלבי מחקר ופיתוח. מה שקיים היום הוא אבות טיפוס מחקריים, לא מוצר. היעדים הם כיוון, לא הבטחה ולא לוח זמנים.", "TesseraSense is an active venture in research and development. Today it has research prototypes, not a product. Goals are a direction, not a promise or a timeline.")}</p>')
    A('</section>')

    # ------------------------------------------------------------ ending
    A(f'<aside class="ts-end"><h2>{L("יש עדיין הרבה דברים שהעין האנושית לא יכולה לראות", "There is still a lot the human eye can’t see")}</h2>')
    A(f'<p>{L("אשמח לשיחה מקצועית עם אנשים מתחומי החישה, עיבוד האותות, החומרה, הנדסת המערכות והיזמות הטכנולוגית.", "I’m glad to talk with people in sensing, signal processing, hardware, systems engineering and tech entrepreneurship.")}</p>')
    A(f'<div class="ts-cta"><a class="btn btn-primary" href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a><a class="btn" href="{LINKEDIN}" rel="me noopener" lang="en">LinkedIn ↗</a></div></aside>')
    A('</div>')
    return "\n".join(o)


FM_HE = '''---
title: "TesseraSense: לראות מעבר למכשולים"
summary: "מיזם Deep Tech שאני מוביל: מחקר ופיתוח של חישה אלחוטית שנועדה לזהות נוכחות אנושית מעבר למכשולים, בשביל צוותי חיפוש והצלה."
pitch: "לראות את מה שהעין לא יכולה: חישה אלחוטית שנועדה לזהות נוכחות אנושית מעבר למכשולים."
role: "מייסד ומוביל המחקר. הגדרתי את השאלה ואת הדרישות, עשיתי את מחקר השוק, בניתי שני דורות של מערכות ניסוי, תכננתי את הניסויים והחלטתי מתי לשנות כיוון. בשלבים המתקדמים של הדור השני שילבתי את מערכת הסוכנים שבניתי, בהנחייתי."
contributions: ["חזון המוצר ותוכנית המחקר","מחקר לקוחות ובחירת שוק ראשון","שני דורות של מערכות ניסוי וכלי נתונים משלי","ניסויים שיטתיים מול ביקורות והחלטות כיוון"]
stack: [{"name":"חישה אלחוטית","why":"מחקר ופיתוח של זיהוי נוכחות אנושית מעבר למכשולים"},{"name":"מערכות ניסוי","why":"שני דורות של אבות טיפוס מחקריים"},{"name":"C ו־Python","why":"כלי הניתוח ותשתית הניסוי שלי"},{"name":"מערכת סוכנים","why":"מהשלבים המתקדמים של הדור השני: ניתוח וביקורת, בהנחייתי"}]
duration: "2025 – היום"
coverAlt: "המחשת חזון: חתך איזומטרי של בניין שחלקו קרס, עם חלל מוסתר בין לוחות בטון ואזור מועמד לחיפוש סביב ההריסות."
heroAlt: "המחשת חזון: חתך איזומטרי של בניין שחלקו קרס, עם חלל מוסתר בין לוחות בטון ואזור מועמד לחיפוש סביב ההריסות."
caption: "המחשת חזון, לא תוצאה של מערכת קיימת."
---
'''

FM_EN = '''---
slug: "tessera-sense"
title: "TesseraSense: Seeing Past Obstacles"
summary: "A deep-tech venture I lead: R&D of wireless sensing meant to detect human presence beyond obstacles, for search and rescue teams."
pitch: "Seeing what the eye cannot: wireless sensing meant to detect human presence beyond obstacles."
role: "Founder and research lead. I defined the question and the requirements, ran the market research, built two generations of test systems, designed the experiments and decided when to change direction. At the advanced stages of Generation 2 I brought in the agent system I built, under my direction."
contributions: ["Product vision and research plan","Customer research and choosing a first market","Two generations of test systems and my own data tools","Systematic experiments against controls, and direction calls"]
stack: [{"name":"Wireless sensing","why":"R&D on detecting human presence beyond obstacles"},{"name":"Test systems","why":"Two generations of research prototypes"},{"name":"C and Python","why":"My own analysis tools and test infrastructure"},{"name":"Agent system","why":"From the advanced stages of Generation 2: analysis and review, under my direction"}]
variant: "research"
domain: ["research","hardware"]
tech: ["python","c"]
status: "development"
year: null
duration: "2025 – today"
cover: {"src":"/tessera-sense/vision.webp","alt":"Vision illustration: an isometric cut-away of a partly collapsed building, with a hidden void between concrete slabs and a candidate search area around the rubble.","fit":"cover"}
hero: {"type":"image","src":"/tessera-sense/vision.webp","alt":"Vision illustration: an isometric cut-away of a partly collapsed building, with a hidden void between concrete slabs and a candidate search area around the rubble.","fit":"cover","caption":"Vision illustration, not a result of an existing system."}
links: {}
featured: true
order: 0
longform: true
layout: "case"
---
'''


def cover():
    from playwright.sync_api import sync_playwright
    svg = F.cover_svg()
    out = ROOT / "public/tessera-sense/vision.webp"
    png = ROOT / "public/tessera-sense/_vision.png"
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge")
        pg = b.new_page(viewport={"width": 1600, "height": 985})
        pg.set_content('<body style="margin:0;background:#0f1214">' + svg + '</body>')
        pg.screenshot(path=str(png), clip={"x": 0, "y": 0, "width": 1600, "height": 900})
        b.close()
    from PIL import Image
    Image.open(png).convert("RGB").save(out, quality=88, method=6)
    png.unlink()


if __name__ == "__main__":
    for lang, fm in (("he", FM_HE), ("en", FM_EN)):
        body = page(Lang(lang == "he"), preview="--preview" in sys.argv)
        (ROOT / f"src/content/projects/{lang}/tessera-sense.md").write_text(fm + "\n" + body + "\n", encoding="utf8")
    if "--cover" in sys.argv:
        cover()
    print("ok")
