"""Builds the TesseraSense case page (HE + EN Markdown bodies of raw HTML) and
the cover image. Run from the repo root: python scripts/make_tessera_page.py
Content rules (owner spec 3237): public-level information only."""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import tessera_svg as F
from tessera_svg import Lang

ROOT = Path(__file__).resolve().parent.parent
EMAIL, LINKEDIN = "zvimeir.lab@gmail.com", "https://www.linkedin.com/in/zvimeir"


def page(L):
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
    A(f'<p class="lede">{L("מיזם שהקמתי ואני מוביל לבד: מהגדרת הבעיה ומחקר הפיזיקה, דרך שני דורות של מערכות ניסוי, ועד גיבוש כיוון הפיתוח הבא.", "A venture I founded and lead on my own: from defining the problem and studying the physics, through two generations of test systems, to shaping the next development direction.")}</p>')
    A(f'<ul class="pills"><li class="ts-status">{L("פרויקט בפיתוח", "Project in development")}</li><li>{L("מייסד ומוביל המחקר", "Founder and research lead")}</li><li><span dir="ltr">{L("2025 – היום", "2025 – today")}</span></li></ul>')
    A('</div>')
    A(f'<figure class="ts-hero-fig">{F.hero(L)}<figcaption>{L("המחשת חזון: חלל מוסתר ואזור מועמד לחיפוש. לא תוצאה של מערכת קיימת.", "Vision illustration: a hidden void and a candidate search area. Not a result of an existing system.")}</figcaption></figure>')
    A('</header>')
    # ------------------------------------------------------------ what I did
    did = [("#need", L("הגדרת בעיה וחזון", "Problem and vision"), L("מצוות חילוץ מול מבנה שקרס, לשאלות שאפשר לבדוק בניסוי ולדרישות ממוצר עתידי.", "From a rescue team facing a collapsed building to testable questions and requirements for a future product."), L("01 · הצורך", "01 · The need")),
           ("#research", L("בניית מערכות ניסוי", "Building test systems"), L("שני דורות של אבות טיפוס מחקריים, וכלים משלי לאיסוף נתונים ולניתוח.", "Two generations of research prototypes, and my own tools for data capture and analysis."), L("07 · המחקר", "07 · Research")),
           ("#method", L("מחקר שיטתי", "Systematic research"), L("סדרות ניסויים עם יעד מוגדר. תוצאה נחשבת רק אחרי שהיא עוברת ביקורת.", "Experiment series with stated goals. A result counts only after it beats a control."), L("08 · השיטה", "08 · Method")),
           ("#decisions", L("החלטות כיוון", "Engineering decisions"), L("כשהנתונים הראו מגבלה, איתרתי את המקור שלה ושיניתי את כיוון הפיתוח.", "When the data showed a limit, I traced its source and changed the development direction."), L("09 · ההחלטות", "09 · Decisions"))]
    A(f'<nav class="ts-did" aria-labelledby="did"><h2 id="did">{L("מה עשיתי במיזם", "What I did")}</h2><ol>')
    for href, b, s, k in did:
        A(f'<li><a href="{href}"><small>{k}</small><b>{b}</b><span>{s}</span></a></li>')
    A('</ol></nav>')

    def sec(id_, num, eyebrow, h2, lead=None, cls=""):
        A(f'<section class="case-sec{(" " + cls) if cls else ""}" id="{id_}"><header><span class="eyebrow">{num} · {eyebrow}</span><h2>{h2}</h2>')
        if lead:
            for p in (lead if isinstance(lead, list) else [lead]):
                A(f'<p>{p}</p>')
        A('</header>')

    # ------------------------------------------------------------ 01 need
    sec("need", "01", L("הצורך", "The need"), L("כשמה שאי אפשר לראות הוא דווקא הדבר החשוב ביותר", "When what you can't see is the thing that matters most"),
        [L("דמיינו צוות חילוץ שמגיע למבנה שקרס. מולו קירות, שכבות של בטון וחללים שאין דרך לראות לתוכם. אחת השאלות החשובות ביותר היא גם אחת הקשות ביותר: האם נמצא שם אדם?",
           "Picture a rescue team arriving at a collapsed building. In front of them: walls, layers of concrete and voids there is no way to see into. One of the most important questions is also one of the hardest: is someone in there?"),
         L("מצלמות צריכות קשר עין. אמצעי חיפוש אחרים תלויים בתנאי הסביבה, בגישה ובסוג המידע שהם יכולים לאסוף. מהפער הזה נולד TesseraSense: לבדוק איך משיגים מידע שימושי על נוכחות אנושית מעבר למכשולים, בתנאי שטח מורכבים.",
           "Cameras need line of sight. Other search tools depend on conditions, on access and on the kind of information they can collect. TesseraSense was born from that gap: to explore how to get useful information about human presence beyond obstacles, in difficult field conditions.")])
    qs = [(F.q_wall(L), L("האם יש שם אדם?", "Is someone there?"), L("אדם לכוד לא תמיד יכול לזוז או לקרוא לעזרה, ומבחוץ אי אפשר לראות אותו.", "A trapped person can't always move or call for help, and from outside you can't see them.")),
          (F.q_map(L), L("איפה כדאי למקד את החיפוש?", "Where should the search focus?"), L("באתר הרס גדול, הזמן והידיים מוגבלים. כל מידע שמצמצם את אזור החיפוש עוזר להחליט מאיפה להתחיל.", "On a large collapse site, time and personnel are limited. Anything that narrows the search area helps decide where to start.")),
          (F.q_rubble(L), L("איך מקבלים מידע בלי להגיע לכל חלל?", "How do you learn more without reaching every void?"), L("להגיע פיזית לחלל פירושו לחפור, לקדוח או להכניס ציוד. זה לוקח זמן, ולא תמיד אפשר.", "Reaching a void physically means digging, drilling or inserting equipment. It takes time, and isn't always possible."))]
    A('<div class="ts-q">')
    for fig, h, p in qs:
        A(f'<article><figure>{fig}</figure><h3>{h}</h3><p>{p}</p></article>')
    A('</div>')
    A(f'<div class="callout"><p>{L("<strong>הערך הוא לא רק עצם הזיהוי,</strong> אלא עזרה בקבלת החלטות בתנאי אי־ודאות. TesseraSense נועד להיבחן ככלי משלים לאמצעי החילוץ הקיימים, לא כתחליף להם.", "<strong>The value is not just detection itself,</strong> but help with decisions under uncertainty. TesseraSense is meant to be tested as a complement to existing rescue tools, not a replacement.")}</p></div>')
    A('</section>')

    # ------------------------------------------------------------ 02 existing
    sec("existing", "02", L("מה כבר קיים", "What already exists"), L("היכולת קיימת. האתגר הוא להפוך אותה לשימושית ונגישה יותר.", "The capability exists. The challenge is making it more usable and accessible."),
        L("צוותי חיפוש והצלה כבר עובדים עם מגוון אמצעים, ויש גם מערכות מכ״ם שמזהות תנועה ונשימה מבעד לקירות ולהריסות. TesseraSense לא ממציא את הרעיון. כל שיטת חישה עובדת תחת אילוצים אחרים, ובזה יש מקום לפתרונות נוספים.",
          "Search and rescue teams already use a range of tools, and there are radar systems that detect motion and breathing through walls and rubble. TesseraSense did not invent the idea. Each sensing method works under different constraints, and that leaves room for more solutions."))
    rows = [(L("מצלמות ואמצעים אופטיים", "Cameras and optical tools"), L("תמונה ברורה ומיידית שקל להבין", "A clear, immediate picture anyone can read"), L("צריכים קשר עין. לא רואים מבעד לקיר או להריסות.", "Need line of sight. Can't see through a wall or rubble."), [L("קשר עין", "Line of sight")]),
            (L("מצלמות תרמיות", "Thermal cameras"), L("מאתרות חום גוף, גם בעשן ובחושך", "Find body heat, even in smoke and darkness"), L("כשהנפגע מוסתר בחומר צפוף, במים או מאחורי זכוכית, ההצלחה מוגבלת.", "Limited success when the person is hidden by dense material, water or glass."), [L("קשר עין", "Line of sight"), L("תנאי סביבה", "Conditions")]),
            (L("האזנה וחישה אקוסטית", "Listening and acoustic sensing"), L("קולטות קולות ונקישות מעומק ההריסות", "Pick up voices and tapping from deep in the rubble"), L("הלכוד צריך להשמיע קול. רעש של ציוד ותנועה באתר מסתיר אותו.", "The trapped person must make a sound. Equipment and traffic noise on site can mask it."), [L("תגובה מהנפגע", "Victim response"), L("שקט באתר", "Quiet site")]),
            (L("מצלמות וגשושים לחללים", "Search cameras and probes"), L("מראה ישיר של מה שבתוך החלל", "A direct view inside the void"), L("צריך פתח או קידוח, ורואים רק את מה שהגשוש מגיע אליו.", "Need an opening or a drilled hole, and show only what the probe reaches."), [L("גישה פיזית", "Physical access")]),
            (L("מכ״ם וחישה מבעד למכשולים", "Radar and through-obstacle sensing"), L("מזהים תנועה ונשימה מבעד לקירות ולהריסות", "Detect motion and breathing through walls and rubble"), L("מתכת חוסמת. העלות יכולה להיות גבוהה, ודגמים פשוטים מראים רק שיש תנועה, בלי לומר מה גורם לה.", "Metal blocks them. Cost can be high, and simple models only show that something moves, not what."), [L("עלות", "Cost"), L("פענוח", "Interpretation"), L("חומרים", "Materials")]),
            (L("כלבי חיפוש", "Search dogs"), L("מאתרים ריח אנושי בשטח נרחב", "Find human scent across a wide area"), L("צריכים צוות מאומן, והזמינות שלהם באתר מוגבלת.", "Need a trained team, and their availability on site is limited."), [L("צוות מיומן", "Trained team")])]
    A(f'<div class="ts-compare" role="table" aria-label="{L("השוואת אמצעי חישה", "Sensing methods compared")}"><div class="ts-crow ts-chead" role="row"><span role="columnheader">{L("שיטה", "Method")}</span><span role="columnheader">{L("מה היא מאפשרת", "What it enables")}</span><span role="columnheader">{L("איפה היא מוגבלת", "Where it is limited")}</span><span role="columnheader">{L("תלויה ב־", "Depends on")}</span></div>')
    for name, good, lim, deps in rows:
        A(f'<div class="ts-crow" role="row"><b role="cell">{name}</b><span role="cell">{good}</span><span role="cell">{lim}</span><span role="cell" class="ts-deps">{"".join(f"<i>{d}</i>" for d in deps)}</span></div>')
    A('</div>')
    A(f'<p class="ts-note">{L("סיכום כללי ממקורות ציבוריים: FEMA, NIJ, NFCC ו־Fire Engineering. לכל שיטה יש יתרונות שאין לאחרות, וצוותים משלבים כמה מהן.", "General summary from public sources: FEMA, NIJ, NFCC and Fire Engineering. Each method has strengths the others lack, and teams combine several.")}</p>')
    A(f'<p class="ts-big">{L("TesseraSense בוחן איך ליצור איזון חדש בין יכולת חישה, ניידות, נגישות כלכלית ופשטות שימוש. זו מטרת מחקר, לא טענה לעליונות.", "TesseraSense explores a new balance between sensing ability, portability, affordability and ease of use. That is a research goal, not a claim of superiority.")}</p>')
    A('</section>')

    # ------------------------------------------------------------ 03 vision
    sec("vision", "03", L("החזון", "The vision"), L("להפוך מידע בלתי נראה למידע שאפשר לפעול לפיו", "Turning invisible information into information you can act on"),
        [L("המטרה היא מערכת שנותנת מידע שימושי על נוכחות אנושית במקומות שאי אפשר לראות אליהם. האתגר לא נגמר במדידה של אות פיזיקלי, הוא מתחיל שם: לאסוף מידע מהסביבה, להתמודד עם אי־ודאות, ולהפוך את זה לתובנה שאדם בשטח מבין.",
           "The goal is a system that gives useful information about human presence in places you can't see into. The challenge doesn't end with measuring a physical signal; that's where it starts: collect information from the surroundings, deal with uncertainty, and turn it into something a person in the field understands."),
         L("לא מכשיר מעבדה שמפעיל מומחה לעיבוד אותות, אלא כלי שמביאים לשטח ומפעילים כחלק מתהליך העבודה.", "Not a lab instrument run by a signal-processing expert, but a tool you bring to the field and use as part of the job.")])
    stages = [(F.v_env(L), L("הסביבה הפיזית", "The physical environment"), L("קירות, הריסות וחללים מוסתרים.", "Walls, rubble and hidden voids.")),
              (F.v_sense(L), L("מערכת החישה", "The sensing system"), L("אוספת מידע מהסביבה. כאן מוצג מה היא עושה, לא איך היא בנויה.", "Collects information from the surroundings. Shown here: what it does, not how it is built.")),
              (F.v_info(L), L("מידע תומך החלטות", "Decision-support information"), L("תמונה פשוטה: איפה כדאי לחפש קודם, ועד כמה המידע ודאי.", "A simple picture: where to search first, and how certain that is."))]
    A('<ol class="ts-stages">')
    for i, (fig, h, p) in enumerate(stages):
        A(f'<li><figure>{fig}</figure><span class="ts-n">{i + 1}</span><h3>{h}</h3><p>{p}</p></li>')
    A('</ol>')
    A(f'<p class="ts-note">{L("המחשה רעיונית של החזון, לא של מערכת קיימת.", "A concept illustration of the vision, not of an existing system.")}</p>')
    A('</section>')

    # ------------------------------------------------------------ 04 principles
    A(f'<section class="case-sec ts-principles" id="principles"><header><span class="eyebrow">04 · {L("עקרונות המוצר", "Product principles")}</span><h2>{L("טכנולוגיה מתקדמת צריכה להיות גם נגישה", "Advanced technology should also be accessible")}</h2>'
      f'<p>{L("השאלה היא לא רק אם אפשר לחוש מעבר למכשולים, אלא איך הופכים יכולת כזו למוצר שאנשים משתמשים בו.", "The question isn&#39;t only whether you can sense beyond obstacles, but how to turn that into a product people use.")}</p>'
      f'<p class="ts-flag">{L("עקרונות ויעדי פיתוח, לא ביצועים שהושגו.", "Development principles and goals, not achieved performance.")}</p><figure class="ts-kit">{F.field_kit(L)}</figure></header><ol>')
    pr = [(L("נגישות כלכלית", "Affordability"), L("להרחיב את הגישה לחישה מתקדמת, ולא להשאיר אותה רק לגופים שיכולים לרכוש מערכות יקרות ומורכבות.", "Widen access to advanced sensing, instead of leaving it to organizations that can buy expensive, complex systems.")),
          (L("ניידות", "Portability"), L("מערכת לשימוש מעשי צריכה להגיע לשטח ולפעול במקום שבו צריך אותה.", "A system for real use has to get to the field and work where it is needed.")),
          (L("פשטות תפעולית", "Simple operation"), L("המשתמש לא אמור להבין בעיבוד אותות כדי להבין מה המערכת מראה לו.", "Users shouldn&#39;t need signal-processing knowledge to understand what the system shows them.")),
          (L("אמינות", "Reliability"), L("לא רק לזהות משהו בתנאים אידיאליים, אלא להתמודד עם סביבות מורכבות, עם שונות בין מצבים ועם אי־ודאות.", "Not just detecting something in ideal conditions, but coping with complex settings, variation between situations and uncertainty.")),
          (L("התאמה לצרכים אמיתיים", "Fit to real needs"), L("לבנות מתוך הבנה של המשתמש, של תנאי העבודה שלו ושל ההחלטות שהוא צריך לקבל.", "Build from an understanding of the user, their working conditions and the decisions they need to make."))]
    for i, (h, p) in enumerate(pr):
        A(f'<li><span class="ts-n">0{i + 1}</span><div><h3>{h}</h3><p>{p}</p></div></li>')
    A('</ol></section>')

    # ------------------------------------------------------------ 05 potential + defense
    sec("potential", "05", L("הפוטנציאל", "The potential"), L("חילוץ והצלה הוא נקודת ההתחלה, לא בהכרח הגבול של הטכנולוגיה", "Search and rescue is the starting point, not necessarily the limit of the technology"),
        L("רשימת השימושים הראשונה שכתבתי הייתה ארוכה. מחקר הלקוחות צמצם אותה לנקודת התחלה אחת: חיפוש והצלה. אבל היכולת לדעת מה יש מעבר לקיר רלוונטית גם לתחומים אחרים, ובהם:",
          "The first list of uses I wrote was long. Customer research narrowed it to one starting point: search and rescue. But knowing what is beyond a wall matters in other fields too, including this one:"))
    A('<div class="ts-defense">')
    A(f'<div class="ts-defense-text"><span class="eyebrow">{L("כיוון עתידי", "Future direction")}</span><h3>{L("שימוש צבאי ומשטרתי: אנשים וחללים מאחורי קירות", "Military and police use: people and voids behind walls")}</h3>')
    A(f'<p>{L("לפני כניסה למבנה, כוח צבאי או משטרתי שואל את אותן שאלות: האם יש מישהו בחדר הבא, ואיפה יש חלל מוסתר. מידע כזה, לפני שעוברים את הדלת, יכול לשנות את ההחלטה איך ומתי להיכנס.", "Before entering a building, a military or police unit asks the same questions: is anyone in the next room, and where is there a hidden space? Knowing that before going through the door can change how and when to go in.")}</p>')
    A(f'<ul class="ts-uses"><li>{L("זיהוי אנשים מאחורי קיר לפני כניסה", "Detecting people behind a wall before entry")}</li><li>{L("איתור חללים ומסתורים בתוך מבנה", "Finding voids and hiding places inside a building")}</li></ul>')
    A(f'<p>{L("מערכות חישה מבעד לקירות לכוחות אכיפה כבר קיימות ונחקרות, וגם שם העלות, היכולת והפענוח הם שאלות פתוחות. העקרונות של TesseraSense, נגישות, ניידות ופשטות, רלוונטיים כאן באותה מידה.", "Through-the-wall sensing systems for law enforcement already exist and are being studied, and there too cost, capability and interpretation are open questions. TesseraSense&#39;s principles, accessibility, portability and simplicity, apply here just as much.")}</p>')
    A(f'<p class="ts-flag">{L("כיוון אפשרי לעתיד, לא מוצר קיים. המיקוד כרגע: חיפוש והצלה.", "A possible future direction, not an existing product. The current focus is search and rescue.")}</p></div>')
    A(f'<figure>{F.defense(L)}</figure>')
    A('</div></section>')

    # ------------------------------------------------------------ 06 challenge
    sec("challenge", "06", L("האתגר ההנדסי", "The engineering challenge"), L("למדוד אות זה דבר אחד. להבין מה הוא מספר לנו זה דבר אחר.", "Measuring a signal is one thing. Understanding what it tells us is another."))
    A('<div class="split ts-chal"><div>')
    A(f'<p>{L("גלים אלקטרומגנטיים מגיבים לסביבה שבה הם עוברים. קירות, עצמים, תנועה ונוכחות אנושית משנים את מה שאפשר למדוד. אבל האות שנקלט לא עונה ישירות על השאלה מה יש מעבר למכשול.", "Electromagnetic waves interact with the space they travel through. Walls, objects, motion and human presence all change what can be measured. But the received signal doesn&#39;t directly answer what is beyond the obstacle.")}</p>')
    A(f'<p>{L("המדידה כוללת החזרים מכמה מקורות, רעש, השפעות של סביבת המדידה ומגבלות של מערכת החישה עצמה. האתגר הוא לחלץ מתוכה את הרכיבים שחשובים, ולהבין מה אפשר להסיק מהם באופן אמין.", "A measurement mixes reflections from many sources, noise, effects of the setting and limits of the sensing system itself. The challenge is to pull out the parts that matter, and to know what can reliably be concluded from them.")}</p>')
    A(f'<p class="ts-sub">{L("מה זה דורש:", "What it takes:")}</p><ul class="tags">' + "".join(f"<li>{x}</li>" for x in [L("פיזיקה", "Physics"), L("תקשורת אלחוטית", "Wireless communication"), L("עיבוד אותות", "Signal processing"), L("חומרה", "Hardware"), L("תוכנה", "Software"), L("ניתוח נתונים", "Data analysis"), L("תכנון ניסויים", "Experiment design")]) + '</ul>')
    A(f'</div><figure>{F.challenge(L)}</figure></div></section>')

    # ------------------------------------------------------------ 07 research
    sec("research", "07", L("תהליך המחקר", "The research"), L("מחזון למערכת ניסוי. ממערכת ניסוי להבנה הנדסית.", "From vision to a test system. From a test system to engineering insight."),
        L("מחקר ופיתוח לא מתקדם בקו ישר. הוא מתקדם בשאלות, השערות, ניסויים, תוצאות והחלטות. כל דור של מערכת ניסוי נבנה כדי לבדוק שאלה חדשה. 15 חודשים עבדתי על זה במשרה מלאה, ומאז אני ממשיך לצד העבודה.",
          "R&amp;D doesn&#39;t move in a straight line. It moves through questions, hypotheses, experiments, results and decisions. Each generation of test system was built to test a new question. I worked on it full time for 15 months, and I've continued alongside my job since."))
    steps = [(F.r_problem(L), L("מחקר והגדרת הבעיה", "Research and framing the problem"),
              L("התחלתי במחקרים ובפיזיקה: מה ידוע, מה כבר נוסה, ואיזה מידע מערכת חישה יכולה בכלל למדוד. במקביל, מחקר לקוחות צמצם רשימת שימושים ארוכה לנקודת התחלה אחת, חיפוש והצלה. המטרה הייתה להפוך רעיון כללי לשאלות שאפשר לבדוק בניסוי.",
                "I started with the research papers and the physics: what is known, what has been tried, and what a sensing system can measure at all. In parallel, customer research narrowed a long list of uses to one starting point, search and rescue. The aim was to turn a general idea into questions an experiment can test.")),
             (F.r_generations(L), L("אבות טיפוס ראשונים", "First prototypes"),
              L("בניתי שני דורות של מערכות ניסוי מרכיבים זמינים. הן לא נועדו להדגים מוצר, אלא לבדוק מה אפשר למדוד ואיך הסביבה משפיעה על המדידה. הדור הראשון זיהה תנועה ונוכחות. השני הוסיף מידע על כיוון, ובתוך החדר קלט גם דופק.",
                "I built two generations of test systems from available components. They weren&#39;t meant to demo a product, but to find out what can be measured and how the surroundings affect it. The first generation detected motion and presence. The second added direction, and inside the room it also picked up heart rate.")),
             (F.r_bench(L), L("תשתית מחקר", "Research infrastructure"),
              L("כדי לעבור לניסויים מורכבים יותר בניתי תשתית: כלי איסוף נתונים משלי, כשהכלי הקיים לא התאים למערכת, כלי ניתוח, וארכיטקטורת תוכנה שמחזיקה הכול יחד. עליה רצו סדרות ניסויים שיטתיות, יציבות, תנועה, כיווניות, רעש ושגיאות מדידה, כל אחת עם יעד מוגדר.",
                "To run more complex experiments I built the infrastructure: my own data capture tool, when the existing one didn&#39;t fit the system, analysis tools, and a software architecture that holds it together. Systematic experiment series ran on it, stability, motion, direction, noise and measurement error, each with a stated goal.")),
             (F.r_capab(L), L("הבנת המגבלות", "Understanding the limits"),
              L("בתוך החדר, עם קשר עין, זיהוי של אדם עבד באופן אמין. מבעד לקיר, המערכת הבחינה רק בין ״יש מישהו״ ל״אין אף אחד״. במקום להוסיף עוד אלגוריתם, חקרתי למה. המסקנה: לא כל מגבלה נפתרת בתוכנה. המקור כאן היה בתשתית המדידה.",
                "Inside the room, with line of sight, detecting a person worked reliably. Through a wall, the system could only tell “someone” from “no one”. Instead of adding another algorithm, I looked into why. The conclusion: not every limit is solved in software. This one came from the measurement infrastructure.")),
             (F.r_blueprint(L), L("גיבוש כיוון הפיתוח הבא", "Shaping the next direction"),
              L("את המסקנות תרגמתי לדרישות ממערכת ייעודית ולתוכנית מחקר מעודכנת. המטרה היא לצמצם את הפער בין היתכנות טכנולוגית לבין מערכת מעשית.",
                "I turned the conclusions into requirements for a dedicated system and an updated research plan. The aim is to close the gap between technical feasibility and a practical system."))]
    A('<ol class="ts-steps">')
    for i, (fig, h, p) in enumerate(steps):
        A(f'<li><div class="ts-step-text"><span class="ts-n">{L("שלב", "Stage")} {i + 1}</span><h3>{h}</h3><p>{p}</p></div><figure>{fig}</figure></li>')
    A('</ol>')
    A(f'<p class="ts-note">{L("ההמחשות בחלק הזה כלליות. אינן מציגות את מבנה המערכת, את רכיביה או נתוני מדידה.", "The illustrations here are general. They don&#39;t show the system&#39;s design, components or measured data.")}</p>')
    A('</section>')

    # ------------------------------------------------------------ 08 method
    cyc = [L("שאלה", "Question"), L("השערה", "Hypothesis"), L("תכנון ניסוי", "Design"), L("מדידה", "Measure"), L("ניתוח", "Analyze"), L("החלטה", "Decide"), L("השאלה הבאה", "Next question")]
    sec("method", "08", L("השיטה", "Method"), L("לא לנחש. למדוד, לבדוק ולהחליט.", "Don't guess. Measure, test, decide."),
        L("בכל שלב תרגמתי בעיה מורכבת לשאלות קטנות יותר, הגדרתי איך בודקים אותן, בניתי ניסוי ונתחתי את התוצאות. כך אפשר להבחין בין רעיון שנשמע מבטיח לבין כיוון שהנתונים מצדיקים. תוצאה שלא מתאימה להשערה היא לא בהכרח כישלון. היא יכולה להצביע על מגבלה, על הנחה שגויה או על שאלה חדשה.",
          "At every stage I broke a complex problem into smaller questions, defined how to test them, built the experiment and analyzed the results. That separates an idea that sounds promising from a direction the data justifies. A result that doesn&#39;t match the hypothesis isn&#39;t necessarily a failure. It can point to a limit, a wrong assumption or a new question."))
    cyc_txt = [L("מפרקים בעיה גדולה לשאלה אחת שאפשר לענות עליה.", "Break a big problem into one answerable question."),
               L("מה אני מצפה לראות, ולמה.", "What I expect to see, and why."),
               L("יעד שנקבע מראש, וביקורת שמולה בודקים.", "A goal set in advance, and a control to test against."),
               L("איסוף נתונים בתנאים מתועדים.", "Collect data under documented conditions."),
               L("האם התוצאה עוברת את הביקורת, או רק נראית טוב?", "Does the result beat the control, or just look good?"),
               L("להמשיך, לשנות או לעצור.", "Continue, change or stop."),
               L("כל תשובה פותחת את השאלה שאחריה.", "Every answer opens the next question.")]
    A(f'<div class="split ts-cycle"><figure>{F.cycle(L, cyc)}</figure><ol>' + "".join(f"<li><b>{c}</b> {x}</li>" for c, x in zip(cyc, cyc_txt)) + '</ol></div>')
    A(f'<div class="callout ts-example"><p>{L("<strong>דוגמה מהדרך.</strong> גישה אחת נראתה כמעט מושלמת, עד שהביקורת הראתה שהיא תופסת סחיפה איטית של הציוד ולא אדם. מאז, אצלי תוצאה נחשבת רק אחרי שהיא עוברת את הביקורת.", "<strong>An example from the research.</strong> One approach looked almost perfect, until the control showed it was catching slow drift in the equipment, not a person. Since then, a result counts for me only once it beats the control.")}</p></div>')
    areas = [L("מחקר מדעי וטכנולוגי", "Scientific and technical research"), L("הגדרת דרישות מערכת", "System requirements"), L("בחינת חלופות", "Weighing alternatives"), L("בניית סביבות ניסוי", "Building test setups"), L("פיתוח כלי תוכנה", "Software tools"), L("עיבוד וניתוח נתונים", "Data processing and analysis"), L("בדיקת השערות", "Hypothesis testing"), L("תיעוד וניהול ידע", "Documentation and knowledge management"), L("קבלת החלטות הנדסיות", "Engineering decisions")]
    A(f'<p class="ts-sub">{L("תחומי העבודה במחקר:", "Areas of work in the research:")}</p><ul class="tags">' + "".join(f"<li>{a}</li>" for a in areas) + '</ul>')
    A(f'<p class="ts-aside">{L(f"ככלי עבודה אני נעזר ב<a href=\"{pre}/projects/agent-system/\">מערכת סוכני AI שבניתי</a>, לפיתוח, בדיקות, ניתוח ותיעוד, בפיקוח שלי.", f"As a working tool I use <a href=\"{pre}/projects/agent-system/\">an AI agent system I built</a> for development, testing, analysis and documentation, under my review.")}</p>')
    A('</section>')

    # ------------------------------------------------------------ 09 decisions
    sec("decisions", "09", L("ההחלטות", "Decisions"), L("לדעת מתי לשנות כיוון", "Knowing when to change direction"),
        L("התקדמות במחקר לא נמדדת רק בניסויים שהצליחו. לפעמים המסקנה החשובה ביותר היא להבין למה גישה מסוימת מוגבלת, מה מקור המגבלה, והאם נכון להמשיך להשקיע בה.",
          "Progress in research isn&#39;t measured only by experiments that worked. Sometimes the most important conclusion is why an approach is limited, where the limit comes from, and whether to keep investing in it."))
    dec = [(L("שוק ראשון", "First market"), L("להתחיל ממשתמש אחד", "Start with one user"),
            L("רשימת שימושים ארוכה. במה מתחילים?", "A long list of uses. Where to start?"),
            L("חיפוש והצלה, לפי מחקר הלקוחות.", "Search and rescue, based on the customer research."),
            L("כללי בדיקה מחייבים: צוות חילוץ לא יכול להקליט קודם את המבנה הריק או להציב מכשיר בצד השני. שיטה שצריכה את זה לא נחשבת, גם אם היא עובדת יפה במעבדה.", "Binding test rules: a rescue team can't record the empty building first or place a device on the far side. A method that needs that doesn't count, however well it works in the lab.")),
           (L("מקור המגבלה", "Source of the limit"), L("לעצור ולחקור, לא להוסיף עוד", "Stop and investigate, don't pile on"),
            L("מבעד לקיר, התוצאות נעצרו ב״יש או אין״. להוסיף עוד אלגוריתם?", "Through a wall, results stopped at “someone or no one”. Add another algorithm?"),
            L("לעצור ולאתר את מקור המגבלה.", "Stop and trace where the limit comes from."),
            L("ההבנה שצריך לתכנן את מערכת החישה כמכלול, ולא להתייחס לחומרה ולתוכנה כבעיות נפרדות. ההבנה הזו מכתיבה את הדרישות מהמערכת הבאה.", "The understanding that the sensing system must be designed as a whole, not hardware and software as separate problems. That shapes the requirements for the next system.")),
           (L("מיקוד", "Focus"), L("לחזור למטרה האחת", "Back to the one goal"),
            L("לתקופה מסוימת העבודה נסחפה למיפוי של החדר, עם תוצאות יפות.", "For a while the work drifted toward mapping the room, with nice results."),
            L("לחזור למטרה שחשובה: אדם מאחורי קיר.", "Return to the goal that matters: a person behind a wall."),
            L("מאז כל צעד נבדק מול המטרה הזו.", "Since then every step is checked against that goal."))]
    nots = [L("להמשיך עם הרשימה הארוכה", "Keep the long list"), L("להוסיף עוד אלגוריתם", "Add another algorithm"), L("להמשיך עם המיפוי, כי הוא נראה טוב", "Keep mapping, because it looked good")]
    A('<ol class="ts-forks">')
    for (k, h, q, d, r), n in zip(dec, nots):
        A(f'<li><div class="ts-fq"><span class="ts-n">{k}</span><h3>{h}</h3><p>{q}</p></div><div class="ts-fb"><div class="ts-off"><small>{L("הדרך שלא נבחרה", "Path not taken")}</small><p>{n}</p></div><div class="ts-on"><small>{L("הדרך שנבחרה", "Path taken")}</small><p>{d}</p></div></div><div class="ts-fr"><small>{L("מה זה נתן", "What it gave")}</small><p>{r}</p></div></li>')
    A('</ol></section>')

    # ------------------------------------------------------------ 10 four worlds
    sec("worlds", "10", L("ממחקר למוצר", "From research to product"), L("האתגר האמיתי: לחבר בין ארבעה עולמות", "The real challenge: connecting four worlds"))
    w = [(L("מדע", "Science"), L("להבין את התופעות הפיזיקליות ומה בכלל אפשר למדוד.", "Understand the physics and what can be measured at all.")),
         (L("הנדסה", "Engineering"), L("לתכנן מערכת שמתמודדת עם מגבלות המדידה והעיבוד.", "Design a system that copes with the limits of measurement and processing.")),
         (L("מוצר", "Product"), L("להפוך יכולת טכנולוגית לכלי שאדם מבין ומפעיל.", "Turn a technical capability into a tool a person understands and operates.")),
         (L("עסק", "Business"), L("לבחון את הצורך, את הנגישות הכלכלית ואת ההיתכנות להפוך את זה לפתרון מעשי.", "Test the need, the affordability and whether it can become a practical solution."))]
    A(f'<div class="split ts-worlds"><figure>{F.worlds(L, w)}</figure><dl>' + "".join(f'<div><dt>{h}</dt><dd>{p}</dd></div>' for h, p in w) + '</dl></div><div>')
    A(f'<p class="ts-big">{L("הצלחה של מיזם טכנולוגי לא נמדדת רק בשאלה אם אפשר להדגים תופעה במעבדה. היא תלויה גם בשאלה אם אפשר לבנות סביבה הנדסית מתאימה, להפוך את היכולת למוצר ולתת ערך למשתמש בעולם האמיתי. את החיבור הזה אני מנסה ליצור.", "A tech venture&#39;s success isn&#39;t measured only by whether a phenomenon can be shown in a lab. It also depends on building the right engineering setup, turning the capability into a product and delivering value to a real user. That connection is what I&#39;m trying to make.")}</p></div></section>')

    # ------------------------------------------------------------ 11 role
    sec("role", "11", L("התפקיד שלי", "My role"), L("להוביל פרויקט שאין לו הוראות הרכבה", "Leading a project with no assembly instructions"),
        [L("ב־TesseraSense אני מוביל את המחקר והפיתוח: מהגדרת הבעיה ובחינת האפשרויות הטכנולוגיות, דרך בניית מערכות ניסוי וניתוח תוצאות, ועד גיבוש כיוון הפיתוח. הפרויקט מחייב אותי לשלב בין תחומי ידע, ללמוד לבד נושאים חדשים, לבחון הנחות ולקבל החלטות כשאין פתרון ידוע מראש.",
           "At TesseraSense I lead the research and development: from framing the problem and weighing the technical options, through building test systems and analyzing results, to setting the development direction. It requires me to combine fields, learn new subjects on my own, test assumptions and decide when there is no known answer."),
         L("לצד העבודה ההנדסית אני מגדיר את חזון המוצר, בוחן את הצורך ומתרגם את השימוש העתידי לדרישות.", "Alongside the engineering, I define the product vision, test the need and translate future use into requirements.")])
    ar = [(L("חזון ודרישות מערכת", "Vision and system requirements"), L("מה המוצר צריך לעשות, ומה שיטה צריכה לקיים כדי להיחשב.", "What the product must do, and what a method must meet to count.")),
          (L("הובלת המחקר", "Leading the research"), L("תוכנית המחקר, סדר השאלות וההחלטה מה בודקים עכשיו.", "The research plan, the order of questions and what to test now.")),
          (L("בחינת פתרונות וטכנולוגיות", "Weighing solutions and technologies"), L("מה קיים, מה כבר נוסה, ואיפה יש מקום לגישה אחרת.", "What exists, what's been tried, and where another approach fits.")),
          (L("תכנון מערכות ניסוי", "Designing test systems"), L("שני דורות של אבות טיפוס מחקריים, כל אחד לשאלה אחרת.", "Two generations of research prototypes, each for a different question.")),
          (L("אינטגרציה בין חומרה לתוכנה", "Hardware–software integration"), L("לחבר רכיבים זמינים, כלי איסוף וכלי ניתוח למערכת אחת שעובדת.", "Joining available components, capture and analysis tools into one working system.")),
          (L("תשתיות מחקר", "Research infrastructure"), L("כלי איסוף וניתוח משלי, שעליהם רצו הניסויים.", "My own capture and analysis tools that the experiments ran on.")),
          (L("ניתוח תוצאות", "Analyzing results"), L("כל תוצאה נבדקת מול ביקורת לפני שמסיקים ממנה משהו.", "Every result is checked against a control before drawing conclusions.")),
          (L("ניהול תהליך הפיתוח", "Managing development"), L("יעדים, סדר עבודה ותיעוד, עם סוכני AI שעובדים בפיקוח שלי.", "Goals, work order and documentation, with AI agents working under my review.")),
          (L("ניהול סיכונים טכנולוגיים", "Technical risk"), L("לזהות איפה גישה נתקעת, ומה מקור המגבלה.", "Spotting where an approach stalls, and where the limit comes from.")),
          (L("היתכנות עסקית ומוצרית", "Business and product feasibility"), L("מחקר לקוחות, בחירת שוק ראשון, ונגישות כלכלית כעיקרון.", "Customer research, choosing a first market, and affordability as a principle."))]
    themes = [(L("מחקר", "Research"), L("הובלתי את המחקר: תוכנית, סדר שאלות, בחינה של מה שכבר קיים, וניתוח כל תוצאה מול ביקורת לפני שמסיקים ממנה.", "I led the research: the plan, the order of questions, reviewing what already exists, and checking every result against a control before concluding."), [ar[1][0], ar[2][0], ar[6][0]]),
              (L("בנייה", "Building"), L("תכננתי ובניתי שני דורות של מערכות ניסוי, חיברתי רכיבים זמינים לכלי איסוף וניתוח משלי, והקמתי את התשתית שעליה רצו הניסויים.", "I designed and built two generations of test systems, joined available components with my own capture and analysis tools, and set up the base the experiments ran on."), [ar[3][0], ar[4][0], ar[5][0]]),
              (L("מוצר ועסק", "Product and business"), L("הגדרתי את חזון המוצר ואת הדרישות, ערכתי מחקר לקוחות, בחרתי שוק ראשון, וקבעתי נגישות כלכלית כעיקרון.", "I defined the product vision and requirements, ran customer research, chose a first market, and set affordability as a principle."), [ar[0][0], ar[9][0]]),
              (L("ניהול", "Management"), L("ניהלתי יעדים, סדר עבודה ותיעוד עם סוכני AI בפיקוח שלי, וזיהיתי איפה גישה נתקעת ומה מקור המגבלה.", "I managed goals, work order and documentation with AI agents under my review, and identified where an approach stalled and why."), [ar[7][0], ar[8][0]])]
    A('<div class="ts-themes">' + "".join(f'<div><h3>{h}</h3><p>{p}</p><ul class="tags">' + "".join(f"<li>{x}</li>" for x in tags) + '</ul></div>' for h, p, tags in themes) + '</div>')
    who = [(L("אני", "Me"), L("החזון, תוכנית המחקר, מחקר הלקוחות, תכנון הניסויים, ניתוח התוצאות וההחלטות.", "The vision, research plan, customer research, experiment design, analysis of results and the decisions.")),
           (L("בסיוע סוכני AI", "With AI agents"), L("את רוב הקוד כתבו סוכני AI. אני תכננתי אותו, בדקתי אותו והנחיתי אותם.", "AI agents wrote most of the code. I planned it, reviewed it and directed them.")),
           (L("מקורות חיצוניים", "External sources"), L("מחקרים שפורסמו ורכיבים זמינים מהמדף.", "Published research and off-the-shelf components."))]
    A(f'<div class="ts-who" aria-label="{L("מי עשה מה", "Who did what")}">' + "".join(f'<div><b>{h}</b><p>{p}</p></div>' for h, p in who) + '</div>')
    A('</section>')

    # ------------------------------------------------------------ 12 status
    sec("status", "12", L("איפה זה עומד", "Where it stands"), L("המחקר ממשיך. התמונה ההנדסית נעשית ברורה יותר.", "The research continues. The engineering picture is getting clearer."),
        L("TesseraSense הוא מיזם פעיל בשלבי מחקר ופיתוח. אחרי 15 חודשים במשרה מלאה הוא ממשיך לצד העבודה, צעד אחרי צעד. זה Deep Tech, והוא דורש פיתוח ארוך ויסודי. מה שקיים היום הוא אבות טיפוס מחקריים, לא מוצר.",
          "TesseraSense is an active venture in research and development. After 15 months full time it continues alongside my job, step by step. It&#39;s deep tech, and it needs long, careful development. Today the project has research prototypes, not a product."))
    cols = [("done", L("עבודה שבוצעה", "Done"), [L("מחקר טכנולוגי ומחקר לקוחות", "Technical and customer research"), L("שני דורות של מערכות ניסוי", "Two generations of test systems"), L("כלי איסוף וניתוח נתונים משלי", "My own data capture and analysis tools"), L("סדרות ניסויים שיטתיות מול ביקורות", "Systematic experiment series against controls"), L("זיהוי אמין של אדם באותו חדר, עם קשר עין", "Reliable detection of a person in the same room, with line of sight"), L("אבחון של מקור המגבלה מבעד לקיר", "Diagnosing the source of the through-wall limit")]),
            ("now", L("השלב הנוכחי", "Now"), [L("גיבוש דרישות למערכת ייעודית", "Defining requirements for a dedicated system"), L("עדכון תוכנית המחקר והפיתוח", "Updating the R&amp;D plan"), L("המשך לצד העבודה", "Continuing alongside my job")]),
            ("goal", L("חזון עתידי · יעדים", "Future vision · goals"), [L("כלי נייד ונגיש כלכלית לצוותי חילוץ", "A portable, affordable tool for rescue teams"), L("מידע שאדם בשטח מבין בלי ידע בעיבוד אותות", "Information a field user understands without signal-processing knowledge"), L("התמודדות עם סביבות מורכבות ואי־ודאות", "Coping with complex settings and uncertainty")])]
    A('<div class="ts-status3">')
    for c, h, items in cols:
        A(f'<div class="ts-{c}"><h3>{h}</h3><ul>' + "".join(f"<li>{x}</li>" for x in items) + '</ul></div>')
    A('</div>')
    A(f'<p class="ts-note">{L("היעדים הם כיוון, לא הבטחה ולא לוח זמנים.", "Goals are a direction, not a promise or a timeline.")}</p>')
    A('</section>')

    # ------------------------------------------------------------ ending
    A(f'<aside class="ts-end"><h2>{L("יש עדיין הרבה דברים שהעין האנושית לא יכולה לראות", "There is still a lot the human eye can't see")}</h2>')
    A(f'<p>{L("TesseraSense נולד מהרצון לבדוק איך טכנולוגיה יכולה להרחיב את ההבנה שלנו את הסביבה, ולתת מידע במקומות שאמצעים רגילים לא מגיעים אליהם. זה פרויקט מתמשך שמשלב מחקר, הנדסה, יזמות וחשיבה על מוצר.", "TesseraSense came from wanting to explore how technology can widen our understanding of our surroundings, and give information where ordinary means can&#39;t reach. It&#39;s an ongoing project that combines research, engineering, entrepreneurship and product thinking.")}</p>')
    A(f'<p>{L("אשמח לשיחה מקצועית עם אנשים מתחומי החישה, עיבוד האותות, החומרה, הנדסת המערכות והיזמות הטכנולוגית.", "I&#39;m glad to talk with people in sensing, signal processing, hardware, systems engineering and tech entrepreneurship.")}</p>')
    A(f'<div class="ts-cta"><a class="btn btn-primary" href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a><a class="btn" href="{LINKEDIN}" rel="me noopener" lang="en">LinkedIn ↗</a></div></aside>')
    A('</div>')
    return "\n".join(o)


FM_HE = '''---
title: "TesseraSense: לראות מעבר למכשולים"
summary: "מיזם Deep Tech שאני מוביל: מחקר ופיתוח של חישה אלחוטית שנועדה לזהות נוכחות אנושית מעבר למכשולים, בשביל צוותי חיפוש והצלה."
pitch: "לראות את מה שהעין לא יכולה: חישה אלחוטית שנועדה לזהות נוכחות אנושית מעבר למכשולים."
role: "מייסד ומוביל המחקר. הגדרתי את החזון ואת תוכנית המחקר, עשיתי את מחקר הלקוחות, בניתי את מערכות הניסוי, תכננתי את הניסויים והחלטתי מתי לשנות כיוון. את רוב הקוד כתבו סוכני AI שהנחיתי ובדקתי."
contributions: ["חזון המוצר ותוכנית המחקר","מחקר לקוחות ובחירת שוק ראשון","שני דורות של מערכות ניסוי וכלי נתונים משלי","ניסויים שיטתיים מול ביקורות והחלטות כיוון"]
stack: [{"name":"חישה אלחוטית","why":"מחקר ופיתוח של זיהוי נוכחות אנושית מעבר למכשולים"},{"name":"מערכות ניסוי","why":"שני דורות של אבות טיפוס מחקריים"},{"name":"C ו־Python","why":"כלי איסוף וניתוח משלי"},{"name":"סוכני AI","why":"פיתוח, בדיקות וניתוח, בפיקוח שלי"}]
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
role: "Founder and research lead. I defined the vision and the research plan, ran the customer research, built the test systems, designed the experiments and decided when to change direction. AI agents wrote most of the code under my direction and review."
contributions: ["Product vision and research plan","Customer research and choosing a first market","Two generations of test systems and my own data tools","Systematic experiments against controls, and direction calls"]
stack: [{"name":"Wireless sensing","why":"R&D on detecting human presence beyond obstacles"},{"name":"Test systems","why":"Two generations of research prototypes"},{"name":"C and Python","why":"My own capture and analysis tools"},{"name":"AI agents","why":"Development, testing and analysis, under my review"}]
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
        body = page(Lang(lang == "he"))
        (ROOT / f"src/content/projects/{lang}/tessera-sense.md").write_text(fm + "\n" + body + "\n", encoding="utf8")
    if "--cover" in sys.argv:
        cover()
    print("ok")
