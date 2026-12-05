"""مولّد تلقائياً — مكتبة unittest_parametrize لـ APL.

مكتبة unittest_parametrize للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية unittest_parametrize، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNITTEST_PARAMETRIZE_FUNCS = {
    "ونيتيست_باراميتريز_بارام": "unittest_parametrize.param",
    "ونيتيست_باراميتريز_باراميتريز": "unittest_parametrize.parametrize",
    "ونيتيست_باراميتريز_باراميتريزيد": "unittest_parametrize.parametrized",
    "ونيتيست_باراميتريز_باراميتريزيد_تيست_كاس": "unittest_parametrize.ParametrizedTestCase",
    "ونيتيست_باراميتريز_ماك_يد": "unittest_parametrize.make_id",
}

UNITTEST_PARAMETRIZE_CONSTS = {
}

IMPORT_MODULES = ['unittest_parametrize']
IMPORT_CHECK = r"(?<![\w.])(?:unittest_parametrize)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNITTEST_PARAMETRIZE_HELP = [
    "# unittest_parametrize - مكتبة unittest_parametrize للغة APL",
]

_UNITTEST_PARAMETRIZE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _unittest_parametrize_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UNITTEST_PARAMETRIZE_CONSTS:
        return UNITTEST_PARAMETRIZE_CONSTS[word]
    if word in UNITTEST_PARAMETRIZE_FUNCS:
        return UNITTEST_PARAMETRIZE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UNITTEST_PARAMETRIZE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UNITTEST_PARAMETRIZE_TOKEN.sub(_unittest_parametrize_replace, text)
