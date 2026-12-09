# נועה מפתחת — מדריך התקנה מפורט | פרק 1 v0.2
09.12.2026 · Windows 11 x64 · Python 3.12 · PyCharm

[פרק 1 המלא](../chapters/01-Setup-PyCharm.md) | [קוד התוכנית וההתנסות](../code/chapter01-setup/)

## גרסת PDF
הופק מדריך PDF בן 9 עמודים בעברית RTL, עם 11 איורי מסך מקוריים (המחשות, לא צילומי מסך מהתקנה בפועל) וקישורים לצילומי מסך רשמיים. שם הקובץ: `Noa_PyCharm_Installation_Guide_HE.pdf`. נבדקה פריסת 9 העמודים. הממשק בפועל עשוי להשתנות. קובץ ה־PDF המקומי טרם הועלה למאגר: כלי החיבור ל־GitHub מקבל טקסט או Base64 מפורש ואינו מקבל את נתיב הקובץ המקומי. אין לסמן את העלאת הקובץ הבינארי כהושלמה לפני אימות. להשלמה: בתיקיית documents בחרו Add file → Upload files, בחרו את ה־PDF שהורדתם מהשיחה, ובצעו commit. אין להחליף קבצים אחרים.

## 1. בחירת סביבת פיתוח
PyCharm מומלצת: IDE ייעודי ל־Python, ניהול פרויקטים ו־venv, דיבוג ומבנה המוכר מלימוד Android Studio. VS Code עם הרחבת Python מתאים גם הוא, במיוחד במחשב מוגבל משאבים. אין צורך להתקין את שניהם. ב־PyCharm המאוחד כלי הליבה חינמיים, ואין צורך ברישיון Pro.
בדקו ב־Windows: Settings → System → About → System type. ההנחיות עבור Windows 11 x64; במחשבי ARM נדרשת בדיקת תאימות נפרדת. נדרשים חיבור אינטרנט, מקום פנוי והרשאות התקנה.

## 2. התקנת Python
1. פתחו [Python downloads for Windows](https://www.python.org/downloads/windows/).
2. התקינו Python Install Manager ממקור רשמי. פתחו CMD חדש.
3. הפעילו:
```bat
py install 3.12
py -3.12 --version
```
צפוי Python 3.12.x. אם משגר ישן מתנגש, לאחר התקנת המנהל הרשמי נסו pymanager install 3.12, או פנו למנהל המעבדה. אין לעקוף הגבלות. גרסת 3.12 נבחרה כהכנה להמשך; תאימות הספריות תיבדק כאשר יידרשו.

## 3. התקנת PyCharm
הורידו [PyCharm ל־Windows](https://www.jetbrains.com/pycharm/download/?section=windows), בחרו מתקין x64, הפעילו אותו ועברו לפי Next → Install → Finish. אפשר לבחור קיצור דרך. הפעילו מתפריט Start. אין צורך להתקין Java בנפרד או להוסיף שירותי AI. תנאי שימוש ומדיניות בית הספר חלים.

## 4. יצירת NoaFirstApp
בחרו New Project (או File → New Project), סוג Pure Python אם מופיע, מיקום אישי נגיש בשם NoaFirstApp, Interpreter type = Project venv, Python version = 3.12. לחצו Create. אם המפרש אינו מופיע, בחרו Custom environment והצביעו על python.exe של ההתקנה. venv מבודדת את ספריות הפרויקט.
[צילום מסך רשמי – בחירת venv](https://resources.jetbrains.com/help/img/idea/2026.3/ij_create_python_project_venv.png) (הצילום מציג גרסת Python ומערכת הפעלה לדוגמה; בכיתה נבחר 3.12 ב־Windows).

## 5. הכרת הממשק
Project מציג קבצים, Editor משמש לכתיבה, Run לפלט וקלט, Terminal לפקודות מערכת, Interpreter מציג את סביבת Python. 
[צילום מסך רשמי – מבנה הממשק](https://resources.jetbrains.com/help/img/idea/2026.3/py_main_window_overview.png).
לחצו לחיצה ימנית על תיקיית הפרויקט → New → Python File → main. אם main.py כבר נוצר, השתמשו בו.
[צילום מסך רשמי – יצירת קובץ](https://resources.jetbrains.com/help/img/idea/2026.3/py_create_class.png).

## 6. תוכנית ראשונה
```python
print("ברוכים הבאים למערכת של נועה")
name = input("מה שמך? ")
print("שלום", name)
```
שמרו, לחצו לחיצה ימנית על העורך ובחרו Run 'main'. בחלון Run הקלידו נועה ולחצו Enter. הפלט הצפוי: ברוכים הבאים למערכת של נועה, שאלה מה שמך?, שלום נועה. הריצו פעם נוספת עם שם אחר. אין צורך בספריות חיצוניות.

## 7. בדיקות ותקלות
ב־Terminal, בתיקיית הפרויקט:
```powershell
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe -c "import sys; print(sys.executable)"
.\.venv\Scripts\python.exe -m pip --version
.\.venv\Scripts\python.exe main.py
```
הנתיב המודפס צריך להצביע על סביבת הפרויקט; אם שם התיקייה שונה התאימו את הנתיב. No interpreter: בחרו את המפרש בהגדרות. File not found: בדקו תיקייה ושם קובץ. המתנה לקלט: לחצו בתוך Run. עברית משובשת: בדקו UTF-8. היעדר הרשאות: פנו למנהל המעבדה. אין להעלות .venv או מידע מזהה למאגר ציבורי.

## 8. התנסות
צרו iris_input.py וקלטו אורך ורוחב עלה כותרת בס"מ באמצעות float(input(...)). הציגו את שני הערכים. בדקו 4.5 ו־1.5. אין חיזוי או אימון. [פתרון](../code/chapter01-setup/iris_input.py).
התלמיד יתעד גרסת Python, המפרש המקומי, הקבצים ופלט ההרצה. בדיקת הבנה: ההבדל בין IDE למפרש; תפקיד venv; Run מול Terminal; מה קורה כשמזינים טקסט במקום מספר. התקנה בפועל במעבדה טרם נבדקה.

## מקורות רשמיים
- [Python on Windows](https://docs.python.org/3/using/windows.html)
- [PyCharm installation](https://www.jetbrains.com/help/pycharm/installation-guide.html)
- [Unified PyCharm](https://www.jetbrains.com/help/pycharm/unified-pycharm.html)
- [Create a Python project](https://www.jetbrains.com/help/pycharm/creating-empty-project.html)
- [Create and run a first project](https://www.jetbrains.com/help/pycharm/creating-and-running-your-first-python-project.html)
- [PyCharm quick start](https://www.jetbrains.com/help/pycharm/quick-start-guide.html)
- [VS Code Python](https://code.visualstudio.com/docs/python/python-tutorial)

## נקודת עצירה
אין להתקין TensorFlow, Keras או Ursina במסגרת פרק זה. פרק 2 יתחיל רק לאחר השלמת ספר הלמידה העמוקה ובהוראה מפורשת של המשתמש.

## עדכון סטטוס העלאה — 09.12.2026
הקובץ [Noa_PyCharm_Installation_Guide_HE.pdf](Noa_PyCharm_Installation_Guide_HE.pdf) נמצא במאגר ואומת מול המקור המקומי לפי גודל ו־Git blob SHA. הוראות ההעלאה הידנית לעיל אינן נדרשות עוד.
