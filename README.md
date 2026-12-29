# ديواني حُرّ — Diwani Hur

> ⚠️ **تحذير تجريبي — Experimental warning (2026-12-29):** هذه الخطوط تجريبية إجرائية، حكم خبراء متخصصون أنها **غير صالحة الآن لأي استعمال إنتاجي** (لا متن ولا واجهة ولا عنوان ولا نص قرآني)، ودرجات العينات المفحوصة 0.5–3/10. لا تستعملها إلا للتجريب والتطوير حتى تجتاز بوابات قراءة عمياء ≥95% و7.5/10 عند كل متخصص (و8.5/10 قبل أي وصف قرآني). المتن على Noto Naskh والمشكول على Amiri/Scheherazade.
> These are experimental procedural fonts, judged **not fit for production use** yet (not body, UI, headings, or Qur'anic text). Use only for experimentation/development until they pass blind-reading ≥95% and 7.5/10 from every specialist (8.5/10 before any Qur'anic description).


<!-- downloads:start -->
## ⬇️ التحميل | Download

- [⬇️ `diwani-font-v0.1.0.zip`](https://github.com/owlsfiles-ai/diwani-font/releases/download/v0.1.0/diwani-font-v0.1.0.zip)
- [⬇️ `SHA256SUMS.txt`](https://github.com/owlsfiles-ai/diwani-font/releases/download/v0.1.0/SHA256SUMS.txt)
- [صفحة الإصدارات | Releases](https://github.com/owlsfiles-ai/diwani-font/releases)
<!-- downloads:end -->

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
| `fonts/DiwaniHur-Regular.ttf` / `.woff2` | **عادي** — مقروء، ضغط وانحناء خفيفان؛ عناوين ونصوص عرضية |
| `fonts/DiwaniHur-Bold.ttf` / `.woff2` | **عادي عريض** — بسملة وشعارات وعناوين |
| `fonts/DiwaniHurJali-Bold.ttf` / `.woff2` | **جلي** — كثيف مكدّس (ضغط ×0.68، أكواب عميقة، صواعد ملتفة بشدة)؛ عرض زخرفي قصير |
| `fonts/DiwaniHurRafie-Regular.ttf` / `.woff2` | **رفيع** — نحيف طويل الصواعد ملتفة القمم |
| `fonts/DiwaniHurSari-Regular.ttf` / `.woff2` | **سريع** — ميل خلفي شديد وخط منخفض انسيابي |

العائلات: `Diwani Hur` (Regular/Bold)، و`Diwani Hur Jali`، و`Diwani Hur Rafie`،
و`Diwani Hur Sari` — كلها OFL 1.1، والفرق بينها ظاهر في عينة المقارنة:

![Comparison](specimen/comparison.png)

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

- ضغط أفقي متفاوت بالنسخة (العادي ×0.86 حتى الجلي ×0.68) لنسيج كثيف متشابك؛
- ميل خلفي وانحناء تربيعي للصواعد فتلتف قممها كخطافات الديواني؛
- تقصير الصواعد (إلا الرفيع فيطيلها) وتعميق الأكواب والنوازل (×1.13–1.30 بالنسخة)؛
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
