Last updated: 2026-12-07

# مكتبة genpy للغة APL

مكتبة genpy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `genpy`.

## التثبيت

```
عمار مكتبة تحميل genpy
```

أو من داخل مشروعك:

```apl
استورد genpy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `genpy`، فلازم تكون متسطبة:

```
pip install genpy
```

## الكلمات اللي بتضيفها

**54 عنصراً عربياً** (الدوال: 53، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جينبي_اسيجن` | `genpy.Assign` | دالة |
| `جينبي_اسيجن_جينيرات` | `genpy.Assign.generate` | دالة |
| `جينبي_اسيرت` | `genpy.Assert` | دالة |
| `جينبي_اسيرت_جينيرات` | `genpy.Assert.generate` | دالة |
| `جينبي_باس` | `genpy.Pass` | دالة |
| `جينبي_باس_جينيرات` | `genpy.Pass.generate` | دالة |
| `جينبي_جينيرابل` | `genpy.Generable` | دالة |
| `جينبي_جينيرابل_جينيرات` | `genpy.Generable.generate` | دالة |
| `جينبي_ريتورن` | `genpy.Return` | دالة |
| `جينبي_ريتورن_جينيرات` | `genpy.Return.generate` | دالة |
| `جينبي_ريس` | `genpy.Raise` | دالة |
| `جينبي_ريس_جينيرات` | `genpy.Raise.generate` | دالة |
| `جينبي_ستاتيمينت` | `genpy.Statement` | دالة |
| `جينبي_ستاتيمينت_جينيرات` | `genpy.Statement.generate` | دالة |
| `جينبي_سطر` | `genpy.Line` | دالة |
| `جينبي_سطر_جينيرات` | `genpy.Line.generate` | دالة |
| `جينبي_سويت` | `genpy.Suite` | دالة |
| `جينبي_سويت_أدرج` | `genpy.Suite.insert` | دالة |
| `جينبي_سويت_ألحق` | `genpy.Suite.append` | دالة |
| `جينبي_سويت_جينيرات` | `genpy.Suite.generate` | دالة |
| `جينبي_سويت_مدّد` | `genpy.Suite.extend` | دالة |
| `جينبي_سويت_مدّد_سجل_بلوك` | `genpy.Suite.extend_log_block` | دالة |
| `جينبي_سويت_يف_نيسيساري` | `genpy.suite_if_necessary` | دالة |
| `جينبي_فروم_يمبورت` | `genpy.FromImport` | دالة |
| `جينبي_فروم_يمبورت_جينيرات` | `genpy.FromImport.generate` | دالة |
| `جينبي_فور` | `genpy.For` | دالة |
| `جينبي_فور_ينترو_سطر` | `genpy.For.intro_line` | دالة |
| `جينبي_فونكتيون` | `genpy.Function` | دالة |
| `جينبي_فونكتيون_جينيرات` | `genpy.Function.generate` | دالة |
| `جينبي_كلاس` | `genpy.Class` | دالة |
| `جينبي_كلاس_جينيرات` | `genpy.Class.generate` | دالة |
| `جينبي_كوستوم_لوب` | `genpy.CustomLoop` | دالة |
| `جينبي_كوستوم_لوب_اوترو_سطر` | `genpy.CustomLoop.outro_line` | دالة |
| `جينبي_كوستوم_لوب_ينترو_سطر` | `genpy.CustomLoop.intro_line` | دالة |
| `جينبي_كوليكتيون` | `genpy.Collection` | دالة |
| `جينبي_كوليكتيون_جينيرات` | `genpy.Collection.generate` | دالة |
| `جينبي_كومينت` | `genpy.Comment` | دالة |
| `جينبي_كومينت_جينيرات` | `genpy.Comment.generate` | دالة |
| `جينبي_لوب` | `genpy.Loop` | دالة |
| `جينبي_لوب_اوترو_سطر` | `genpy.Loop.outro_line` | دالة |
| `جينبي_لوب_جينيرات` | `genpy.Loop.generate` | دالة |
| `جينبي_لوب_ينترو_سطر` | `genpy.Loop.intro_line` | دالة |
| `جينبي_ماك_مولتيبل_يفس` | `genpy.make_multiple_ifs` | دالة |
| `جينبي_وهيل` | `genpy.While` | دالة |
| `جينبي_وهيل_ينترو_سطر` | `genpy.While.intro_line` | دالة |
| `جينبي_يف` | `genpy.If` | دالة |
| `جينبي_يف_جينيرات` | `genpy.If.generate` | دالة |
| `جينبي_يلد` | `genpy.Yield` | دالة |
| `جينبي_يلد_جينيرات` | `genpy.Yield.generate` | دالة |
| `جينبي_يمبورت` | `genpy.Import` | دالة |
| `جينبي_يمبورت_اس` | `genpy.ImportAs` | دالة |
| `جينبي_يمبورت_اس_جينيرات` | `genpy.ImportAs.generate` | دالة |
| `جينبي_يمبورت_جينيرات` | `genpy.Import.generate` | دالة |
| `جينبي_فيرسيون_فيرسيون_TEXT` | `genpy.version.VERSION_TEXT` | ثابت |
