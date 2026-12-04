"""مولّد تلقائياً — مكتبة prefixcommons لـ APL.

مكتبة prefixcommons للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prefixcommons، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PREFIXCOMMONS_FUNCS = {
    "بريفيكسكومونس_كوري_ترانسفورمير_ترانسفورمير": "prefixcommons.curie_transformer.Transformer",
    "بريفيكسكومونس_كوري_ترانسفورمير_ترانسفورمير_تر_يليمينت": "prefixcommons.curie_transformer.Transformer.tr_element",
    "بريفيكسكومونس_كوري_ترانسفورمير_كسف_ترانسفورمير": "prefixcommons.curie_transformer.CsvTransformer",
    "بريفيكسكومونس_كوري_ترانسفورمير_كسف_ترانسفورمير_ترانسفورم": "prefixcommons.curie_transformer.CsvTransformer.transform",
    "بريفيكسكومونس_كوري_وتيل_اقرأ_بيوكونتيكست": "prefixcommons.curie_util.read_biocontext",
    "بريفيكسكومونس_كوري_وتيل_اقرأ_ريموت_جسونلد_كونتيكست": "prefixcommons.curie_util.read_remote_jsonld_context",
    "بريفيكسكومونس_كوري_وتيل_اقرأ_لوكال_جسونلد_كونتيكست": "prefixcommons.curie_util.read_local_jsonld_context",
    "بريفيكسكومونس_كوري_وتيل_امبيجواوس_بريفيكس": "prefixcommons.curie_util.AmbiguousPrefix",
    "بريفيكسكومونس_كوري_وتيل_جلب_بريفيكسيس": "prefixcommons.curie_util.get_prefixes",
    "بريفيكسكومونس_كوري_وتيل_كوري_خطأ": "prefixcommons.curie_util.CurieError",
    "بريفيكسكومونس_كوري_وتيل_كونتراكت_وري": "prefixcommons.curie_util.contract_uri",
    "بريفيكسكومونس_كوري_وتيل_نو_بريفيكس": "prefixcommons.curie_util.NoPrefix",
    "بريفيكسكومونس_كوري_وتيل_نو_كونتراكتيون": "prefixcommons.curie_util.NoContraction",
    "بريفيكسكومونس_كوري_وتيل_نو_يكسبانسيون": "prefixcommons.curie_util.NoExpansion",
    "بريفيكسكومونس_كوري_وتيل_يكسباند_وري": "prefixcommons.curie_util.expand_uri",
    "بريفيكسكومونس_كوري_وتيل_يكستراكت_بريفيكسماب": "prefixcommons.curie_util.extract_prefixmap",
    "بريفيكسكومونس_كوري_وتيل_ينفاليد_سينتاكس": "prefixcommons.curie_util.InvalidSyntax",
}

PREFIXCOMMONS_CONSTS = {
}

IMPORT_MODULES = ['prefixcommons', 'prefixcommons.curie_transformer', 'prefixcommons.curie_util']
IMPORT_CHECK = r"(?<![\w.])(?:prefixcommons)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PREFIXCOMMONS_HELP = [
    "# prefixcommons - مكتبة prefixcommons للغة APL",
]

_PREFIXCOMMONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prefixcommons_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PREFIXCOMMONS_CONSTS:
        return PREFIXCOMMONS_CONSTS[word]
    if word in PREFIXCOMMONS_FUNCS:
        return PREFIXCOMMONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PREFIXCOMMONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PREFIXCOMMONS_TOKEN.sub(_prefixcommons_replace, text)
