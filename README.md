# مكتبة pylatexenc للغة APL

ترميز LaTeX. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pylatexenc`.

## التثبيت

```
عمار مكتبة تحميل pylatexenc
```

أو من داخل مشروعك:

```apl
استورد pylatexenc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pylatexenc`، فلازم تكون متسطبة:

```
pip install pylatexenc
```

## الكلمات اللي بتضيفها

**110 عنصراً عربياً** (الدوال: 107، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باي_لاتكس_إنك_لاتيكس_2_نص_بلاسيهولدير_نود_فورماتير` | `pylatexenc.latex2text.placeholder_node_formatter` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_جلب_افتراضي_لاتيكس_كونتيكست_دب` | `pylatexenc.latex2text.get_default_latex_context_db` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_سبيسيالس_نص_سبيك` | `pylatexenc.latex2text.SpecialsTextSpec` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_فمت_بلاسيهولدير_نود` | `pylatexenc.latex2text.fmt_placeholder_node` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_فمت_ماتريكس_ينفيرونمينت_نود` | `pylatexenc.latex2text.fmt_matrix_environment_node` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_فمت_ماث_نص_ستيل` | `pylatexenc.latex2text.fmt_math_text_style` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_فمت_يكواتيون_ينفيرونمينت` | `pylatexenc.latex2text.fmt_equation_environment` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_فمت_ينبوت_ماكرو` | `pylatexenc.latex2text.fmt_input_macro` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_2_نص` | `pylatexenc.latex2text.latex2text` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص` | `pylatexenc.latex2text.LatexNodes2Text` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_ابلي_سيمبليفي_ريبل` | `pylatexenc.latex2text.LatexNodes2Text.apply_simplify_repl` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_ابلي_نص_ريبلاسيمينتس` | `pylatexenc.latex2text.LatexNodes2Text.apply_text_replacements` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_اقرأ_ينبوت_ملف` | `pylatexenc.latex2text.LatexNodes2Text.read_input_file` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_تشارس_نود_إلى_نص` | `pylatexenc.latex2text.LatexNodes2Text.chars_node_to_text` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_جمّع_نود_إلى_نص` | `pylatexenc.latex2text.LatexNodes2Text.group_node_to_text` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_دو_فيل_نص` | `pylatexenc.latex2text.LatexNodes2Text.do_fill_text` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_سبيسيالس_نود_إلى_نص` | `pylatexenc.latex2text.LatexNodes2Text.specials_node_to_text` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_ضبط_تيكس_ينبوت_ديريكتوري` | `pylatexenc.latex2text.LatexNodes2Text.set_tex_input_directory` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_كومينت_نود_إلى_نص` | `pylatexenc.latex2text.LatexNodes2Text.comment_node_to_text` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_لاتيكس_إلى_نص` | `pylatexenc.latex2text.LatexNodes2Text.latex_to_text` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_ماث_نود_إلى_نص` | `pylatexenc.latex2text.LatexNodes2Text.math_node_to_text` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_ماكرو_نود_إلى_نص` | `pylatexenc.latex2text.LatexNodes2Text.macro_node_to_text` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_نود_إلى_نص` | `pylatexenc.latex2text.LatexNodes2Text.node_to_text` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_نود_ارج_إلى_نص` | `pylatexenc.latex2text.LatexNodes2Text.node_arg_to_text` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_نوديليست_إلى_نص` | `pylatexenc.latex2text.LatexNodes2Text.nodelist_to_text` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_ينفيرونمينت_نود_إلى_نص` | `pylatexenc.latex2text.LatexNodes2Text.environment_node_to_text` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكسنوديس_2_نص` | `pylatexenc.latex2text.latexnodes2text` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_ماكرو_ديف` | `pylatexenc.latex2text.MacroDef` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_ماكرو_نص_سبيك` | `pylatexenc.latex2text.MacroTextSpec` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_ونيكود` | `pylatexenc.latex2text.unicode` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_ينف_ديف` | `pylatexenc.latex2text.EnvDef` | دالة |
| `باي_لاتكس_إنك_لاتيكس_2_نص_ينفيرونمينت_نص_سبيك` | `pylatexenc.latex2text.EnvironmentTextSpec` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_بارسينج_حالة` | `pylatexenc.latexwalker.ParsingState` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_بارسينج_حالة_جلب_فيلدس` | `pylatexenc.latexwalker.ParsingState.get_fields` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_بارسينج_حالة_سوب_كونتيكست` | `pylatexenc.latexwalker.ParsingState.sub_context` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_بوت_ين_براسيس` | `pylatexenc.latexwalker.put_in_braces` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_جلب_افتراضي_لاتيكس_كونتيكست_دب` | `pylatexenc.latexwalker.get_default_latex_context_db` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_جلب_توكين` | `pylatexenc.latexwalker.get_token` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_جلب_لاتيكس_براسيد_جمّع` | `pylatexenc.latexwalker.get_latex_braced_group` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_جلب_لاتيكس_ميب_وبتيونال_ارج` | `pylatexenc.latexwalker.get_latex_maybe_optional_arg` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_جلب_لاتيكس_نوديس` | `pylatexenc.latexwalker.get_latex_nodes` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_جلب_لاتيكس_يكسبريسيون` | `pylatexenc.latexwalker.get_latex_expression` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_جلب_لاتيكس_ينفيرونمينت` | `pylatexenc.latexwalker.get_latex_environment` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_ديسب_نود` | `pylatexenc.latexwalker.disp_node` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_تشارس_نود` | `pylatexenc.latexwalker.LatexCharsNode` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_تشارس_نود_نود_نوع` | `pylatexenc.latexwalker.LatexCharsNode.nodeType` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_توكين` | `pylatexenc.latexwalker.LatexToken` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_جمّع_نود` | `pylatexenc.latexwalker.LatexGroupNode` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_جمّع_نود_نود_نوع` | `pylatexenc.latexwalker.LatexGroupNode.nodeType` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_سبيسيالس_نود` | `pylatexenc.latexwalker.LatexSpecialsNode` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_سبيسيالس_نود_نود_نوع` | `pylatexenc.latexwalker.LatexSpecialsNode.nodeType` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_كومينت_نود` | `pylatexenc.latexwalker.LatexCommentNode` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_كومينت_نود_نود_نوع` | `pylatexenc.latexwalker.LatexCommentNode.nodeType` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_ماث_نود` | `pylatexenc.latexwalker.LatexMathNode` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_ماث_نود_نود_نوع` | `pylatexenc.latexwalker.LatexMathNode.nodeType` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_ماكرو_نود` | `pylatexenc.latexwalker.LatexMacroNode` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_ماكرو_نود_نود_نوع` | `pylatexenc.latexwalker.LatexMacroNode.nodeType` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_نود` | `pylatexenc.latexwalker.LatexNode` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_نود_لاتيكس_فيرباتيم` | `pylatexenc.latexwalker.LatexNode.latex_verbatim` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_نود_نود_نوع` | `pylatexenc.latexwalker.LatexNode.nodeType` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_نود_يس_نود_نوع` | `pylatexenc.latexwalker.LatexNode.isNodeType` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير` | `pylatexenc.latexwalker.LatexWalker` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_بارس_أعلام` | `pylatexenc.latexwalker.LatexWalker.parse_flags` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_بارس_خطأ` | `pylatexenc.latexwalker.LatexWalkerParseError` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_بوس_إلى_لينينو_كولنو` | `pylatexenc.latexwalker.LatexWalker.pos_to_lineno_colno` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_جلب_توكين` | `pylatexenc.latexwalker.LatexWalker.get_token` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_جلب_لاتيكس_براسيد_جمّع` | `pylatexenc.latexwalker.LatexWalker.get_latex_braced_group` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_جلب_لاتيكس_ميب_وبتيونال_ارج` | `pylatexenc.latexwalker.LatexWalker.get_latex_maybe_optional_arg` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_جلب_لاتيكس_نوديس` | `pylatexenc.latexwalker.LatexWalker.get_latex_nodes` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_جلب_لاتيكس_يكسبريسيون` | `pylatexenc.latexwalker.LatexWalker.get_latex_expression` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_جلب_لاتيكس_ينفيرونمينت` | `pylatexenc.latexwalker.LatexWalker.get_latex_environment` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_خطأ` | `pylatexenc.latexwalker.LatexWalkerError` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_ماك_بارسينج_حالة` | `pylatexenc.latexwalker.LatexWalker.make_parsing_state` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_ماك_نود` | `pylatexenc.latexwalker.LatexWalker.make_node` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_نهاية_من_تدفق` | `pylatexenc.latexwalker.LatexWalkerEndOfStream` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_ينفيرونمينت_نود` | `pylatexenc.latexwalker.LatexEnvironmentNode` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_ينفيرونمينت_نود_نود_نوع` | `pylatexenc.latexwalker.LatexEnvironmentNode.nodeType` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_ماك_جسون_ينكودير` | `pylatexenc.latexwalker.make_json_encoder` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_ماكروس_ديف` | `pylatexenc.latexwalker.MacrosDef` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_نوديليست_إلى_لاتيكس` | `pylatexenc.latexwalker.nodelist_to_latex` | دالة |
| `باي_لاتكس_إنك_لاتيكسوالكير_ونيكود` | `pylatexenc.latexwalker.unicode` | دالة |
| `باي_لاتكس_إنك_لاتيكسينكود_وتف_8_تولاتيكس` | `pylatexenc.latexencode.utf8tolatex` | دالة |
| `باي_لاتكس_إنك_لاتيكسينكود_ونيكود_إلى_لاتيكس` | `pylatexenc.latexencode.unicode_to_latex` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_سبيسيالس_سبيك` | `pylatexenc.macrospec.SpecialsSpec` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_سبيسيالس_سبيك_بارس_ارجس` | `pylatexenc.macrospec.SpecialsSpec.parse_args` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_ستد_سبيسيالس` | `pylatexenc.macrospec.std_specials` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_ستد_ماكرو` | `pylatexenc.macrospec.std_macro` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_ستد_ينفيرونمينت` | `pylatexenc.macrospec.std_environment` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب` | `pylatexenc.macrospec.LatexContextDb` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_أضف_كونتيكست_كاتيجوري` | `pylatexenc.macrospec.LatexContextDb.add_context_category` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_تكرار_سبيسيالس_سبيكس` | `pylatexenc.macrospec.LatexContextDb.iter_specials_specs` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_تكرار_ماكرو_سبيكس` | `pylatexenc.macrospec.LatexContextDb.iter_macro_specs` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_تكرار_ينفيرونمينت_سبيكس` | `pylatexenc.macrospec.LatexContextDb.iter_environment_specs` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_تيست_فور_سبيسيالس` | `pylatexenc.macrospec.LatexContextDb.test_for_specials` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_جلب_سبيسيالس_سبيك` | `pylatexenc.macrospec.LatexContextDb.get_specials_spec` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_جلب_ماكرو_سبيك` | `pylatexenc.macrospec.LatexContextDb.get_macro_spec` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_جلب_ينفيرونمينت_سبيك` | `pylatexenc.macrospec.LatexContextDb.get_environment_spec` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_صفّي_كونتيكست` | `pylatexenc.macrospec.LatexContextDb.filter_context` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_ضبط_ونكنون_سبيسيالس_سبيك` | `pylatexenc.macrospec.LatexContextDb.set_unknown_specials_spec` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_ضبط_ونكنون_ماكرو_سبيك` | `pylatexenc.macrospec.LatexContextDb.set_unknown_macro_spec` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_ضبط_ونكنون_ينفيرونمينت_سبيك` | `pylatexenc.macrospec.LatexContextDb.set_unknown_environment_spec` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_كاتيجوريس` | `pylatexenc.macrospec.LatexContextDb.categories` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_ماكرو_سبيك` | `pylatexenc.macrospec.MacroSpec` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_ماكرو_سبيك_بارس_ارجس` | `pylatexenc.macrospec.MacroSpec.parse_args` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_ونيكود` | `pylatexenc.macrospec.unicode` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_ينفيرونمينت_سبيك` | `pylatexenc.macrospec.EnvironmentSpec` | دالة |
| `باي_لاتكس_إنك_ماكروسبيك_ينفيرونمينت_سبيك_بارس_ارجس` | `pylatexenc.macrospec.EnvironmentSpec.parse_args` | دالة |
| `باي_لاتكس_إنك_لاتيكسينكود_RULE_DICT` | `pylatexenc.latexencode.RULE_DICT` | ثابت |
| `باي_لاتكس_إنك_لاتيكسينكود_RULE_REGEX` | `pylatexenc.latexencode.RULE_REGEX` | ثابت |
| `باي_لاتكس_إنك_لاتيكسينكود_RULE_كالابل` | `pylatexenc.latexencode.RULE_CALLABLE` | ثابت |
