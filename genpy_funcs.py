"""مولّد تلقائياً — مكتبة genpy لـ APL.

مكتبة genpy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية genpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GENPY_FUNCS = {
    "جينبي_اسيجن": "genpy.Assign",
    "جينبي_اسيجن_جينيرات": "genpy.Assign.generate",
    "جينبي_اسيرت": "genpy.Assert",
    "جينبي_اسيرت_جينيرات": "genpy.Assert.generate",
    "جينبي_باس": "genpy.Pass",
    "جينبي_باس_جينيرات": "genpy.Pass.generate",
    "جينبي_جينيرابل": "genpy.Generable",
    "جينبي_جينيرابل_جينيرات": "genpy.Generable.generate",
    "جينبي_ريتورن": "genpy.Return",
    "جينبي_ريتورن_جينيرات": "genpy.Return.generate",
    "جينبي_ريس": "genpy.Raise",
    "جينبي_ريس_جينيرات": "genpy.Raise.generate",
    "جينبي_ستاتيمينت": "genpy.Statement",
    "جينبي_ستاتيمينت_جينيرات": "genpy.Statement.generate",
    "جينبي_سطر": "genpy.Line",
    "جينبي_سطر_جينيرات": "genpy.Line.generate",
    "جينبي_سويت": "genpy.Suite",
    "جينبي_سويت_أدرج": "genpy.Suite.insert",
    "جينبي_سويت_ألحق": "genpy.Suite.append",
    "جينبي_سويت_جينيرات": "genpy.Suite.generate",
    "جينبي_سويت_مدّد": "genpy.Suite.extend",
    "جينبي_سويت_مدّد_سجل_بلوك": "genpy.Suite.extend_log_block",
    "جينبي_سويت_يف_نيسيساري": "genpy.suite_if_necessary",
    "جينبي_فروم_يمبورت": "genpy.FromImport",
    "جينبي_فروم_يمبورت_جينيرات": "genpy.FromImport.generate",
    "جينبي_فور": "genpy.For",
    "جينبي_فور_ينترو_سطر": "genpy.For.intro_line",
    "جينبي_فونكتيون": "genpy.Function",
    "جينبي_فونكتيون_جينيرات": "genpy.Function.generate",
    "جينبي_كلاس": "genpy.Class",
    "جينبي_كلاس_جينيرات": "genpy.Class.generate",
    "جينبي_كوستوم_لوب": "genpy.CustomLoop",
    "جينبي_كوستوم_لوب_اوترو_سطر": "genpy.CustomLoop.outro_line",
    "جينبي_كوستوم_لوب_ينترو_سطر": "genpy.CustomLoop.intro_line",
    "جينبي_كوليكتيون": "genpy.Collection",
    "جينبي_كوليكتيون_جينيرات": "genpy.Collection.generate",
    "جينبي_كومينت": "genpy.Comment",
    "جينبي_كومينت_جينيرات": "genpy.Comment.generate",
    "جينبي_لوب": "genpy.Loop",
    "جينبي_لوب_اوترو_سطر": "genpy.Loop.outro_line",
    "جينبي_لوب_جينيرات": "genpy.Loop.generate",
    "جينبي_لوب_ينترو_سطر": "genpy.Loop.intro_line",
    "جينبي_ماك_مولتيبل_يفس": "genpy.make_multiple_ifs",
    "جينبي_وهيل": "genpy.While",
    "جينبي_وهيل_ينترو_سطر": "genpy.While.intro_line",
    "جينبي_يف": "genpy.If",
    "جينبي_يف_جينيرات": "genpy.If.generate",
    "جينبي_يلد": "genpy.Yield",
    "جينبي_يلد_جينيرات": "genpy.Yield.generate",
    "جينبي_يمبورت": "genpy.Import",
    "جينبي_يمبورت_اس": "genpy.ImportAs",
    "جينبي_يمبورت_اس_جينيرات": "genpy.ImportAs.generate",
    "جينبي_يمبورت_جينيرات": "genpy.Import.generate",
}

GENPY_CONSTS = {
    "جينبي_فيرسيون_فيرسيون_TEXT": "genpy.version.VERSION_TEXT",
}

IMPORT_MODULES = ['genpy', 'genpy.version']
IMPORT_CHECK = r"(?<![\w.])(?:genpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GENPY_HELP = [
    "# genpy - مكتبة genpy للغة APL",
]

_GENPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _genpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GENPY_CONSTS:
        return GENPY_CONSTS[word]
    if word in GENPY_FUNCS:
        return GENPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GENPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GENPY_TOKEN.sub(_genpy_replace, text)
