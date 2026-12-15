"""مولّد تلقائياً — مكتبة retworkx لـ APL.

مكتبة retworkx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية retworkx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RETWORKX_FUNCS = {
    "ريتوركس_ناميسباك_ريتوركس_لودير": "retworkx.namespace.RetworkxLoader",
    "ريتوركس_ناميسباك_ريتوركس_لودير_إنشاء_مودول": "retworkx.namespace.RetworkxLoader.create_module",
    "ريتوركس_ناميسباك_ريتوركس_لودير_حمّل_مودول": "retworkx.namespace.RetworkxLoader.load_module",
    "ريتوركس_ناميسباك_ريتوركس_لودير_مودول_ريبر": "retworkx.namespace.RetworkxLoader.module_repr",
    "ريتوركس_ناميسباك_ريتوركس_لودير_يكسيك_مودول": "retworkx.namespace.RetworkxLoader.exec_module",
    "ريتوركس_ناميسباك_ريتوركس_يمبورت": "retworkx.namespace.RetworkxImport",
    "ريتوركس_ناميسباك_ريتوركس_يمبورت_جد_سبيك": "retworkx.namespace.RetworkxImport.find_spec",
}

RETWORKX_CONSTS = {
}

IMPORT_MODULES = ['retworkx', 'retworkx.namespace']
IMPORT_CHECK = r"(?<![\w.])(?:retworkx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RETWORKX_HELP = [
    "# retworkx - مكتبة retworkx للغة APL",
]

_RETWORKX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _retworkx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RETWORKX_CONSTS:
        return RETWORKX_CONSTS[word]
    if word in RETWORKX_FUNCS:
        return RETWORKX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RETWORKX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RETWORKX_TOKEN.sub(_retworkx_replace, text)
