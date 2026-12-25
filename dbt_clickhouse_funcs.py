"""مولّد تلقائياً — مكتبة dbt_clickhouse لـ APL.

مكتبة dbt_clickhouse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dbt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DBT_CLICKHOUSE_FUNCS = {
    "مكتبة_ادابتيرس_كليكهاوس_دبكلينت_تش_ريتريابل_استثناء": "dbt.adapters.clickhouse.dbclient.ChRetryableException",
    "مكتبة_ادابتيرس_كليكهاوس_دبكلينت_تش_كلينت_غلاف": "dbt.adapters.clickhouse.dbclient.ChClientWrapper",
    "مكتبة_ادابتيرس_كليكهاوس_دبكلينت_تش_كلينت_غلاف_أغلق": "dbt.adapters.clickhouse.dbclient.ChClientWrapper.close",
    "مكتبة_ادابتيرس_كليكهاوس_دبكلينت_تش_كلينت_غلاف_جلب_تش_سيتينج": "dbt.adapters.clickhouse.dbclient.ChClientWrapper.get_ch_setting",
    "مكتبة_ادابتيرس_كليكهاوس_دبكلينت_تش_كلينت_غلاف_حدّث_موديل_سيتينجس": "dbt.adapters.clickhouse.dbclient.ChClientWrapper.update_model_settings",
    "مكتبة_ادابتيرس_كليكهاوس_دبكلينت_تش_كلينت_غلاف_داتاباس_دروبيد": "dbt.adapters.clickhouse.dbclient.ChClientWrapper.database_dropped",
    "مكتبة_ادابتيرس_كليكهاوس_دبكلينت_تش_كلينت_غلاف_كولومنس_ين_كويري": "dbt.adapters.clickhouse.dbclient.ChClientWrapper.columns_in_query",
    "مكتبة_ادابتيرس_كليكهاوس_دبكلينت_تش_كلينت_غلاف_كوماند": "dbt.adapters.clickhouse.dbclient.ChClientWrapper.command",
    "مكتبة_ادابتيرس_كليكهاوس_دبكلينت_تش_كلينت_غلاف_كويري": "dbt.adapters.clickhouse.dbclient.ChClientWrapper.query",
    "مكتبة_ادابتيرس_كليكهاوس_دبكلينت_جلب_دب_كلينت": "dbt.adapters.clickhouse.dbclient.get_db_client",
    "مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_دوت_سيباراتيد": "dbt.adapters.clickhouse.cache.dot_separated",
    "مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_ريفيرينك_مفتاح": "dbt.adapters.clickhouse.cache.ReferenceKey",
    "مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_كليك_هاوس_ريلاتيونس_ذاكرة_مؤقتة": "dbt.adapters.clickhouse.cache.ClickHouseRelationsCache",
    "مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_كليك_هاوس_ريلاتيونس_ذاكرة_مؤقتة_أسقط": "dbt.adapters.clickhouse.cache.ClickHouseRelationsCache.drop",
    "مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_كليك_هاوس_ريلاتيونس_ذاكرة_مؤقتة_أسقط_ستشيما": "dbt.adapters.clickhouse.cache.ClickHouseRelationsCache.drop_schema",
    "مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_كليك_هاوس_ريلاتيونس_ذاكرة_مؤقتة_أضف": "dbt.adapters.clickhouse.cache.ClickHouseRelationsCache.add",
    "مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_كليك_هاوس_ريلاتيونس_ذاكرة_مؤقتة_أضف_ستشيما": "dbt.adapters.clickhouse.cache.ClickHouseRelationsCache.add_schema",
    "مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_كليك_هاوس_ريلاتيونس_ذاكرة_مؤقتة_امسح": "dbt.adapters.clickhouse.cache.ClickHouseRelationsCache.clear",
    "مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_كليك_هاوس_ريلاتيونس_ذاكرة_مؤقتة_جلب_ريلاتيونس": "dbt.adapters.clickhouse.cache.ClickHouseRelationsCache.get_relations",
    "مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_كليك_هاوس_ريلاتيونس_ذاكرة_مؤقتة_حدّث_ستشيماس": "dbt.adapters.clickhouse.cache.ClickHouseRelationsCache.update_schemas",
    "مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_كليك_هاوس_ريلاتيونس_ذاكرة_مؤقتة_رينام": "dbt.adapters.clickhouse.cache.ClickHouseRelationsCache.rename",
    "مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_كليك_هاوس_ريلاتيونس_ذاكرة_مؤقتة_فرّغ_جراف": "dbt.adapters.clickhouse.cache.ClickHouseRelationsCache.dump_graph",
    "مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_مخزّن_ريلاتيون": "dbt.adapters.clickhouse.cache.CachedRelation",
    "مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_مخزّن_ريلاتيون_أضف_ريفيرينك": "dbt.adapters.clickhouse.cache.CachedRelation.add_reference",
    "مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_مخزّن_ريلاتيون_ريليس_ريفيرينسيس": "dbt.adapters.clickhouse.cache.CachedRelation.release_references",
    "مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_مخزّن_ريلاتيون_رينام": "dbt.adapters.clickhouse.cache.CachedRelation.rename",
    "مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_مخزّن_ريلاتيون_رينام_مفتاح": "dbt.adapters.clickhouse.cache.CachedRelation.rename_key",
    "مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_مخزّن_ريلاتيون_فرّغ_جراف_ينتري": "dbt.adapters.clickhouse.cache.CachedRelation.dump_graph_entry",
    "مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_مخزّن_ريلاتيون_كوليكت_كونسيكوينسيس": "dbt.adapters.clickhouse.cache.CachedRelation.collect_consequences",
    "مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_مخزّن_ريلاتيون_مفتاح": "dbt.adapters.clickhouse.cache.CachedRelation.key",
    "مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_مخزّن_ريلاتيون_هل_ريفيرينسيد_حسب": "dbt.adapters.clickhouse.cache.CachedRelation.is_referenced_by",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_تضمين_بوليسي": "dbt.adapters.clickhouse.relation.ClickHouseIncludePolicy",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_تضمين_بوليسي_إلى_قاموس": "dbt.adapters.clickhouse.relation.ClickHouseIncludePolicy.to_dict",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_تضمين_بوليسي_إلى_مسجباك": "dbt.adapters.clickhouse.relation.ClickHouseIncludePolicy.to_msgpack",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_تضمين_بوليسي_فروم_قاموس": "dbt.adapters.clickhouse.relation.ClickHouseIncludePolicy.from_dict",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_تضمين_بوليسي_فروم_مسجباك": "dbt.adapters.clickhouse.relation.ClickHouseIncludePolicy.from_msgpack",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون": "dbt.adapters.clickhouse.relation.ClickHouseRelation",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_إلى_قاموس": "dbt.adapters.clickhouse.relation.ClickHouseRelation.to_dict",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_إلى_مسجباك": "dbt.adapters.clickhouse.relation.ClickHouseRelation.to_msgpack",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_إنشاء_فروم": "dbt.adapters.clickhouse.relation.ClickHouseRelation.create_from",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_جلب_عند_كلوستير": "dbt.adapters.clickhouse.relation.ClickHouseRelation.get_on_cluster",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_ديريفاتيف": "dbt.adapters.clickhouse.relation.ClickHouseRelation.derivative",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_ريندير": "dbt.adapters.clickhouse.relation.ClickHouseRelation.render",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_ريندير_يفينت_وقت_صفّي": "dbt.adapters.clickhouse.relation.ClickHouseRelation.render_event_time_filter",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_فروم_قاموس": "dbt.adapters.clickhouse.relation.ClickHouseRelation.from_dict",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_فروم_مسجباك": "dbt.adapters.clickhouse.relation.ClickHouseRelation.from_msgpack",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_مطابقات": "dbt.adapters.clickhouse.relation.ClickHouseRelation.matches",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_نوع": "dbt.adapters.clickhouse.relation.ClickHouseRelationType",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_كوت_بوليسي": "dbt.adapters.clickhouse.relation.ClickHouseQuotePolicy",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_كوت_بوليسي_إلى_قاموس": "dbt.adapters.clickhouse.relation.ClickHouseQuotePolicy.to_dict",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_كوت_بوليسي_إلى_مسجباك": "dbt.adapters.clickhouse.relation.ClickHouseQuotePolicy.to_msgpack",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_كوت_بوليسي_فروم_قاموس": "dbt.adapters.clickhouse.relation.ClickHouseQuotePolicy.from_dict",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_كوت_بوليسي_فروم_مسجباك": "dbt.adapters.clickhouse.relation.ClickHouseQuotePolicy.from_msgpack",
    "مكتبة_ادابتيرس_كليكهاوس_كريدينتيالس_كليك_هاوس_كريدينتيالس": "dbt.adapters.clickhouse.credentials.ClickHouseCredentials",
    "مكتبة_ادابتيرس_كليكهاوس_كريدينتيالس_كليك_هاوس_كريدينتيالس_إلى_قاموس": "dbt.adapters.clickhouse.credentials.ClickHouseCredentials.to_dict",
    "مكتبة_ادابتيرس_كليكهاوس_كريدينتيالس_كليك_هاوس_كريدينتيالس_إلى_مسجباك": "dbt.adapters.clickhouse.credentials.ClickHouseCredentials.to_msgpack",
    "مكتبة_ادابتيرس_كليكهاوس_كريدينتيالس_كليك_هاوس_كريدينتيالس_فروم_قاموس": "dbt.adapters.clickhouse.credentials.ClickHouseCredentials.from_dict",
    "مكتبة_ادابتيرس_كليكهاوس_كريدينتيالس_كليك_هاوس_كريدينتيالس_فروم_مسجباك": "dbt.adapters.clickhouse.credentials.ClickHouseCredentials.from_msgpack",
    "مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن": "dbt.adapters.clickhouse.column.ClickHouseColumn",
    "مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_تشانجيس": "dbt.adapters.clickhouse.column.ClickHouseColumnChanges",
    "مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_فيكسيدسترينج_نوع": "dbt.adapters.clickhouse.column.ClickHouseColumn.fixedstring_type",
    "مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_كان_يكسباند_إلى": "dbt.adapters.clickhouse.column.ClickHouseColumn.can_expand_to",
    "مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_ليتيرال": "dbt.adapters.clickhouse.column.ClickHouseColumn.literal",
    "مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_نص_حجم": "dbt.adapters.clickhouse.column.ClickHouseColumn.string_size",
    "مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_نص_نوع": "dbt.adapters.clickhouse.column.ClickHouseColumn.string_type",
    "مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_نوميريك_نوع": "dbt.adapters.clickhouse.column.ClickHouseColumn.numeric_type",
    "مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_نيستيد_نوع": "dbt.adapters.clickhouse.column.ClickHouseColumn.nested_type",
    "مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_هل_ثابت_نص": "dbt.adapters.clickhouse.column.ClickHouseColumn.is_fixed_string",
    "مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_هل_عشري": "dbt.adapters.clickhouse.column.ClickHouseColumn.is_float",
    "مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_هل_نص": "dbt.adapters.clickhouse.column.ClickHouseColumn.is_string",
    "مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_هل_نوميريك": "dbt.adapters.clickhouse.column.ClickHouseColumn.is_numeric",
    "مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_هل_ينتيجير": "dbt.adapters.clickhouse.column.ClickHouseColumn.is_integer",
    "مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير": "dbt.adapters.clickhouse.connections.ClickHouseConnectionManager",
    "مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_أضف_كويري": "dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.add_query",
    "مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_استثناء_هاندلير": "dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.exception_handler",
    "مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_افتح": "dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.open",
    "مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_بداية": "dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.begin",
    "مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_بيانات_نوع_كود_إلى_اسم": "dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.data_type_code_to_name",
    "مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_جلب_تابل_فروم_ريسبونس": "dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.get_table_from_response",
    "مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_جلب_ريسبونس": "dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.get_response",
    "مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_جلب_ستاتوس": "dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.get_status",
    "مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_جلب_كريدينتيالس": "dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.get_credentials",
    "مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_ريليس": "dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.release",
    "مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_كانسيل": "dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.cancel",
    "مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_كوميت": "dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.commit",
    "مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_يكسيكوت": "dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.execute",
    "مكتبة_ادابتيرس_كليكهاوس_كويري_كوت_يدينتيفير": "dbt.adapters.clickhouse.query.quote_identifier",
    "مكتبة_ادابتيرس_كليكهاوس_كويري_يسكاب_نص": "dbt.adapters.clickhouse.query.escape_str",
    "مكتبة_ادابتيرس_كليكهاوس_ناتيفيكلينت_تش_ناتيف_كلينت": "dbt.adapters.clickhouse.nativeclient.ChNativeClient",
    "مكتبة_ادابتيرس_كليكهاوس_ناتيفيكلينت_تش_ناتيف_كلينت_أغلق": "dbt.adapters.clickhouse.nativeclient.ChNativeClient.close",
    "مكتبة_ادابتيرس_كليكهاوس_ناتيفيكلينت_تش_ناتيف_كلينت_جلب_تش_سيتينج": "dbt.adapters.clickhouse.nativeclient.ChNativeClient.get_ch_setting",
    "مكتبة_ادابتيرس_كليكهاوس_ناتيفيكلينت_تش_ناتيف_كلينت_كولومنس_ين_كويري": "dbt.adapters.clickhouse.nativeclient.ChNativeClient.columns_in_query",
    "مكتبة_ادابتيرس_كليكهاوس_ناتيفيكلينت_تش_ناتيف_كلينت_كوماند": "dbt.adapters.clickhouse.nativeclient.ChNativeClient.command",
    "مكتبة_ادابتيرس_كليكهاوس_ناتيفيكلينت_تش_ناتيف_كلينت_كويري": "dbt.adapters.clickhouse.nativeclient.ChNativeClient.query",
    "مكتبة_ادابتيرس_كليكهاوس_ناتيفيكلينت_ناتيف_كلينت_نتيجة": "dbt.adapters.clickhouse.nativeclient.NativeClientResult",
    "مكتبة_ادابتيرس_كليكهاوس_هتبكلينت_تش_هتب_كلينت": "dbt.adapters.clickhouse.httpclient.ChHttpClient",
    "مكتبة_ادابتيرس_كليكهاوس_هتبكلينت_تش_هتب_كلينت_أغلق": "dbt.adapters.clickhouse.httpclient.ChHttpClient.close",
    "مكتبة_ادابتيرس_كليكهاوس_هتبكلينت_تش_هتب_كلينت_جلب_تش_سيتينج": "dbt.adapters.clickhouse.httpclient.ChHttpClient.get_ch_setting",
    "مكتبة_ادابتيرس_كليكهاوس_هتبكلينت_تش_هتب_كلينت_داتاباس_دروبيد": "dbt.adapters.clickhouse.httpclient.ChHttpClient.database_dropped",
    "مكتبة_ادابتيرس_كليكهاوس_هتبكلينت_تش_هتب_كلينت_كولومنس_ين_كويري": "dbt.adapters.clickhouse.httpclient.ChHttpClient.columns_in_query",
    "مكتبة_ادابتيرس_كليكهاوس_هتبكلينت_تش_هتب_كلينت_كوماند": "dbt.adapters.clickhouse.httpclient.ChHttpClient.command",
    "مكتبة_ادابتيرس_كليكهاوس_هتبكلينت_تش_هتب_كلينت_كويري": "dbt.adapters.clickhouse.httpclient.ChHttpClient.query",
    "مكتبة_ادابتيرس_كليكهاوس_وتيل_إعادة_محاولة_عند_داتاباس_خطأ": "dbt.adapters.clickhouse.util.retry_on_database_error",
    "مكتبة_ادابتيرس_كليكهاوس_وتيل_كومبار_فيرسيونس": "dbt.adapters.clickhouse.util.compare_versions",
    "مكتبة_ادابتيرس_كليكهاوس_وتيل_هيد_ستاك_تراك": "dbt.adapters.clickhouse.util.hide_stack_trace",
    "مكتبة_ادابتيرس_كليكهاوس_وتيل_ينجين_كان_اتوميك_يكستشانج": "dbt.adapters.clickhouse.util.engine_can_atomic_exchange",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_إعداد": "dbt.adapters.clickhouse.impl.ClickHouseConfig",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_إعداد_إلى_قاموس": "dbt.adapters.clickhouse.impl.ClickHouseConfig.to_dict",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_إعداد_إلى_مسجباك": "dbt.adapters.clickhouse.impl.ClickHouseConfig.to_msgpack",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_إعداد_فروم_قاموس": "dbt.adapters.clickhouse.impl.ClickHouseConfig.from_dict",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_إعداد_فروم_مسجباك": "dbt.adapters.clickhouse.impl.ClickHouseConfig.from_msgpack",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير": "dbt.adapters.clickhouse.impl.ClickHouseAdapter",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_أسقط_ستشيما": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.drop_schema",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_تاريخ_فونكتيون": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.date_function",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_تشيك_ينكريمينتال_ستشيما_تشانجيس": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.check_incremental_schema_changes",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_تش_داتاباس": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_ch_database",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_روس_ديفيرينت_سقل": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_rows_different_sql",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_ريلاتيون": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_relation",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_فيلتيريد_كاتالوج": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_filtered_catalog",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_كاتالوج": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_catalog",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_كريدينتيالس": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_credentials",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_كسف_بيانات": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_csv_data",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_كليكهاوس_كلوستير_اسم": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_clickhouse_cluster_name",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_كليكهاوس_لوكال_دب_بريفيكس": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_clickhouse_local_db_prefix",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_كليكهاوس_لوكال_سوفيكس": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_clickhouse_local_suffix",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_كولومن_ستشيما_فروم_كويري": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_column_schema_from_query",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_موديل_سيتينجس": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_model_settings",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_موديل_كويري_سيتينجس": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_model_query_settings",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_حدّث_كولومن_سقل": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.update_column_sql",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_ريندير_راو_كولومنس_كونسترينتس": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.render_raw_columns_constraints",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_ريندير_موديل_كونسترينت": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.render_model_constraint",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_ريندير_يفينت_وقت_صفّي": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.render_event_time_filter",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_س_3_ساورك_كلاوس": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.s3source_clause",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_سوبورتس_اتوميك_يكستشانج": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.supports_atomic_exchange",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_شاولد_عند_كلوستير": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.should_on_cluster",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_شغّل_سقل_فور_تيستس": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.run_sql_for_tests",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_صفّي_سيتينجس_حسب_ينجين": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.filter_settings_by_engine",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_فاليدات_ينكريمينتال_ستراتيجي": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.validate_incremental_strategy",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_فورمات_كولومنس": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.format_columns",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_قائمة_ريلاتيونس_ويثاوت_كاتشينج": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.list_relations_without_caching",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_كالكولات_ينكريمينتال_ستراتيجي": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.calculate_incremental_strategy",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_كان_يكستشانج": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.can_exchange",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_كليكهاوس_دب_ينجين_كلاوس": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.clickhouse_db_engine_clause",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_كونفيرت_بولين_نوع": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.convert_boolean_type",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_كونفيرت_تاريخ_نوع": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.convert_date_type",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_كونفيرت_تاريخ_ووقت_نوع": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.convert_datetime_type",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_كونفيرت_رقم_نوع": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.convert_number_type",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_كونفيرت_نص_نوع": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.convert_text_type",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_كونفيرت_وقت_نوع": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.convert_time_type",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_هل_عند_ور_بعد_فيرسيون": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.is_at_or_after_version",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_هل_قبل_فيرسيون": "dbt.adapters.clickhouse.impl.ClickHouseAdapter.is_before_version",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_داتاباس": "dbt.adapters.clickhouse.impl.ClickHouseDatabase",
}

DBT_CLICKHOUSE_CONSTS = {
    "مكتبة_ادابتيرس_كليكهاوس_دبكلينت_DEDUP_نافذة_سيتينج": "dbt.adapters.clickhouse.dbclient.DEDUP_WINDOW_SETTING",
    "مكتبة_ادابتيرس_كليكهاوس_دبكلينت_ND_موتاتيون_سيتينج": "dbt.adapters.clickhouse.dbclient.ND_MUTATION_SETTING",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_NODE_TYPE_ساورك": "dbt.adapters.clickhouse.relation.NODE_TYPE_SOURCE",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_NODE_TYPE_فونكتيون": "dbt.adapters.clickhouse.relation.NODE_TYPE_FUNCTION",
    "مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_نوع_CTE": "dbt.adapters.clickhouse.relation.ClickHouseRelationType.CTE",
    "مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_TYPE_تشيكينج": "dbt.adapters.clickhouse.connections.TYPE_CHECKING",
    "مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_TYPE": "dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.TYPE",
    "مكتبة_ادابتيرس_كليكهاوس_كويري_BS": "dbt.adapters.clickhouse.query.BS",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_GET_كاتالوج_MACRO_NAME": "dbt.adapters.clickhouse.impl.GET_CATALOG_MACRO_NAME",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_ND_موتاتيون_سيتينج": "dbt.adapters.clickhouse.impl.ND_MUTATION_SETTING",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_TYPE_تشيكينج": "dbt.adapters.clickhouse.impl.TYPE_CHECKING",
    "مكتبة_ادابتيرس_كليكهاوس_يمبل_كولومنس_EQUAL_SQL": "dbt.adapters.clickhouse.impl.COLUMNS_EQUAL_SQL",
    "مكتبة_تضمين_كليكهاوس_باكاج_PATH": "dbt.include.clickhouse.PACKAGE_PATH",
}

IMPORT_MODULES = ['dbt.adapters.clickhouse.cache', 'dbt.adapters.clickhouse.column', 'dbt.adapters.clickhouse.connections', 'dbt.adapters.clickhouse.credentials', 'dbt.adapters.clickhouse.dbclient', 'dbt.adapters.clickhouse.httpclient', 'dbt.adapters.clickhouse.impl', 'dbt.adapters.clickhouse.nativeclient', 'dbt.adapters.clickhouse.query', 'dbt.adapters.clickhouse.relation', 'dbt.adapters.clickhouse.util', 'dbt.include.clickhouse']
IMPORT_CHECK = r"(?<![\w.])(?:dbt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DBT_CLICKHOUSE_HELP = [
    "# dbt_clickhouse - مكتبة dbt_clickhouse للغة APL",
]

_DBT_CLICKHOUSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dbt_clickhouse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DBT_CLICKHOUSE_CONSTS:
        return DBT_CLICKHOUSE_CONSTS[word]
    if word in DBT_CLICKHOUSE_FUNCS:
        return DBT_CLICKHOUSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DBT_CLICKHOUSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DBT_CLICKHOUSE_TOKEN.sub(_dbt_clickhouse_replace, text)
