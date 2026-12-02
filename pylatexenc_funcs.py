"""مولّد تلقائياً — مكتبة pylatexenc لـ APL.

ترميز LaTeX.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pylatexenc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYLATEXENC_FUNCS = {
    "باي_لاتكس_إنك_لاتيكس_2_نص_بلاسيهولدير_نود_فورماتير": "pylatexenc.latex2text.placeholder_node_formatter",
    "باي_لاتكس_إنك_لاتيكس_2_نص_جلب_افتراضي_لاتيكس_كونتيكست_دب": "pylatexenc.latex2text.get_default_latex_context_db",
    "باي_لاتكس_إنك_لاتيكس_2_نص_سبيسيالس_نص_سبيك": "pylatexenc.latex2text.SpecialsTextSpec",
    "باي_لاتكس_إنك_لاتيكس_2_نص_فمت_بلاسيهولدير_نود": "pylatexenc.latex2text.fmt_placeholder_node",
    "باي_لاتكس_إنك_لاتيكس_2_نص_فمت_ماتريكس_ينفيرونمينت_نود": "pylatexenc.latex2text.fmt_matrix_environment_node",
    "باي_لاتكس_إنك_لاتيكس_2_نص_فمت_ماث_نص_ستيل": "pylatexenc.latex2text.fmt_math_text_style",
    "باي_لاتكس_إنك_لاتيكس_2_نص_فمت_يكواتيون_ينفيرونمينت": "pylatexenc.latex2text.fmt_equation_environment",
    "باي_لاتكس_إنك_لاتيكس_2_نص_فمت_ينبوت_ماكرو": "pylatexenc.latex2text.fmt_input_macro",
    "باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_2_نص": "pylatexenc.latex2text.latex2text",
    "باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص": "pylatexenc.latex2text.LatexNodes2Text",
    "باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_ابلي_سيمبليفي_ريبل": "pylatexenc.latex2text.LatexNodes2Text.apply_simplify_repl",
    "باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_ابلي_نص_ريبلاسيمينتس": "pylatexenc.latex2text.LatexNodes2Text.apply_text_replacements",
    "باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_اقرأ_ينبوت_ملف": "pylatexenc.latex2text.LatexNodes2Text.read_input_file",
    "باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_تشارس_نود_إلى_نص": "pylatexenc.latex2text.LatexNodes2Text.chars_node_to_text",
    "باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_جمّع_نود_إلى_نص": "pylatexenc.latex2text.LatexNodes2Text.group_node_to_text",
    "باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_دو_فيل_نص": "pylatexenc.latex2text.LatexNodes2Text.do_fill_text",
    "باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_سبيسيالس_نود_إلى_نص": "pylatexenc.latex2text.LatexNodes2Text.specials_node_to_text",
    "باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_ضبط_تيكس_ينبوت_ديريكتوري": "pylatexenc.latex2text.LatexNodes2Text.set_tex_input_directory",
    "باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_كومينت_نود_إلى_نص": "pylatexenc.latex2text.LatexNodes2Text.comment_node_to_text",
    "باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_لاتيكس_إلى_نص": "pylatexenc.latex2text.LatexNodes2Text.latex_to_text",
    "باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_ماث_نود_إلى_نص": "pylatexenc.latex2text.LatexNodes2Text.math_node_to_text",
    "باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_ماكرو_نود_إلى_نص": "pylatexenc.latex2text.LatexNodes2Text.macro_node_to_text",
    "باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_نود_إلى_نص": "pylatexenc.latex2text.LatexNodes2Text.node_to_text",
    "باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_نود_ارج_إلى_نص": "pylatexenc.latex2text.LatexNodes2Text.node_arg_to_text",
    "باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_نوديليست_إلى_نص": "pylatexenc.latex2text.LatexNodes2Text.nodelist_to_text",
    "باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكس_نوديس_2_نص_ينفيرونمينت_نود_إلى_نص": "pylatexenc.latex2text.LatexNodes2Text.environment_node_to_text",
    "باي_لاتكس_إنك_لاتيكس_2_نص_لاتيكسنوديس_2_نص": "pylatexenc.latex2text.latexnodes2text",
    "باي_لاتكس_إنك_لاتيكس_2_نص_ماكرو_ديف": "pylatexenc.latex2text.MacroDef",
    "باي_لاتكس_إنك_لاتيكس_2_نص_ماكرو_نص_سبيك": "pylatexenc.latex2text.MacroTextSpec",
    "باي_لاتكس_إنك_لاتيكس_2_نص_ونيكود": "pylatexenc.latex2text.unicode",
    "باي_لاتكس_إنك_لاتيكس_2_نص_ينف_ديف": "pylatexenc.latex2text.EnvDef",
    "باي_لاتكس_إنك_لاتيكس_2_نص_ينفيرونمينت_نص_سبيك": "pylatexenc.latex2text.EnvironmentTextSpec",
    "باي_لاتكس_إنك_لاتيكسوالكير_بارسينج_حالة": "pylatexenc.latexwalker.ParsingState",
    "باي_لاتكس_إنك_لاتيكسوالكير_بارسينج_حالة_جلب_فيلدس": "pylatexenc.latexwalker.ParsingState.get_fields",
    "باي_لاتكس_إنك_لاتيكسوالكير_بارسينج_حالة_سوب_كونتيكست": "pylatexenc.latexwalker.ParsingState.sub_context",
    "باي_لاتكس_إنك_لاتيكسوالكير_بوت_ين_براسيس": "pylatexenc.latexwalker.put_in_braces",
    "باي_لاتكس_إنك_لاتيكسوالكير_جلب_افتراضي_لاتيكس_كونتيكست_دب": "pylatexenc.latexwalker.get_default_latex_context_db",
    "باي_لاتكس_إنك_لاتيكسوالكير_جلب_توكين": "pylatexenc.latexwalker.get_token",
    "باي_لاتكس_إنك_لاتيكسوالكير_جلب_لاتيكس_براسيد_جمّع": "pylatexenc.latexwalker.get_latex_braced_group",
    "باي_لاتكس_إنك_لاتيكسوالكير_جلب_لاتيكس_ميب_وبتيونال_ارج": "pylatexenc.latexwalker.get_latex_maybe_optional_arg",
    "باي_لاتكس_إنك_لاتيكسوالكير_جلب_لاتيكس_نوديس": "pylatexenc.latexwalker.get_latex_nodes",
    "باي_لاتكس_إنك_لاتيكسوالكير_جلب_لاتيكس_يكسبريسيون": "pylatexenc.latexwalker.get_latex_expression",
    "باي_لاتكس_إنك_لاتيكسوالكير_جلب_لاتيكس_ينفيرونمينت": "pylatexenc.latexwalker.get_latex_environment",
    "باي_لاتكس_إنك_لاتيكسوالكير_ديسب_نود": "pylatexenc.latexwalker.disp_node",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_تشارس_نود": "pylatexenc.latexwalker.LatexCharsNode",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_تشارس_نود_نود_نوع": "pylatexenc.latexwalker.LatexCharsNode.nodeType",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_توكين": "pylatexenc.latexwalker.LatexToken",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_جمّع_نود": "pylatexenc.latexwalker.LatexGroupNode",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_جمّع_نود_نود_نوع": "pylatexenc.latexwalker.LatexGroupNode.nodeType",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_سبيسيالس_نود": "pylatexenc.latexwalker.LatexSpecialsNode",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_سبيسيالس_نود_نود_نوع": "pylatexenc.latexwalker.LatexSpecialsNode.nodeType",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_كومينت_نود": "pylatexenc.latexwalker.LatexCommentNode",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_كومينت_نود_نود_نوع": "pylatexenc.latexwalker.LatexCommentNode.nodeType",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_ماث_نود": "pylatexenc.latexwalker.LatexMathNode",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_ماث_نود_نود_نوع": "pylatexenc.latexwalker.LatexMathNode.nodeType",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_ماكرو_نود": "pylatexenc.latexwalker.LatexMacroNode",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_ماكرو_نود_نود_نوع": "pylatexenc.latexwalker.LatexMacroNode.nodeType",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_نود": "pylatexenc.latexwalker.LatexNode",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_نود_لاتيكس_فيرباتيم": "pylatexenc.latexwalker.LatexNode.latex_verbatim",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_نود_نود_نوع": "pylatexenc.latexwalker.LatexNode.nodeType",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_نود_يس_نود_نوع": "pylatexenc.latexwalker.LatexNode.isNodeType",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير": "pylatexenc.latexwalker.LatexWalker",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_بارس_أعلام": "pylatexenc.latexwalker.LatexWalker.parse_flags",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_بارس_خطأ": "pylatexenc.latexwalker.LatexWalkerParseError",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_بوس_إلى_لينينو_كولنو": "pylatexenc.latexwalker.LatexWalker.pos_to_lineno_colno",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_جلب_توكين": "pylatexenc.latexwalker.LatexWalker.get_token",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_جلب_لاتيكس_براسيد_جمّع": "pylatexenc.latexwalker.LatexWalker.get_latex_braced_group",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_جلب_لاتيكس_ميب_وبتيونال_ارج": "pylatexenc.latexwalker.LatexWalker.get_latex_maybe_optional_arg",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_جلب_لاتيكس_نوديس": "pylatexenc.latexwalker.LatexWalker.get_latex_nodes",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_جلب_لاتيكس_يكسبريسيون": "pylatexenc.latexwalker.LatexWalker.get_latex_expression",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_جلب_لاتيكس_ينفيرونمينت": "pylatexenc.latexwalker.LatexWalker.get_latex_environment",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_خطأ": "pylatexenc.latexwalker.LatexWalkerError",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_ماك_بارسينج_حالة": "pylatexenc.latexwalker.LatexWalker.make_parsing_state",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_ماك_نود": "pylatexenc.latexwalker.LatexWalker.make_node",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_والكير_نهاية_من_تدفق": "pylatexenc.latexwalker.LatexWalkerEndOfStream",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_ينفيرونمينت_نود": "pylatexenc.latexwalker.LatexEnvironmentNode",
    "باي_لاتكس_إنك_لاتيكسوالكير_لاتيكس_ينفيرونمينت_نود_نود_نوع": "pylatexenc.latexwalker.LatexEnvironmentNode.nodeType",
    "باي_لاتكس_إنك_لاتيكسوالكير_ماك_جسون_ينكودير": "pylatexenc.latexwalker.make_json_encoder",
    "باي_لاتكس_إنك_لاتيكسوالكير_ماكروس_ديف": "pylatexenc.latexwalker.MacrosDef",
    "باي_لاتكس_إنك_لاتيكسوالكير_نوديليست_إلى_لاتيكس": "pylatexenc.latexwalker.nodelist_to_latex",
    "باي_لاتكس_إنك_لاتيكسوالكير_ونيكود": "pylatexenc.latexwalker.unicode",
    "باي_لاتكس_إنك_لاتيكسينكود_وتف_8_تولاتيكس": "pylatexenc.latexencode.utf8tolatex",
    "باي_لاتكس_إنك_لاتيكسينكود_ونيكود_إلى_لاتيكس": "pylatexenc.latexencode.unicode_to_latex",
    "باي_لاتكس_إنك_ماكروسبيك_سبيسيالس_سبيك": "pylatexenc.macrospec.SpecialsSpec",
    "باي_لاتكس_إنك_ماكروسبيك_سبيسيالس_سبيك_بارس_ارجس": "pylatexenc.macrospec.SpecialsSpec.parse_args",
    "باي_لاتكس_إنك_ماكروسبيك_ستد_سبيسيالس": "pylatexenc.macrospec.std_specials",
    "باي_لاتكس_إنك_ماكروسبيك_ستد_ماكرو": "pylatexenc.macrospec.std_macro",
    "باي_لاتكس_إنك_ماكروسبيك_ستد_ينفيرونمينت": "pylatexenc.macrospec.std_environment",
    "باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب": "pylatexenc.macrospec.LatexContextDb",
    "باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_أضف_كونتيكست_كاتيجوري": "pylatexenc.macrospec.LatexContextDb.add_context_category",
    "باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_تكرار_سبيسيالس_سبيكس": "pylatexenc.macrospec.LatexContextDb.iter_specials_specs",
    "باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_تكرار_ماكرو_سبيكس": "pylatexenc.macrospec.LatexContextDb.iter_macro_specs",
    "باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_تكرار_ينفيرونمينت_سبيكس": "pylatexenc.macrospec.LatexContextDb.iter_environment_specs",
    "باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_تيست_فور_سبيسيالس": "pylatexenc.macrospec.LatexContextDb.test_for_specials",
    "باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_جلب_سبيسيالس_سبيك": "pylatexenc.macrospec.LatexContextDb.get_specials_spec",
    "باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_جلب_ماكرو_سبيك": "pylatexenc.macrospec.LatexContextDb.get_macro_spec",
    "باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_جلب_ينفيرونمينت_سبيك": "pylatexenc.macrospec.LatexContextDb.get_environment_spec",
    "باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_صفّي_كونتيكست": "pylatexenc.macrospec.LatexContextDb.filter_context",
    "باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_ضبط_ونكنون_سبيسيالس_سبيك": "pylatexenc.macrospec.LatexContextDb.set_unknown_specials_spec",
    "باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_ضبط_ونكنون_ماكرو_سبيك": "pylatexenc.macrospec.LatexContextDb.set_unknown_macro_spec",
    "باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_ضبط_ونكنون_ينفيرونمينت_سبيك": "pylatexenc.macrospec.LatexContextDb.set_unknown_environment_spec",
    "باي_لاتكس_إنك_ماكروسبيك_لاتيكس_كونتيكست_دب_كاتيجوريس": "pylatexenc.macrospec.LatexContextDb.categories",
    "باي_لاتكس_إنك_ماكروسبيك_ماكرو_سبيك": "pylatexenc.macrospec.MacroSpec",
    "باي_لاتكس_إنك_ماكروسبيك_ماكرو_سبيك_بارس_ارجس": "pylatexenc.macrospec.MacroSpec.parse_args",
    "باي_لاتكس_إنك_ماكروسبيك_ونيكود": "pylatexenc.macrospec.unicode",
    "باي_لاتكس_إنك_ماكروسبيك_ينفيرونمينت_سبيك": "pylatexenc.macrospec.EnvironmentSpec",
    "باي_لاتكس_إنك_ماكروسبيك_ينفيرونمينت_سبيك_بارس_ارجس": "pylatexenc.macrospec.EnvironmentSpec.parse_args",
}

PYLATEXENC_CONSTS = {
    "باي_لاتكس_إنك_لاتيكسينكود_RULE_DICT": "pylatexenc.latexencode.RULE_DICT",
    "باي_لاتكس_إنك_لاتيكسينكود_RULE_REGEX": "pylatexenc.latexencode.RULE_REGEX",
    "باي_لاتكس_إنك_لاتيكسينكود_RULE_كالابل": "pylatexenc.latexencode.RULE_CALLABLE",
}

IMPORT_MODULES = ['pylatexenc', 'pylatexenc.latex2text', 'pylatexenc.latexencode', 'pylatexenc.latexwalker', 'pylatexenc.macrospec']
IMPORT_CHECK = r"(?<![\w.])(?:pylatexenc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYLATEXENC_HELP = [
    "# pylatexenc - ترميز LaTeX",
]

_PYLATEXENC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pylatexenc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYLATEXENC_CONSTS:
        return PYLATEXENC_CONSTS[word]
    if word in PYLATEXENC_FUNCS:
        return PYLATEXENC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYLATEXENC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYLATEXENC_TOKEN.sub(_pylatexenc_replace, text)
