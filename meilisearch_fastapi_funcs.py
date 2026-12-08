"""مولّد تلقائياً — مكتبة meilisearch_fastapi لـ APL.

مكتبة meilisearch_fastapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية meilisearch_fastapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MEILISEARCH_FASTAPI_FUNCS = {
    "ميليسيرتش_فاستابي_راوتيس_دوكومينت_راوتيس_أضف_دوكومينتس": "meilisearch_fastapi.routes.document_routes.add_documents",
    "ميليسيرتش_فاستابي_راوتيس_دوكومينت_راوتيس_أضف_دوكومينتس_ين_باتشيس": "meilisearch_fastapi.routes.document_routes.add_documents_in_batches",
    "ميليسيرتش_فاستابي_راوتيس_دوكومينت_راوتيس_احذف_دوكومينت": "meilisearch_fastapi.routes.document_routes.delete_document",
    "ميليسيرتش_فاستابي_راوتيس_دوكومينت_راوتيس_احذف_دوكومينتس": "meilisearch_fastapi.routes.document_routes.delete_documents",
    "ميليسيرتش_فاستابي_راوتيس_دوكومينت_راوتيس_احذف_كل_دوكومينتس": "meilisearch_fastapi.routes.document_routes.delete_all_documents",
    "ميليسيرتش_فاستابي_راوتيس_دوكومينت_راوتيس_جلب_دوكومينت": "meilisearch_fastapi.routes.document_routes.get_document",
    "ميليسيرتش_فاستابي_راوتيس_دوكومينت_راوتيس_جلب_دوكومينتس": "meilisearch_fastapi.routes.document_routes.get_documents",
    "ميليسيرتش_فاستابي_راوتيس_دوكومينت_راوتيس_حدّث_دوكومينتس": "meilisearch_fastapi.routes.document_routes.update_documents",
    "ميليسيرتش_فاستابي_راوتيس_دوكومينت_راوتيس_حدّث_دوكومينتس_ين_باتشيس": "meilisearch_fastapi.routes.document_routes.update_documents_in_batches",
    "ميليسيرتش_فاستابي_راوتيس_سيتينجس_راوتيس_احذف_سيتينجس": "meilisearch_fastapi.routes.settings_routes.delete_settings",
    "ميليسيرتش_فاستابي_راوتيس_سيتينجس_راوتيس_جلب_سيتينجس": "meilisearch_fastapi.routes.settings_routes.get_settings",
    "ميليسيرتش_فاستابي_راوتيس_سيتينجس_راوتيس_حدّث_سيتينجس": "meilisearch_fastapi.routes.settings_routes.update_settings",
    "ميليسيرتش_فاستابي_راوتيس_سيرتش_راوتيس_سيرتش": "meilisearch_fastapi.routes.search_routes.search",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_إنشاء_فهرس": "meilisearch_fastapi.routes.index_routes.create_index",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_احذف_إيقاف_كلمات": "meilisearch_fastapi.routes.index_routes.delete_stop_words",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_احذف_تيبو_توليرانك": "meilisearch_fastapi.routes.index_routes.delete_typo_tolerance",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_احذف_ديسبليد_اتريبوتيس": "meilisearch_fastapi.routes.index_routes.delete_displayed_attributes",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_احذف_رانكينج_روليس": "meilisearch_fastapi.routes.index_routes.delete_ranking_rules",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_احذف_سورتابل_اتريبوتيس": "meilisearch_fastapi.routes.index_routes.delete_sortable_attributes",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_احذف_سيرتشابل_اتريبوتيس": "meilisearch_fastapi.routes.index_routes.delete_searchable_attributes",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_احذف_سينونيمس": "meilisearch_fastapi.routes.index_routes.delete_synonyms",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_احذف_فاسيتينج": "meilisearch_fastapi.routes.index_routes.delete_faceting",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_احذف_فهرس": "meilisearch_fastapi.routes.index_routes.delete_index",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_احذف_فيلتيرابل_اتريبوتيس": "meilisearch_fastapi.routes.index_routes.delete_filterable_attributes",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_احذف_مميز_اتريبوت": "meilisearch_fastapi.routes.index_routes.delete_distinct_attribute",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_احذف_يف_يكسيستس": "meilisearch_fastapi.routes.index_routes.delete_if_exists",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_جلب_إحصاءات": "meilisearch_fastapi.routes.index_routes.get_stats",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_جلب_إيقاف_كلمات": "meilisearch_fastapi.routes.index_routes.get_stop_words",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_جلب_بريماري_مفتاح": "meilisearch_fastapi.routes.index_routes.get_primary_key",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_جلب_تيبو_توليرانك": "meilisearch_fastapi.routes.index_routes.get_typo_tolerance",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_جلب_ديسبليد_اتريبوتيس": "meilisearch_fastapi.routes.index_routes.get_displayed_attributes",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_جلب_رانكينج_روليس": "meilisearch_fastapi.routes.index_routes.get_ranking_rules",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_جلب_سورتابل_اتريبوتيس": "meilisearch_fastapi.routes.index_routes.get_sortable_attributes",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_جلب_سيرتشابل_اتريبوتيس": "meilisearch_fastapi.routes.index_routes.get_searchable_attributes",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_جلب_سينونيمس": "meilisearch_fastapi.routes.index_routes.get_synonyms",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_جلب_فاسيتينج": "meilisearch_fastapi.routes.index_routes.get_faceting",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_جلب_فهرس": "meilisearch_fastapi.routes.index_routes.get_index",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_جلب_فيلتيرابل_اتريبوتيس": "meilisearch_fastapi.routes.index_routes.get_filterable_attributes",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_جلب_مميز_اتريبوت": "meilisearch_fastapi.routes.index_routes.get_distinct_attribute",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_جلب_ينديكسيس": "meilisearch_fastapi.routes.index_routes.get_indexes",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_حدّث_إيقاف_كلمات": "meilisearch_fastapi.routes.index_routes.update_stop_words",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_حدّث_تيبو_توليرانك": "meilisearch_fastapi.routes.index_routes.update_typo_tolerance",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_حدّث_ديسبليد_اتريبوتيس": "meilisearch_fastapi.routes.index_routes.update_displayed_attributes",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_حدّث_رانكينج_روليس": "meilisearch_fastapi.routes.index_routes.update_ranking_rules",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_حدّث_سورتابل_اتريبوتيس": "meilisearch_fastapi.routes.index_routes.update_sortable_attributes",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_حدّث_سيرتشابل_اتريبوتيس": "meilisearch_fastapi.routes.index_routes.update_searchable_attributes",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_حدّث_سينونيمس": "meilisearch_fastapi.routes.index_routes.update_synonyms",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_حدّث_فاسيتينج": "meilisearch_fastapi.routes.index_routes.update_faceting",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_حدّث_فهرس": "meilisearch_fastapi.routes.index_routes.update_index",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_حدّث_فيلتيرابل_اتريبوتيس": "meilisearch_fastapi.routes.index_routes.update_filterable_attributes",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_حدّث_مميز_اتريبوت": "meilisearch_fastapi.routes.index_routes.update_distinct_attribute",
    "ميليسيرتش_فاستابي_موديلس_تينانت_توكين_تينانت_توكين": "meilisearch_fastapi.models.tenant_token.TenantToken",
    "ميليسيرتش_فاستابي_موديلس_تينانت_توكين_تينانت_توكين_سيتينجس": "meilisearch_fastapi.models.tenant_token.TenantTokenSettings",
    "ميليسيرتش_فاستابي_موديلس_دوكومينت_معلومات_دوكومينت_احذف": "meilisearch_fastapi.models.document_info.DocumentDelete",
    "ميليسيرتش_فاستابي_موديلس_دوكومينت_معلومات_دوكومينت_معلومات": "meilisearch_fastapi.models.document_info.DocumentInfo",
    "ميليسيرتش_فاستابي_موديلس_دوكومينت_معلومات_دوكومينت_معلومات_اوتو_باتش": "meilisearch_fastapi.models.document_info.DocumentInfoAutoBatch",
    "ميليسيرتش_فاستابي_موديلس_دوكومينت_معلومات_دوكومينت_معلومات_باتشيس": "meilisearch_fastapi.models.document_info.DocumentInfoBatches",
    "ميليسيرتش_فاستابي_موديلس_سيتينجس_ميليسيرتش_فهرس_سيتينجس": "meilisearch_fastapi.models.settings.MeilisearchIndexSettings",
    "ميليسيرتش_فاستابي_موديلس_سيرتش_باراميتيرس_سيرتش_باراميتيرس": "meilisearch_fastapi.models.search_parameters.SearchParameters",
    "ميليسيرتش_فاستابي_موديلس_فهرس_إيقاف_كلمات": "meilisearch_fastapi.models.index.StopWords",
    "ميليسيرتش_فاستابي_موديلس_فهرس_إيقاف_كلمات_ويث_UID": "meilisearch_fastapi.models.index.StopWordsWithUID",
    "ميليسيرتش_فاستابي_موديلس_فهرس_بريماري_مفتاح": "meilisearch_fastapi.models.index.PrimaryKey",
    "ميليسيرتش_فاستابي_موديلس_فهرس_تيبو_توليرانك": "meilisearch_fastapi.models.index.TypoTolerance",
    "ميليسيرتش_فاستابي_موديلس_فهرس_تيبو_توليرانك_ويث_UID": "meilisearch_fastapi.models.index.TypoToleranceWithUID",
    "ميليسيرتش_فاستابي_موديلس_فهرس_ديسبليد_اتريبوتيس": "meilisearch_fastapi.models.index.DisplayedAttributes",
    "ميليسيرتش_فاستابي_موديلس_فهرس_ديسبليد_اتريبوتيس_UID": "meilisearch_fastapi.models.index.DisplayedAttributesUID",
    "ميليسيرتش_فاستابي_موديلس_فهرس_رانكينج_روليس": "meilisearch_fastapi.models.index.RankingRules",
    "ميليسيرتش_فاستابي_موديلس_فهرس_رانكينج_روليس_ويث_UID": "meilisearch_fastapi.models.index.RankingRulesWithUID",
    "ميليسيرتش_فاستابي_موديلس_فهرس_سورتابل_اتريبوتيس": "meilisearch_fastapi.models.index.SortableAttributes",
    "ميليسيرتش_فاستابي_موديلس_فهرس_سورتابل_اتريبوتيس_ويث_UID": "meilisearch_fastapi.models.index.SortableAttributesWithUID",
    "ميليسيرتش_فاستابي_موديلس_فهرس_سيرتشابل_اتريبوتيس": "meilisearch_fastapi.models.index.SearchableAttributes",
    "ميليسيرتش_فاستابي_موديلس_فهرس_سيرتشابل_اتريبوتيس_ويث_UID": "meilisearch_fastapi.models.index.SearchableAttributesWithUID",
    "ميليسيرتش_فاستابي_موديلس_فهرس_سينونيمس": "meilisearch_fastapi.models.index.Synonyms",
    "ميليسيرتش_فاستابي_موديلس_فهرس_سينونيمس_ويث_UID": "meilisearch_fastapi.models.index.SynonymsWithUID",
    "ميليسيرتش_فاستابي_موديلس_فهرس_فاسيتينج_ويث_UID": "meilisearch_fastapi.models.index.FacetingWithUID",
    "ميليسيرتش_فاستابي_موديلس_فهرس_فهرس_حدّث": "meilisearch_fastapi.models.index.IndexUpdate",
    "ميليسيرتش_فاستابي_موديلس_فهرس_فيلتيرابل_اتريبوتيس": "meilisearch_fastapi.models.index.FilterableAttributes",
    "ميليسيرتش_فاستابي_موديلس_فهرس_فيلتيرابل_اتريبوتيس_ويث_UID": "meilisearch_fastapi.models.index.FilterableAttributesWithUID",
    "ميليسيرتش_فاستابي_موديلس_فهرس_مميز_اتريبوت": "meilisearch_fastapi.models.index.DistinctAttribute",
    "ميليسيرتش_فاستابي_موديلس_فهرس_مميز_اتريبوت_ويث_UID": "meilisearch_fastapi.models.index.DistinctAttributeWithUID",
}

MEILISEARCH_FASTAPI_CONSTS = {
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_HTTP_202_اكسيبتيد": "meilisearch_fastapi.routes.index_routes.HTTP_202_ACCEPTED",
    "ميليسيرتش_فاستابي_راوتيس_فهرس_راوتيس_HTTP_204_NO_كونتينت": "meilisearch_fastapi.routes.index_routes.HTTP_204_NO_CONTENT",
}

IMPORT_MODULES = ['meilisearch_fastapi', 'meilisearch_fastapi.models.document_info', 'meilisearch_fastapi.models.index', 'meilisearch_fastapi.models.search_parameters', 'meilisearch_fastapi.models.settings', 'meilisearch_fastapi.models.tenant_token', 'meilisearch_fastapi.routes.document_routes', 'meilisearch_fastapi.routes.index_routes', 'meilisearch_fastapi.routes.search_routes', 'meilisearch_fastapi.routes.settings_routes']
IMPORT_CHECK = r"(?<![\w.])(?:meilisearch_fastapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MEILISEARCH_FASTAPI_HELP = [
    "# meilisearch_fastapi - مكتبة meilisearch_fastapi للغة APL",
]

_MEILISEARCH_FASTAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _meilisearch_fastapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MEILISEARCH_FASTAPI_CONSTS:
        return MEILISEARCH_FASTAPI_CONSTS[word]
    if word in MEILISEARCH_FASTAPI_FUNCS:
        return MEILISEARCH_FASTAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MEILISEARCH_FASTAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MEILISEARCH_FASTAPI_TOKEN.sub(_meilisearch_fastapi_replace, text)
