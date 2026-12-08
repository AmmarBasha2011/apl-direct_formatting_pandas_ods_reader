"""مولّد تلقائياً — مكتبة direct_formatting_pandas_ods_reader لـ APL.

مكتبة direct_formatting_pandas_ods_reader للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية direct_formatting_pandas_ods_reader، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DIRECT_FORMATTING_PANDAS_ODS_READER_FUNCS = {
    "ديريكت_فورماتينج_بانداس_ودس_ريدير_كسمل_وتيلس_إلى_فورماتيد_نص": "direct_formatting_pandas_ods_reader.xml_utils.to_formatted_text",
    "ديريكت_فورماتينج_بانداس_ودس_ريدير_كسمل_وتيلس_بويلد_ستيل_طبّق": "direct_formatting_pandas_ods_reader.xml_utils.build_style_map",
    "ديريكت_فورماتينج_بانداس_ودس_ريدير_كسمل_وتيلس_يكستراكت_سيلس_ويث_فورماتينج": "direct_formatting_pandas_ods_reader.xml_utils.extract_cells_with_formatting",
    "ديريكت_فورماتينج_بانداس_ودس_ريدير_كسمل_وتيلس_يكستراكت_ودس_كسمل": "direct_formatting_pandas_ods_reader.xml_utils.extract_ods_xml",
    "ديريكت_فورماتينج_بانداس_ودس_ريدير_ودس_ريدير_اقرأ_ودس": "direct_formatting_pandas_ods_reader.ods_reader.read_ods",
}

DIRECT_FORMATTING_PANDAS_ODS_READER_CONSTS = {
}

IMPORT_MODULES = ['direct_formatting_pandas_ods_reader', 'direct_formatting_pandas_ods_reader.ods_reader', 'direct_formatting_pandas_ods_reader.xml_utils']
IMPORT_CHECK = r"(?<![\w.])(?:direct_formatting_pandas_ods_reader)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DIRECT_FORMATTING_PANDAS_ODS_READER_HELP = [
    "# direct_formatting_pandas_ods_reader - مكتبة direct_formatting_pandas_ods_reader للغة APL",
]

_DIRECT_FORMATTING_PANDAS_ODS_READER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _direct_formatting_pandas_ods_reader_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DIRECT_FORMATTING_PANDAS_ODS_READER_CONSTS:
        return DIRECT_FORMATTING_PANDAS_ODS_READER_CONSTS[word]
    if word in DIRECT_FORMATTING_PANDAS_ODS_READER_FUNCS:
        return DIRECT_FORMATTING_PANDAS_ODS_READER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DIRECT_FORMATTING_PANDAS_ODS_READER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DIRECT_FORMATTING_PANDAS_ODS_READER_TOKEN.sub(_direct_formatting_pandas_ods_reader_replace, text)
