"""مولّد تلقائياً — مكتبة typing_inspection لـ APL.

مكتبة typing_inspection للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية typing_inspection، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TYPING_INSPECTION_FUNCS = {
    "تيبينج_ينسبيكتيون_تيبينج_وبجيكتس_هل_ديبريكاتيد": "typing_inspection.typing_objects.is_deprecated",
    "تيبينج_ينسبيكتيون_تيبينج_وبجيكتس_هل_ناميدتوبل": "typing_inspection.typing_objects.is_namedtuple",
    "تيبينج_ينسبيكتيون_ينتروسبيكتيون_انوتاتيون_ساورك": "typing_inspection.introspection.AnnotationSource",
    "تيبينج_ينسبيكتيون_ينتروسبيكتيون_جلب_ليتيرال_قيم": "typing_inspection.introspection.get_literal_values",
    "تيبينج_ينسبيكتيون_ينتروسبيكتيون_فوربيدين_كواليفير": "typing_inspection.introspection.ForbiddenQualifier",
    "تيبينج_ينسبيكتيون_ينتروسبيكتيون_هل_اتحاد_وريجين": "typing_inspection.introspection.is_union_origin",
    "تيبينج_ينسبيكتيون_ينتروسبيكتيون_ينسبيكت_انوتاتيون": "typing_inspection.introspection.inspect_annotation",
    "تيبينج_ينسبيكتيون_ينتروسبيكتيون_ينسبيكتيد_انوتاتيون": "typing_inspection.introspection.InspectedAnnotation",
}

TYPING_INSPECTION_CONSTS = {
    "تيبينج_ينسبيكتيون_ينتروسبيكتيون_انوتاتيون_ساورك_ANY": "typing_inspection.introspection.AnnotationSource.ANY",
    "تيبينج_ينسبيكتيون_ينتروسبيكتيون_انوتاتيون_ساورك_BARE": "typing_inspection.introspection.AnnotationSource.BARE",
    "تيبينج_ينسبيكتيون_ينتروسبيكتيون_انوتاتيون_ساورك_CLASS": "typing_inspection.introspection.AnnotationSource.CLASS",
    "تيبينج_ينسبيكتيون_ينتروسبيكتيون_انوتاتيون_ساورك_NAMED_TUPLE": "typing_inspection.introspection.AnnotationSource.NAMED_TUPLE",
    "تيبينج_ينسبيكتيون_ينتروسبيكتيون_انوتاتيون_ساورك_TYPED_DICT": "typing_inspection.introspection.AnnotationSource.TYPED_DICT",
    "تيبينج_ينسبيكتيون_ينتروسبيكتيون_انوتاتيون_ساورك_اسيجنمينت_OR_فاريابل": "typing_inspection.introspection.AnnotationSource.ASSIGNMENT_OR_VARIABLE",
    "تيبينج_ينسبيكتيون_ينتروسبيكتيون_انوتاتيون_ساورك_داتاكلاس": "typing_inspection.introspection.AnnotationSource.DATACLASS",
    "تيبينج_ينسبيكتيون_ينتروسبيكتيون_انوتاتيون_ساورك_فونكتيون": "typing_inspection.introspection.AnnotationSource.FUNCTION",
}

IMPORT_MODULES = ['typing_inspection', 'typing_inspection.introspection', 'typing_inspection.typing_objects']
IMPORT_CHECK = r"(?<![\w.])(?:typing_inspection)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TYPING_INSPECTION_HELP = [
    "# typing_inspection - مكتبة typing_inspection للغة APL",
]

_TYPING_INSPECTION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _typing_inspection_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TYPING_INSPECTION_CONSTS:
        return TYPING_INSPECTION_CONSTS[word]
    if word in TYPING_INSPECTION_FUNCS:
        return TYPING_INSPECTION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TYPING_INSPECTION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TYPING_INSPECTION_TOKEN.sub(_typing_inspection_replace, text)
