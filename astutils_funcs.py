"""مولّد تلقائياً — مكتبة astutils لـ APL.

مكتبة astutils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية astutils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASTUTILS_FUNCS = {
    "استوتيلس_است_تيرمينال": "astutils.ast.Terminal",
    "استوتيلس_است_تيرمينال_سطّح": "astutils.ast.Terminal.flatten",
    "استوتيلس_است_وبيراتور": "astutils.ast.Operator",
    "استوتيلس_است_وبيراتور_سطّح": "astutils.ast.Operator.flatten",
    "استوتيلس_بلي_بارسير": "astutils.ply.Parser",
    "استوتيلس_بلي_بارسير_ب_خطأ": "astutils.ply.Parser.p_error",
    "استوتيلس_بلي_بارسير_بارس": "astutils.ply.Parser.parse",
    "استوتيلس_بلي_بارسير_بويلد": "astutils.ply.Parser.build",
    "استوتيلس_بلي_ريوريت_تابليس": "astutils.ply.rewrite_tables",
    "استوتيلس_بلي_ليكسير": "astutils.ply.Lexer",
    "استوتيلس_بلي_ليكسير_بويلد": "astutils.ply.Lexer.build",
    "استوتيلس_بلي_ليكسير_ت_خطأ": "astutils.ply.Lexer.t_error",
}

ASTUTILS_CONSTS = {
}

IMPORT_MODULES = ['astutils', 'astutils.ast', 'astutils.ply']
IMPORT_CHECK = r"(?<![\w.])(?:astutils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASTUTILS_HELP = [
    "# astutils - مكتبة astutils للغة APL",
]

_ASTUTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _astutils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASTUTILS_CONSTS:
        return ASTUTILS_CONSTS[word]
    if word in ASTUTILS_FUNCS:
        return ASTUTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASTUTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASTUTILS_TOKEN.sub(_astutils_replace, text)
