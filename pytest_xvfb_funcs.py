"""مولّد تلقائياً — مكتبة pytest_xvfb لـ APL.

مكتبة pytest_xvfb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_xvfb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_XVFB_FUNCS = {
    "بيتيست_كسفب_بيتيست_ادهوكس": "pytest_xvfb.pytest_addhooks",
    "بيتيست_كسفب_بيتيست_ادوبتيون": "pytest_xvfb.pytest_addoption",
    "بيتيست_كسفب_بيتيست_كوليكتيون_موديفيتيمس": "pytest_xvfb.pytest_collection_modifyitems",
    "بيتيست_كسفب_بيتيست_كونفيجور": "pytest_xvfb.pytest_configure",
    "بيتيست_كسفب_شوتدون_كسفب": "pytest_xvfb.shutdown_xvfb",
    "بيتيست_كسفب_كسفب": "pytest_xvfb.Xvfb",
    "بيتيست_كسفب_كسفب_2": "pytest_xvfb.xvfb",
    "بيتيست_كسفب_كسفب_إيقاف": "pytest_xvfb.Xvfb.stop",
    "بيتيست_كسفب_كسفب_بدء": "pytest_xvfb.Xvfb.start",
    "بيتيست_كسفب_كسفب_يكسيتيد_خطأ": "pytest_xvfb.XvfbExitedError",
    "بيتيست_كسفب_هل_كسديست_ماستير": "pytest_xvfb.is_xdist_master",
    "بيتيست_كسفب_هوكسبيك": "pytest_xvfb.Hookspec",
    "بيتيست_كسفب_هوكسبيك_بيتيست_كسفب_ديسابل": "pytest_xvfb.Hookspec.pytest_xvfb_disable",
    "بيتيست_كسفب_يملك_يكسيكوتابل": "pytest_xvfb.has_executable",
}

PYTEST_XVFB_CONSTS = {
}

IMPORT_MODULES = ['pytest_xvfb']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_xvfb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_XVFB_HELP = [
    "# pytest_xvfb - مكتبة pytest_xvfb للغة APL",
]

_PYTEST_XVFB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_xvfb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_XVFB_CONSTS:
        return PYTEST_XVFB_CONSTS[word]
    if word in PYTEST_XVFB_FUNCS:
        return PYTEST_XVFB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_XVFB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_XVFB_TOKEN.sub(_pytest_xvfb_replace, text)
