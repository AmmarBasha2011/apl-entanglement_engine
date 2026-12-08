"""مولّد تلقائياً — مكتبة entanglement_engine لـ APL.

مكتبة entanglement_engine للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية entanglement_engine، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ENTANGLEMENT_ENGINE_FUNCS = {
    "ينتانجليمينت_ينجين_سيمولات_بويلد_كريستال_ادجاسينسي": "entanglement_engine.simulate.build_crystal_adjacency",
    "ينتانجليمينت_ينجين_سيمولات_ترياد_فيرتيسيس": "entanglement_engine.simulate.triad_vertices",
    "ينتانجليمينت_ينجين_سيمولات_تيست_فاولت_توليرانك": "entanglement_engine.simulate.test_fault_tolerance",
    "ينتانجليمينت_ينجين_سيمولات_فيبوناكسي_سفير": "entanglement_engine.simulate.fibonacci_sphere",
    "ينتانجليمينت_ينجين_سيمولات_يكوساهيدرون_فيرتيسيس": "entanglement_engine.simulate.icosahedron_vertices",
    "ينتانجليمينت_ينجين_كلي_مين": "entanglement_engine.cli.main",
    "ينتانجليمينت_ينجين_كور_T": "entanglement_engine.core.T",
    "ينتانجليمينت_ينجين_كور_رهيثم_تسلسل": "entanglement_engine.core.rhythm_sequence",
    "ينتانجليمينت_ينجين_كور_كريستال_فيرتيسيس": "entanglement_engine.core.crystal_vertices",
    "ينتانجليمينت_ينجين_كور_وبتيمال_K": "entanglement_engine.core.optimal_K",
    "ينتانجليمينت_ينجين_كور_وبتيمال_امبليتود": "entanglement_engine.core.optimal_amplitude",
    "ينتانجليمينت_ينجين_كور_ينتانجليمينت_بارامس": "entanglement_engine.core.entanglement_params",
}

ENTANGLEMENT_ENGINE_CONSTS = {
}

IMPORT_MODULES = ['entanglement_engine', 'entanglement_engine.cli', 'entanglement_engine.core', 'entanglement_engine.simulate']
IMPORT_CHECK = r"(?<![\w.])(?:entanglement_engine)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ENTANGLEMENT_ENGINE_HELP = [
    "# entanglement_engine - مكتبة entanglement_engine للغة APL",
]

_ENTANGLEMENT_ENGINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _entanglement_engine_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ENTANGLEMENT_ENGINE_CONSTS:
        return ENTANGLEMENT_ENGINE_CONSTS[word]
    if word in ENTANGLEMENT_ENGINE_FUNCS:
        return ENTANGLEMENT_ENGINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ENTANGLEMENT_ENGINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ENTANGLEMENT_ENGINE_TOKEN.sub(_entanglement_engine_replace, text)
