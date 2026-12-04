"""مولّد تلقائياً — مكتبة stackprinter لـ APL.

مكتبة stackprinter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stackprinter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STACKPRINTER_FUNCS = {
    "ستاكبرينتير_احذف_يكسيبثوك": "stackprinter.remove_excepthook",
    "ستاكبرينتير_بريتيبرينتينج_ترونكات": "stackprinter.prettyprinting.truncate",
    "ستاكبرينتير_بريتيبرينتينج_ساف_ريبر": "stackprinter.prettyprinting.safe_repr",
    "ستاكبرينتير_بريتيبرينتينج_ساف_ريبر_ور_نص": "stackprinter.prettyprinting.safe_repr_or_str",
    "ستاكبرينتير_بريتيبرينتينج_ساف_نص": "stackprinter.prettyprinting.safe_str",
    "ستاكبرينتير_بريتيبرينتينج_فورمات_اري": "stackprinter.prettyprinting.format_array",
    "ستاكبرينتير_بريتيبرينتينج_فورمات_قاموس": "stackprinter.prettyprinting.format_dict",
    "ستاكبرينتير_بريتيبرينتينج_فورمات_قيمة": "stackprinter.prettyprinting.format_value",
    "ستاكبرينتير_بريتيبرينتينج_فورمات_يتيرابل": "stackprinter.prettyprinting.format_iterable",
    "ستاكبرينتير_بريتيبرينتينج_وراب_أسطر": "stackprinter.prettyprinting.wrap_lines",
    "ستاكبرينتير_تراسينج_أضف_يندينت": "stackprinter.tracing.add_indent",
    "ستاكبرينتير_تراسينج_تراك": "stackprinter.tracing.trace",
    "ستاكبرينتير_تراسينج_تراك_برينتير": "stackprinter.tracing.TracePrinter",
    "ستاكبرينتير_تراسينج_تراك_برينتير_تراك": "stackprinter.tracing.TracePrinter.trace",
    "ستاكبرينتير_تراسينج_تراك_برينتير_ديسابل": "stackprinter.tracing.TracePrinter.disable",
    "ستاكبرينتير_تراسينج_تراك_برينتير_شو": "stackprinter.tracing.TracePrinter.show",
    "ستاكبرينتير_تراسينج_تراك_برينتير_ينابل": "stackprinter.tracing.TracePrinter.enable",
    "ستاكبرينتير_تراسينج_عدد_ستاك": "stackprinter.tracing.count_stack",
    "ستاكبرينتير_ساورك_ينسبيكتيون_اربط_بروكين_أسطر": "stackprinter.source_inspection.join_broken_lines",
    "ستاكبرينتير_ساورك_ينسبيكتيون_انوتات": "stackprinter.source_inspection.annotate",
    "ستاكبرينتير_شو": "stackprinter.show",
    "ستاكبرينتير_شو_كورينت_استثناء": "stackprinter.show_current_exception",
    "ستاكبرينتير_شو_كورينت_ستاك": "stackprinter.show_current_stack",
    "ستاكبرينتير_ضبط_يكسيبثوك": "stackprinter.set_excepthook",
    "ستاكبرينتير_فرام_فورماتينج_فرام_فورماتير": "stackprinter.frame_formatting.FrameFormatter",
    "ستاكبرينتير_فرام_فورماتينج_فرام_فورماتير_سيليكت_سكوب": "stackprinter.frame_formatting.FrameFormatter.select_scope",
    "ستاكبرينتير_فرام_فورماتينج_كولورفول_فرام_فورماتير": "stackprinter.frame_formatting.ColorfulFrameFormatter",
    "ستاكبرينتير_فرام_فورماتينج_كولورفول_فرام_فورماتير_تبل": "stackprinter.frame_formatting.ColorfulFrameFormatter.tpl",
    "ستاكبرينتير_فورمات": "stackprinter.format",
    "ستاكبرينتير_فورمات_ثريد": "stackprinter.format_thread",
    "ستاكبرينتير_فورمات_كورينت_استثناء": "stackprinter.format_current_exception",
    "ستاكبرينتير_فورمات_كورينت_ستاك": "stackprinter.format_current_stack",
    "ستاكبرينتير_فورماتينج_جلب_فورماتير": "stackprinter.formatting.get_formatter",
    "ستاكبرينتير_فورماتينج_فورمات_استثناء_ميساج": "stackprinter.formatting.format_exception_message",
    "ستاكبرينتير_فورماتينج_فورمات_ستاك": "stackprinter.formatting.format_stack",
    "ستاكبرينتير_فورماتينج_فورمات_ستاك_فروم_فرام": "stackprinter.formatting.format_stack_from_frame",
    "ستاكبرينتير_فورماتينج_فورمات_سوماري": "stackprinter.formatting.format_summary",
    "ستاكبرينتير_فورماتينج_فورمات_يكسك_معلومات": "stackprinter.formatting.format_exc_info",
    "ستاكبرينتير_كولورستشيميس_داركبج": "stackprinter.colorschemes.darkbg",
    "ستاكبرينتير_كولورستشيميس_داركبج_2": "stackprinter.colorschemes.darkbg2",
    "ستاكبرينتير_كولورستشيميس_داركبج_2_جلب_عشوائي": "stackprinter.colorschemes.darkbg2.get_random",
    "ستاكبرينتير_كولورستشيميس_داركبج_3": "stackprinter.colorschemes.darkbg3",
    "ستاكبرينتير_كولورستشيميس_داركبج_3_جلب_عشوائي": "stackprinter.colorschemes.darkbg3.get_random",
    "ستاكبرينتير_كولورستشيميس_داركبج_جلب_عشوائي": "stackprinter.colorschemes.darkbg.get_random",
    "ستاكبرينتير_كولورستشيميس_كولور_ستشيم": "stackprinter.colorschemes.ColorScheme",
    "ستاكبرينتير_كولورستشيميس_كولور_ستشيم_جلب_عشوائي": "stackprinter.colorschemes.ColorScheme.get_random",
    "ستاكبرينتير_كولورستشيميس_ليغتبج": "stackprinter.colorschemes.lightbg",
    "ستاكبرينتير_كولورستشيميس_ليغتبج_2": "stackprinter.colorschemes.lightbg2",
    "ستاكبرينتير_كولورستشيميس_ليغتبج_2_جلب_عشوائي": "stackprinter.colorschemes.lightbg2.get_random",
    "ستاكبرينتير_كولورستشيميس_ليغتبج_3": "stackprinter.colorschemes.lightbg3",
    "ستاكبرينتير_كولورستشيميس_ليغتبج_3_جلب_عشوائي": "stackprinter.colorschemes.lightbg3.get_random",
    "ستاكبرينتير_كولورستشيميس_ليغتبج_جلب_عشوائي": "stackprinter.colorschemes.lightbg.get_random",
    "ستاكبرينتير_وتيلس_تريم_ساورك": "stackprinter.utils.trim_source",
    "ستاكبرينتير_وتيلس_جلب_انسي_تبل": "stackprinter.utils.get_ansi_tpl",
    "ستاكبرينتير_وتيلس_طابق": "stackprinter.utils.match",
    "ستاكبرينتير_وتيلس_ينسبيكت_كالابل": "stackprinter.utils.inspect_callable",
    "ستاكبرينتير_يكستراكتيون_جلب_ساورك": "stackprinter.extraction.get_source",
    "ستاكبرينتير_يكستراكتيون_جلب_فارس": "stackprinter.extraction.get_vars",
    "ستاكبرينتير_يكستراكتيون_جلب_معلومات": "stackprinter.extraction.get_info",
    "ستاكبرينتير_يكستراكتيون_سينسوريد_فاريابل": "stackprinter.extraction.CensoredVariable",
    "ستاكبرينتير_يكستراكتيون_فرام_معلومات": "stackprinter.extraction.FrameInfo",
    "ستاكبرينتير_يكستراكتيون_لوكوب": "stackprinter.extraction.lookup",
    "ستاكبرينتير_يكستراكتيون_ونريسولفيد_اتريبوت": "stackprinter.extraction.UnresolvedAttribute",
}

STACKPRINTER_CONSTS = {
    "ستاكبرينتير_بريتيبرينتينج_ماكسلين_DICT_KEY_REPR": "stackprinter.prettyprinting.MAXLEN_DICT_KEY_REPR",
    "ستاكبرينتير_ساورك_ينسبيكتيون_CALL": "stackprinter.source_inspection.CALL",
    "ستاكبرينتير_ساورك_ينسبيكتيون_OP": "stackprinter.source_inspection.OP",
    "ستاكبرينتير_ساورك_ينسبيكتيون_RAW": "stackprinter.source_inspection.RAW",
    "ستاكبرينتير_ساورك_ينسبيكتيون_VAR": "stackprinter.source_inspection.VAR",
    "ستاكبرينتير_ساورك_ينسبيكتيون_كومينت": "stackprinter.source_inspection.COMMENT",
    "ستاكبرينتير_ساورك_ينسبيكتيون_كيورد": "stackprinter.source_inspection.KEYWORD",
}

IMPORT_MODULES = ['stackprinter', 'stackprinter.colorschemes', 'stackprinter.extraction', 'stackprinter.formatting', 'stackprinter.frame_formatting', 'stackprinter.prettyprinting', 'stackprinter.source_inspection', 'stackprinter.tracing', 'stackprinter.utils']
IMPORT_CHECK = r"(?<![\w.])(?:stackprinter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STACKPRINTER_HELP = [
    "# stackprinter - مكتبة stackprinter للغة APL",
]

_STACKPRINTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _stackprinter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STACKPRINTER_CONSTS:
        return STACKPRINTER_CONSTS[word]
    if word in STACKPRINTER_FUNCS:
        return STACKPRINTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STACKPRINTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STACKPRINTER_TOKEN.sub(_stackprinter_replace, text)
