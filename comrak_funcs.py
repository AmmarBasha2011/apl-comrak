"""مولّد تلقائياً — مكتبة comrak لـ APL.

مكتبة comrak للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية comrak، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COMRAK_FUNCS = {
    "كومراك_اليرت_ستيل": "comrak.AlertStyle",
    "كومراك_بارس_خيارات": "comrak.ParseOptions",
    "كومراك_ريندير_خيارات": "comrak.RenderOptions",
    "كومراك_قائمة_ستيل": "comrak.ListStyle",
    "كومراك_كومراك_ريندير_كومونمارك": "comrak.comrak.render_commonmark",
    "كومراك_كومراك_ريندير_ماركدون": "comrak.comrak.render_markdown",
    "كومراك_يكستينسيون_خيارات": "comrak.ExtensionOptions",
}

COMRAK_CONSTS = {
}

IMPORT_MODULES = ['comrak', 'comrak.comrak']
IMPORT_CHECK = r"(?<![\w.])(?:comrak)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COMRAK_HELP = [
    "# comrak - مكتبة comrak للغة APL",
]

_COMRAK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _comrak_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COMRAK_CONSTS:
        return COMRAK_CONSTS[word]
    if word in COMRAK_FUNCS:
        return COMRAK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COMRAK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COMRAK_TOKEN.sub(_comrak_replace, text)
