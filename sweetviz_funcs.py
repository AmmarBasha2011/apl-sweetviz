"""مولّد تلقائياً — مكتبة sweetviz لـ APL.

مكتبة sweetviz للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sweetviz، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SWEETVIZ_FUNCS = {
    "سويتفيز_جراف_اسوسياتيونس_جراف_اسوك": "sweetviz.graph_associations.GraphAssoc",
    "سويتفيز_جراف_اسوسياتيونس_صفّي_بيست_كور": "sweetviz.graph_associations.filter_best_corr",
    "سويتفيز_جراف_اسوسياتيونس_كوربلوت": "sweetviz.graph_associations.corrplot",
    "سويتفيز_جراف_اسوسياتيونس_ماك_زيرو_سكوار_داتافرام": "sweetviz.graph_associations.make_zero_square_dataframe",
    "سويتفيز_جراف_اسوسياتيونس_هيتماب": "sweetviz.graph_associations.heatmap",
    "سويتفيز_جراف_اسوسياتيونس_وراب_كوستوم": "sweetviz.graph_associations.wrap_custom",
    "سويتفيز_جراف_جراف": "sweetviz.graph.Graph",
    "سويتفيز_جراف_جراف_ابلي_بيكسيل_بادينج": "sweetviz.graph.Graph.apply_pixel_padding",
    "سويتفيز_جراف_جراف_جلب_ينكوديد_أساس_64": "sweetviz.graph.Graph.get_encoded_base64",
    "سويتفيز_جراف_جراف_ضبط_ستيل": "sweetviz.graph.Graph.set_style",
    "سويتفيز_جراف_جراف_فورمات_سمارت": "sweetviz.graph.Graph.format_smart",
    "سويتفيز_جراف_كات_بلوت_مجمّع_بارس": "sweetviz.graph_cat.plot_grouped_bars",
    "سويتفيز_جراف_كات_جراف_كات": "sweetviz.graph_cat.GraphCat",
    "سويتفيز_جراف_ليجيند_جراف_ليجيند": "sweetviz.graph_legend.GraphLegend",
    "سويتفيز_جراف_نوميريك_جراف_نوميريك": "sweetviz.graph_numeric.GraphNumeric",
    "سويتفيز_داتافرام_ريبورت_داتافرام_ريبورت": "sweetviz.dataframe_report.DataframeReport",
    "سويتفيز_داتافرام_ريبورت_داتافرام_ريبورت_بروسيس_اسوسياتيونس": "sweetviz.dataframe_report.DataframeReport.process_associations",
    "سويتفيز_داتافرام_ريبورت_داتافرام_ريبورت_جلب_بريديتيرمينيد_نوع": "sweetviz.dataframe_report.DataframeReport.get_predetermined_type",
    "سويتفيز_داتافرام_ريبورت_داتافرام_ريبورت_جلب_تارجيت_نوع": "sweetviz.dataframe_report.DataframeReport.get_target_type",
    "سويتفيز_داتافرام_ريبورت_داتافرام_ريبورت_جلب_سانيتيزيد_منطقي_سيريس": "sweetviz.dataframe_report.DataframeReport.get_sanitized_bool_series",
    "سويتفيز_داتافرام_ريبورت_داتافرام_ريبورت_جلب_نوع": "sweetviz.dataframe_report.DataframeReport.get_type",
    "سويتفيز_داتافرام_ريبورت_داتافرام_ريبورت_جلب_وهات_ينفلوينسيس_مي": "sweetviz.dataframe_report.DataframeReport.get_what_influences_me",
    "سويتفيز_داتافرام_ريبورت_داتافرام_ريبورت_جينيرات_كوميت_فريندلي_هتمل": "sweetviz.dataframe_report.DataframeReport.generate_comet_friendly_html",
    "سويتفيز_داتافرام_ريبورت_داتافرام_ريبورت_سانيتيز_منطقي": "sweetviz.dataframe_report.DataframeReport.sanitize_bool",
    "سويتفيز_داتافرام_ريبورت_داتافرام_ريبورت_سجل_كوميت": "sweetviz.dataframe_report.DataframeReport.log_comet",
    "سويتفيز_داتافرام_ريبورت_داتافرام_ريبورت_سوماريز_داتافرام": "sweetviz.dataframe_report.DataframeReport.summarize_dataframe",
    "سويتفيز_داتافرام_ريبورت_داتافرام_ريبورت_سوماريز_كاتيجوري_أنواع": "sweetviz.dataframe_report.DataframeReport.summarize_category_types",
    "سويتفيز_داتافرام_ريبورت_داتافرام_ريبورت_شو_نوتيبوك": "sweetviz.dataframe_report.DataframeReport.show_notebook",
    "سويتفيز_داتافرام_ريبورت_داتافرام_ريبورت_شو_هتمل": "sweetviz.dataframe_report.DataframeReport.show_html",
    "سويتفيز_داتافرام_ريبورت_داتافرام_ريبورت_فيربوس_برينت": "sweetviz.dataframe_report.DataframeReport.verbose_print",
    "سويتفيز_داتافرام_ريبورت_داتافرام_ريبورت_وس_إعداد_يف_لاشيء": "sweetviz.dataframe_report.DataframeReport.use_config_if_none",
    "سويتفيز_سف_أنواع_فيتور_إلى_بروسيس": "sweetviz.sv_types.FeatureToProcess",
    "سويتفيز_سف_أنواع_فيتور_إلى_بروسيس_هل_تارجيت": "sweetviz.sv_types.FeatureToProcess.is_target",
    "سويتفيز_سف_أنواع_فيتور_نوع": "sweetviz.sv_types.FeatureType",
    "سويتفيز_سف_أنواع_نوم_ويث_بيرسينت": "sweetviz.sv_types.NumWithPercent",
    "سويتفيز_سف_بوبليك_اناليز": "sweetviz.sv_public.analyze",
    "سويتفيز_سف_بوبليك_كومبار": "sweetviz.sv_public.compare",
    "سويتفيز_سف_بوبليك_كومبار_ينترا": "sweetviz.sv_public.compare_intra",
    "سويتفيز_سف_ماث_عدد_فراكتيون_من_صحيح": "sweetviz.sv_math.count_fraction_of_true",
    "سويتفيز_سف_هتمل_أضف_هل_تارجيت_ور_نوت": "sweetviz.sv_html.add_is_target_or_not",
    "سويتفيز_سف_هتمل_إنشاء_سوماري_نوميريك_جمّع_بيانات": "sweetviz.sv_html.create_summary_numeric_group_data",
    "سويتفيز_سف_هتمل_جينيرات_هتمل_اسوسياتيونس": "sweetviz.sv_html.generate_html_associations",
    "سويتفيز_سف_هتمل_جينيرات_هتمل_داتافرام_باج": "sweetviz.sv_html.generate_html_dataframe_page",
    "سويتفيز_سف_هتمل_جينيرات_هتمل_داتافرام_سوماري": "sweetviz.sv_html.generate_html_dataframe_summary",
    "سويتفيز_سف_هتمل_جينيرات_هتمل_ديتيل": "sweetviz.sv_html.generate_html_detail",
    "سويتفيز_سف_هتمل_جينيرات_هتمل_ديتيل_تارجيت_كات": "sweetviz.sv_html.generate_html_detail_target_cat",
    "سويتفيز_سف_هتمل_جينيرات_هتمل_ديتيل_تارجيت_نوميريك": "sweetviz.sv_html.generate_html_detail_target_numeric",
    "سويتفيز_سف_هتمل_جينيرات_هتمل_ديتيل_كات": "sweetviz.sv_html.generate_html_detail_cat",
    "سويتفيز_سف_هتمل_جينيرات_هتمل_ديتيل_نص": "sweetviz.sv_html.generate_html_detail_text",
    "سويتفيز_سف_هتمل_جينيرات_هتمل_ديتيل_نوميريك": "sweetviz.sv_html.generate_html_detail_numeric",
    "سويتفيز_سف_هتمل_جينيرات_هتمل_سوماري_تارجيت_كات": "sweetviz.sv_html.generate_html_summary_target_cat",
    "سويتفيز_سف_هتمل_جينيرات_هتمل_سوماري_تارجيت_نوميريك": "sweetviz.sv_html.generate_html_summary_target_numeric",
    "سويتفيز_سف_هتمل_جينيرات_هتمل_سوماري_كات": "sweetviz.sv_html.generate_html_summary_cat",
    "سويتفيز_سف_هتمل_جينيرات_هتمل_سوماري_نص": "sweetviz.sv_html.generate_html_summary_text",
    "سويتفيز_سف_هتمل_جينيرات_هتمل_سوماري_نوميريك": "sweetviz.sv_html.generate_html_summary_numeric",
    "سويتفيز_سف_هتمل_حمّل_لياوت_جلوبالس_فروم_إعداد": "sweetviz.sv_html.load_layout_globals_from_config",
    "سويتفيز_سف_هتمل_ضبط_سوماري_بوسيتيونس": "sweetviz.sv_html.set_summary_positions",
    "سويتفيز_سف_هتمل_فورماتيرس_فمت_RAM": "sweetviz.sv_html_formatters.fmt_RAM",
    "سويتفيز_سف_هتمل_فورماتيرس_فمت_اسوك": "sweetviz.sv_html_formatters.fmt_assoc",
    "سويتفيز_سف_هتمل_فورماتيرس_فمت_بيرسينت": "sweetviz.sv_html_formatters.fmt_percent",
    "سويتفيز_سف_هتمل_فورماتيرس_فمت_بيرسينت_1_د": "sweetviz.sv_html_formatters.fmt_percent1d",
    "سويتفيز_سف_هتمل_فورماتيرس_فمت_بيرسينت_بارينثيسيس": "sweetviz.sv_html_formatters.fmt_percent_parentheses",
    "سويتفيز_سف_هتمل_فورماتيرس_فمت_ديف_كولور_وفيريد_ميسينج": "sweetviz.sv_html_formatters.fmt_div_color_override_missing",
    "سويتفيز_سف_هتمل_فورماتيرس_فمت_ديف_يكون_ميسينج": "sweetviz.sv_html_formatters.fmt_div_icon_missing",
    "سويتفيز_سف_هتمل_فورماتيرس_فمت_سمارت": "sweetviz.sv_html_formatters.fmt_smart",
    "سويتفيز_سف_هتمل_فورماتيرس_فمت_سمارت_مدى": "sweetviz.sv_html_formatters.fmt_smart_range",
    "سويتفيز_سف_هتمل_فورماتيرس_فمت_سمارت_مدى_تيغت": "sweetviz.sv_html_formatters.fmt_smart_range_tight",
    "سويتفيز_سف_هتمل_فورماتيرس_فمت_صحيح_حد": "sweetviz.sv_html_formatters.fmt_int_limit",
    "سويتفيز_سف_هتمل_فورماتيرس_فمت_صحيح_كوماس": "sweetviz.sv_html_formatters.fmt_int_commas",
    "سويتفيز_سف_هتمل_كمب_اسوك_قيم": "sweetviz.sv_html.cmp_assoc_values",
    "سويتفيز_سيريس_اناليزير_أضف_سيريس_أساس_إحصاءات_إلى_قاموس": "sweetviz.series_analyzer.add_series_base_stats_to_dict",
    "سويتفيز_سيريس_اناليزير_اناليز_فيتور_إلى_ديكتيوناري": "sweetviz.series_analyzer.analyze_feature_to_dictionary",
    "سويتفيز_سيريس_اناليزير_جلب_كاونتس": "sweetviz.series_analyzer.get_counts",
    "سويتفيز_سيريس_اناليزير_فيل_اوت_ميسينج_كاونتس_ين_وثير_سيريس": "sweetviz.series_analyzer.fill_out_missing_counts_in_other_series",
    "سويتفيز_سيريس_اناليزير_كات_اناليز": "sweetviz.series_analyzer_cat.analyze",
    "سويتفيز_سيريس_اناليزير_كات_دو_ديتيل_كاتيجوريكال": "sweetviz.series_analyzer_cat.do_detail_categorical",
    "سويتفيز_سيريس_اناليزير_نص_اناليز": "sweetviz.series_analyzer_text.analyze",
    "سويتفيز_سيريس_اناليزير_نص_دو_ديتيل_نص": "sweetviz.series_analyzer_text.do_detail_text",
    "سويتفيز_سيريس_اناليزير_نوميريك_اناليز": "sweetviz.series_analyzer_numeric.analyze",
    "سويتفيز_سيريس_اناليزير_نوميريك_دو_إحصاءات_نوميريك": "sweetviz.series_analyzer_numeric.do_stats_numeric",
    "سويتفيز_سيريس_اناليزير_نوميريك_دو_ديتيل_نوميريك": "sweetviz.series_analyzer_numeric.do_detail_numeric",
    "سويتفيز_فروم_بروفيلينج_بانداس_كاولد_بي_نوميريك": "sweetviz.from_profiling_pandas.could_be_numeric",
    "سويتفيز_فروم_بروفيلينج_بانداس_نص_هل_مسار": "sweetviz.from_profiling_pandas.str_is_path",
    "سويتفيز_فروم_بروفيلينج_بانداس_هل_بولين": "sweetviz.from_profiling_pandas.is_boolean",
    "سويتفيز_فروم_بروفيلينج_بانداس_هل_تاريخ": "sweetviz.from_profiling_pandas.is_date",
    "سويتفيز_فروم_بروفيلينج_بانداس_هل_كاتيجوريكال": "sweetviz.from_profiling_pandas.is_categorical",
    "سويتفيز_فروم_بروفيلينج_بانداس_هل_مسار": "sweetviz.from_profiling_pandas.is_path",
    "سويتفيز_فروم_بروفيلينج_بانداس_هل_نوميريك": "sweetviz.from_profiling_pandas.is_numeric",
    "سويتفيز_فروم_بروفيلينج_بانداس_هل_ورل": "sweetviz.from_profiling_pandas.is_url",
    "سويتفيز_فروم_ديثون_احذف_ينكومبليت_سامبليس": "sweetviz.from_dython.remove_incomplete_samples",
    "سويتفيز_فروم_ديثون_ثيلس_و": "sweetviz.from_dython.theils_u",
    "سويتفيز_فروم_ديثون_ريبلاك_نان_ويث_قيمة": "sweetviz.from_dython.replace_nan_with_value",
    "سويتفيز_فروم_ديثون_كوريلاتيون_راتيو": "sweetviz.from_dython.correlation_ratio",
    "سويتفيز_فروم_ديثون_كونديتيونال_ينتروبي": "sweetviz.from_dython.conditional_entropy",
    "سويتفيز_فروم_ديثون_كونفيرت": "sweetviz.from_dython.convert",
    "سويتفيز_فيتور_إعداد_فيتور_إعداد": "sweetviz.feature_config.FeatureConfig",
    "سويتفيز_فيتور_إعداد_فيتور_إعداد_جلب_بريديتيرمينيد_نوع": "sweetviz.feature_config.FeatureConfig.get_predetermined_type",
    "سويتفيز_فيتور_إعداد_فيتور_إعداد_جلب_كل_مينتيونيد_فيتوريس": "sweetviz.feature_config.FeatureConfig.get_all_mentioned_features",
    "سويتفيز_كوميت_مل_لوجير_كوميت_لوجير": "sweetviz.comet_ml_logger.CometLogger",
    "سويتفيز_كوميت_مل_لوجير_كوميت_لوجير_سجل_هتمل": "sweetviz.comet_ml_logger.CometLogger.log_html",
    "سويتفيز_كوميت_مل_لوجير_كوميت_لوجير_نهاية": "sweetviz.comet_ml_logger.CometLogger.end",
    "سويتفيز_نوع_ديتيكتيون_ديتيرمين_فيتور_نوع": "sweetviz.type_detection.determine_feature_type",
    "سويتفيز_وتيلس_جلب_دوبليكات_كولس": "sweetviz.utils.get_duplicate_cols",
    "سويتفيز_وتيلس_جلب_كلامبيد_قيمة_كاونتس": "sweetviz.utils.get_clamped_value_counts",
    "سويتفيز_وتيلس_جلب_ماتشيد_قيمة_كاونتس": "sweetviz.utils.get_matched_value_counts",
}

SWEETVIZ_CONSTS = {
    "سويتفيز_جراف_COLOR_تارجيت_ساورك": "sweetviz.graph.COLOR_TARGET_SOURCE",
    "سويتفيز_جراف_COLOR_تارجيت_كومبار": "sweetviz.graph.COLOR_TARGET_COMPARE",
    "سويتفيز_جراف_اسوسياتيونس_فريد_INDEX_NAME": "sweetviz.graph_associations.UNIQUE_INDEX_NAME",
    "سويتفيز_جراف_اسوسياتيونس_كوريلاتيون_ERROR": "sweetviz.graph_associations.CORRELATION_ERROR",
    "سويتفيز_جراف_اسوسياتيونس_كوريلاتيون_يدينتيكال": "sweetviz.graph_associations.CORRELATION_IDENTICAL",
    "سويتفيز_جراف_كات_وثيرس_مجمّع": "sweetviz.graph_cat.OTHERS_GROUPED",
    "سويتفيز_داتافرام_ريبورت_كوريلاتيون_ERROR": "sweetviz.dataframe_report.CORRELATION_ERROR",
    "سويتفيز_داتافرام_ريبورت_كوريلاتيون_يدينتيكال": "sweetviz.dataframe_report.CORRELATION_IDENTICAL",
    "سويتفيز_سف_أنواع_وثيرس_مجمّع": "sweetviz.sv_types.OTHERS_GROUPED",
    "سويتفيز_سف_هتمل_فورماتيرس_كوريلاتيون_ERROR": "sweetviz.sv_html_formatters.CORRELATION_ERROR",
    "سويتفيز_سف_هتمل_فورماتيرس_كوريلاتيون_يدينتيكال": "sweetviz.sv_html_formatters.CORRELATION_IDENTICAL",
    "سويتفيز_سف_هتمل_كوريلاتيون_ERROR": "sweetviz.sv_html.CORRELATION_ERROR",
    "سويتفيز_سف_هتمل_كوريلاتيون_يدينتيكال": "sweetviz.sv_html.CORRELATION_IDENTICAL",
    "سويتفيز_سف_هتمل_وثيرس_مجمّع": "sweetviz.sv_html.OTHERS_GROUPED",
    "سويتفيز_سيريس_اناليزير_كات_وثيرس_مجمّع": "sweetviz.series_analyzer_cat.OTHERS_GROUPED",
    "سويتفيز_فروم_ديثون_DROP": "sweetviz.from_dython.DROP",
    "سويتفيز_فروم_ديثون_DROP_سامبليس": "sweetviz.from_dython.DROP_SAMPLES",
    "سويتفيز_فروم_ديثون_DROP_فيتوريس": "sweetviz.from_dython.DROP_FEATURES",
    "سويتفيز_فروم_ديثون_SKIP": "sweetviz.from_dython.SKIP",
    "سويتفيز_فروم_ديثون_افتراضي_ريبلاك_VALUE": "sweetviz.from_dython.DEFAULT_REPLACE_VALUE",
    "سويتفيز_فروم_ديثون_ريبلاك": "sweetviz.from_dython.REPLACE",
    "سويتفيز_وتيلس_وثيرس_مجمّع": "sweetviz.utils.OTHERS_GROUPED",
}

IMPORT_MODULES = ['sweetviz', 'sweetviz.comet_ml_logger', 'sweetviz.dataframe_report', 'sweetviz.feature_config', 'sweetviz.from_dython', 'sweetviz.from_profiling_pandas', 'sweetviz.graph', 'sweetviz.graph_associations', 'sweetviz.graph_cat', 'sweetviz.graph_legend', 'sweetviz.graph_numeric', 'sweetviz.series_analyzer', 'sweetviz.series_analyzer_cat', 'sweetviz.series_analyzer_numeric', 'sweetviz.series_analyzer_text', 'sweetviz.sv_html', 'sweetviz.sv_html_formatters', 'sweetviz.sv_math', 'sweetviz.sv_public', 'sweetviz.sv_types', 'sweetviz.type_detection', 'sweetviz.utils']
IMPORT_CHECK = r"(?<![\w.])(?:sweetviz)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SWEETVIZ_HELP = [
    "# sweetviz - مكتبة sweetviz للغة APL",
]

_SWEETVIZ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sweetviz_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SWEETVIZ_CONSTS:
        return SWEETVIZ_CONSTS[word]
    if word in SWEETVIZ_FUNCS:
        return SWEETVIZ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SWEETVIZ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SWEETVIZ_TOKEN.sub(_sweetviz_replace, text)
