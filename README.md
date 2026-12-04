# مكتبة stackprinter للغة APL

مكتبة stackprinter للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `stackprinter`.

## التثبيت

```
عمار مكتبة تحميل stackprinter
```

أو من داخل مشروعك:

```apl
استورد stackprinter
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `stackprinter`، فلازم تكون متسطبة:

```
pip install stackprinter
```

## الكلمات اللي بتضيفها

**70 عنصراً عربياً** (الدوال: 63، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ستاكبرينتير_احذف_يكسيبثوك` | `stackprinter.remove_excepthook` | دالة |
| `ستاكبرينتير_بريتيبرينتينج_ترونكات` | `stackprinter.prettyprinting.truncate` | دالة |
| `ستاكبرينتير_بريتيبرينتينج_ساف_ريبر` | `stackprinter.prettyprinting.safe_repr` | دالة |
| `ستاكبرينتير_بريتيبرينتينج_ساف_ريبر_ور_نص` | `stackprinter.prettyprinting.safe_repr_or_str` | دالة |
| `ستاكبرينتير_بريتيبرينتينج_ساف_نص` | `stackprinter.prettyprinting.safe_str` | دالة |
| `ستاكبرينتير_بريتيبرينتينج_فورمات_اري` | `stackprinter.prettyprinting.format_array` | دالة |
| `ستاكبرينتير_بريتيبرينتينج_فورمات_قاموس` | `stackprinter.prettyprinting.format_dict` | دالة |
| `ستاكبرينتير_بريتيبرينتينج_فورمات_قيمة` | `stackprinter.prettyprinting.format_value` | دالة |
| `ستاكبرينتير_بريتيبرينتينج_فورمات_يتيرابل` | `stackprinter.prettyprinting.format_iterable` | دالة |
| `ستاكبرينتير_بريتيبرينتينج_وراب_أسطر` | `stackprinter.prettyprinting.wrap_lines` | دالة |
| `ستاكبرينتير_تراسينج_أضف_يندينت` | `stackprinter.tracing.add_indent` | دالة |
| `ستاكبرينتير_تراسينج_تراك` | `stackprinter.tracing.trace` | دالة |
| `ستاكبرينتير_تراسينج_تراك_برينتير` | `stackprinter.tracing.TracePrinter` | دالة |
| `ستاكبرينتير_تراسينج_تراك_برينتير_تراك` | `stackprinter.tracing.TracePrinter.trace` | دالة |
| `ستاكبرينتير_تراسينج_تراك_برينتير_ديسابل` | `stackprinter.tracing.TracePrinter.disable` | دالة |
| `ستاكبرينتير_تراسينج_تراك_برينتير_شو` | `stackprinter.tracing.TracePrinter.show` | دالة |
| `ستاكبرينتير_تراسينج_تراك_برينتير_ينابل` | `stackprinter.tracing.TracePrinter.enable` | دالة |
| `ستاكبرينتير_تراسينج_عدد_ستاك` | `stackprinter.tracing.count_stack` | دالة |
| `ستاكبرينتير_ساورك_ينسبيكتيون_اربط_بروكين_أسطر` | `stackprinter.source_inspection.join_broken_lines` | دالة |
| `ستاكبرينتير_ساورك_ينسبيكتيون_انوتات` | `stackprinter.source_inspection.annotate` | دالة |
| `ستاكبرينتير_شو` | `stackprinter.show` | دالة |
| `ستاكبرينتير_شو_كورينت_استثناء` | `stackprinter.show_current_exception` | دالة |
| `ستاكبرينتير_شو_كورينت_ستاك` | `stackprinter.show_current_stack` | دالة |
| `ستاكبرينتير_ضبط_يكسيبثوك` | `stackprinter.set_excepthook` | دالة |
| `ستاكبرينتير_فرام_فورماتينج_فرام_فورماتير` | `stackprinter.frame_formatting.FrameFormatter` | دالة |
| `ستاكبرينتير_فرام_فورماتينج_فرام_فورماتير_سيليكت_سكوب` | `stackprinter.frame_formatting.FrameFormatter.select_scope` | دالة |
| `ستاكبرينتير_فرام_فورماتينج_كولورفول_فرام_فورماتير` | `stackprinter.frame_formatting.ColorfulFrameFormatter` | دالة |
| `ستاكبرينتير_فرام_فورماتينج_كولورفول_فرام_فورماتير_تبل` | `stackprinter.frame_formatting.ColorfulFrameFormatter.tpl` | دالة |
| `ستاكبرينتير_فورمات` | `stackprinter.format` | دالة |
| `ستاكبرينتير_فورمات_ثريد` | `stackprinter.format_thread` | دالة |
| `ستاكبرينتير_فورمات_كورينت_استثناء` | `stackprinter.format_current_exception` | دالة |
| `ستاكبرينتير_فورمات_كورينت_ستاك` | `stackprinter.format_current_stack` | دالة |
| `ستاكبرينتير_فورماتينج_جلب_فورماتير` | `stackprinter.formatting.get_formatter` | دالة |
| `ستاكبرينتير_فورماتينج_فورمات_استثناء_ميساج` | `stackprinter.formatting.format_exception_message` | دالة |
| `ستاكبرينتير_فورماتينج_فورمات_ستاك` | `stackprinter.formatting.format_stack` | دالة |
| `ستاكبرينتير_فورماتينج_فورمات_ستاك_فروم_فرام` | `stackprinter.formatting.format_stack_from_frame` | دالة |
| `ستاكبرينتير_فورماتينج_فورمات_سوماري` | `stackprinter.formatting.format_summary` | دالة |
| `ستاكبرينتير_فورماتينج_فورمات_يكسك_معلومات` | `stackprinter.formatting.format_exc_info` | دالة |
| `ستاكبرينتير_كولورستشيميس_داركبج` | `stackprinter.colorschemes.darkbg` | دالة |
| `ستاكبرينتير_كولورستشيميس_داركبج_2` | `stackprinter.colorschemes.darkbg2` | دالة |
| `ستاكبرينتير_كولورستشيميس_داركبج_2_جلب_عشوائي` | `stackprinter.colorschemes.darkbg2.get_random` | دالة |
| `ستاكبرينتير_كولورستشيميس_داركبج_3` | `stackprinter.colorschemes.darkbg3` | دالة |
| `ستاكبرينتير_كولورستشيميس_داركبج_3_جلب_عشوائي` | `stackprinter.colorschemes.darkbg3.get_random` | دالة |
| `ستاكبرينتير_كولورستشيميس_داركبج_جلب_عشوائي` | `stackprinter.colorschemes.darkbg.get_random` | دالة |
| `ستاكبرينتير_كولورستشيميس_كولور_ستشيم` | `stackprinter.colorschemes.ColorScheme` | دالة |
| `ستاكبرينتير_كولورستشيميس_كولور_ستشيم_جلب_عشوائي` | `stackprinter.colorschemes.ColorScheme.get_random` | دالة |
| `ستاكبرينتير_كولورستشيميس_ليغتبج` | `stackprinter.colorschemes.lightbg` | دالة |
| `ستاكبرينتير_كولورستشيميس_ليغتبج_2` | `stackprinter.colorschemes.lightbg2` | دالة |
| `ستاكبرينتير_كولورستشيميس_ليغتبج_2_جلب_عشوائي` | `stackprinter.colorschemes.lightbg2.get_random` | دالة |
| `ستاكبرينتير_كولورستشيميس_ليغتبج_3` | `stackprinter.colorschemes.lightbg3` | دالة |
| `ستاكبرينتير_كولورستشيميس_ليغتبج_3_جلب_عشوائي` | `stackprinter.colorschemes.lightbg3.get_random` | دالة |
| `ستاكبرينتير_كولورستشيميس_ليغتبج_جلب_عشوائي` | `stackprinter.colorschemes.lightbg.get_random` | دالة |
| `ستاكبرينتير_وتيلس_تريم_ساورك` | `stackprinter.utils.trim_source` | دالة |
| `ستاكبرينتير_وتيلس_جلب_انسي_تبل` | `stackprinter.utils.get_ansi_tpl` | دالة |
| `ستاكبرينتير_وتيلس_طابق` | `stackprinter.utils.match` | دالة |
| `ستاكبرينتير_وتيلس_ينسبيكت_كالابل` | `stackprinter.utils.inspect_callable` | دالة |
| `ستاكبرينتير_يكستراكتيون_جلب_ساورك` | `stackprinter.extraction.get_source` | دالة |
| `ستاكبرينتير_يكستراكتيون_جلب_فارس` | `stackprinter.extraction.get_vars` | دالة |
| `ستاكبرينتير_يكستراكتيون_جلب_معلومات` | `stackprinter.extraction.get_info` | دالة |
| `ستاكبرينتير_يكستراكتيون_سينسوريد_فاريابل` | `stackprinter.extraction.CensoredVariable` | دالة |
| `ستاكبرينتير_يكستراكتيون_فرام_معلومات` | `stackprinter.extraction.FrameInfo` | دالة |
| `ستاكبرينتير_يكستراكتيون_لوكوب` | `stackprinter.extraction.lookup` | دالة |
| `ستاكبرينتير_يكستراكتيون_ونريسولفيد_اتريبوت` | `stackprinter.extraction.UnresolvedAttribute` | دالة |
| `ستاكبرينتير_بريتيبرينتينج_ماكسلين_DICT_KEY_REPR` | `stackprinter.prettyprinting.MAXLEN_DICT_KEY_REPR` | ثابت |
| `ستاكبرينتير_ساورك_ينسبيكتيون_CALL` | `stackprinter.source_inspection.CALL` | ثابت |
| `ستاكبرينتير_ساورك_ينسبيكتيون_OP` | `stackprinter.source_inspection.OP` | ثابت |
| `ستاكبرينتير_ساورك_ينسبيكتيون_RAW` | `stackprinter.source_inspection.RAW` | ثابت |
| `ستاكبرينتير_ساورك_ينسبيكتيون_VAR` | `stackprinter.source_inspection.VAR` | ثابت |
| `ستاكبرينتير_ساورك_ينسبيكتيون_كومينت` | `stackprinter.source_inspection.COMMENT` | ثابت |
| `ستاكبرينتير_ساورك_ينسبيكتيون_كيورد` | `stackprinter.source_inspection.KEYWORD` | ثابت |
