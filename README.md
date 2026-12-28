# ديواني حُرّ — Diwani Hur

خط عربي عرضي حر بروح ديوانية، مرخّص بـ **SIL Open Font License 1.1**،
قابل للاستخدام في جميع الحالات: التجاري، والتضمين في الوثائق والتطبيقات،
والويب (`@font-face`)، وإعادة التوزيع والتعديل — بشرطي OFL: لا يُباع الخط
وحده، وتبقى الرخصة وإشعارات الحقوق معه، ولا يُستخدم اسم «Diwani Hur» لنسخة
معدّلة دون إذن (انظر `OFL.txt`).

A free Arabic display font with a diwani spirit, licensed under the
**SIL Open Font License 1.1** — usable commercially, embedded in documents
and apps, served on the web, redistributed and modified, under the OFL terms
(see `OFL.txt`): the font may not be sold by itself, the licence and
copyright notices must stay with it, and modified versions may not use the
name "Diwani Hur" without permission.

![Specimen](specimen/specimen.png)

## الأوزان / Styles

| الملف | الوصف |
|---|---|
| `fonts/DiwaniHur-Regular.ttf` / `.woff2` | عادي — عناوين ونصوص عرضية |
| `fonts/DiwaniHur-Bold.ttf` / `.woff2` | عريض — عناوين وبسملة وشعارات |
| `fonts/DiwaniHurJali-Regular.ttf` / `.woff2` | «جلي» أكثف وأكثر انحناءً — عرض زخرفي قصير |

العائلتان: `Diwani Hur` (Regular/Bold) و`Diwani Hur Jali`.
تغطية أميري كاملة موروثة: العربية بعلاماتها القرآنية وتراكيبها (GSUB/GPOS)،
واللاتينية والأرقام العربية والمشرقية.

## الاستخدام على الويب / Web use

```css
@font-face {
  font-family: "Diwani Hur";
  src: url("fonts/DiwaniHur-Bold.woff2") format("woff2");
  font-weight: 700;
  font-display: swap;
}
h1 { font-family: "Diwani Hur", serif; }
```

## كيف بُني؟ / How it was made

اشتقاق أصلي بتحويلات هندسية مبرمجة على محيطات خط **Amiri** الحر (OFL 1.1،
دون اسم محفوظ في ترويسة رخصته)، لا نسخ لأي خط ديواني ملكي:

- ضغط أفقي (×0.80، والجلي ×0.72) لنسيج كثيف متشابك؛
- ميل خلفي وانحناء تربيعي للصواعد فتلتف قممها كخطافات الديواني؛
- تقصير الصواعد وتعميق الأكواب والنوازل (×1.20، والجلي ×1.26)؛
- تحويل العروض ومراسي GPOS وقيمه بالتحويل نفسه فتبقى النقط والعلامات
  والاتصال الانسيابي مسجّلة على حروفها؛
- حذف بايتات التلميح (hinting) المكتوبة للمحيطات الأصلية بدل تركها تقاوم
  الأشكال الجديدة؛ و`fsType=0` (تضمين قابل للتثبيت) لجميع الحالات.

إعادة البناء: `python3 build.py` (يحتاج `fonttools` و`brotli`، وPillow مع
libraqm للعينة؛ يجلب أميري من مستودع Google Fonts إن غاب من `src/`).

## حدود صريحة / Honest limits

- هذا **مستوحى من الديواني** لا ديواني تقليدي مرسوم بيد خطاط: هيكله نسخي
  (أميري) أعيدت نسبه وانحناؤه وكثافته، فلا تراكيب مكدّسة مرسومة خصيصًا ولا
  زخارف ملء الفراغ ولا أشكال حروف ديوانية خالصة (كالألف المزخرفة واللام-ألف
  المتعانقة رسمًا). من يحتاج ديوانيًا أصيلًا لفرمان أو لوحة فهذا بداية حرة
  لا بديل عن خطاط أو خط متخصص.
- بلا تلميح (hinting): عند الأحجام الصغيرة جدًا على شاشات منخفضة الدقة قد
  يلين وضوحه؛ هو خط عناوين وعرض، لا خط نصوص صغيرة.
- العلامات المركّبة الكثيفة (نص قرآني مشكول كاملًا) تعمل بتغطية أميري، لكن
  كثافة التحويل تجعلها أضيق؛ راجع عينتك قبل اعتمادها لمصحف.
- لم يُختبر بعد على Windows/macOS حقيقيين ولا في متصفحات بعينها؛ اختُبر
  تشكيله وتصييره بـ HarfBuzz/libraqm عبر Pillow وبفحص fontTools.

## الحقوق / Credits

التصميم الأصلي: مشروع Amiri (‏https://github.com/aliftype/amiri‏) © 2010-2022.
التحويلات والتسمية والحزم: مشروع Diwani Hur © 2026.
الرخصة كاملة في `OFL.txt` وسجل التغيير في `FONTLOG.md`.
