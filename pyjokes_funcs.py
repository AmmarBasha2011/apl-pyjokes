"""مولّد تلقائياً — مكتبة pyjokes لـ APL.

مكتبة pyjokes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyjokes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYJOKES_FUNCS = {
    "بيجوكيس_بيجوكيس_جلب_جوك": "pyjokes.pyjokes.get_joke",
    "بيجوكيس_بيجوكيس_جلب_جوكيس": "pyjokes.pyjokes.get_jokes",
    "بيجوكيس_بيجوكيس_فوريفير": "pyjokes.pyjokes.forever",
    "بيجوكيس_كلي_إنشاء_ارجبارسير": "pyjokes.cli.create_argparser",
    "بيجوكيس_كلي_مين": "pyjokes.cli.main",
    "بيجوكيس_يكسك_بيجوكيس_خطأ": "pyjokes.exc.PyjokesError",
    "بيجوكيس_يكسك_كاتيجوري_نوت_فاوند_خطأ": "pyjokes.exc.CategoryNotFoundError",
    "بيجوكيس_يكسك_لانجواج_نوت_فاوند_خطأ": "pyjokes.exc.LanguageNotFoundError",
}

PYJOKES_CONSTS = {
}

IMPORT_MODULES = ['pyjokes', 'pyjokes.cli', 'pyjokes.exc', 'pyjokes.pyjokes']
IMPORT_CHECK = r"(?<![\w.])(?:pyjokes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYJOKES_HELP = [
    "# pyjokes - مكتبة pyjokes للغة APL",
]

_PYJOKES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyjokes_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYJOKES_CONSTS:
        return PYJOKES_CONSTS[word]
    if word in PYJOKES_FUNCS:
        return PYJOKES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYJOKES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYJOKES_TOKEN.sub(_pyjokes_replace, text)
