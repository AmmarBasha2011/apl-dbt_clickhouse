Last updated: 2026-12-25

# مكتبة dbt_clickhouse للغة APL

مكتبة dbt_clickhouse للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dbt`.

## التثبيت

```
عمار مكتبة تحميل dbt_clickhouse
```

أو من داخل مشروعك:

```apl
استورد dbt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dbt`، فلازم تكون متسطبة:

```
pip install dbt-clickhouse
```

## الكلمات اللي بتضيفها

**165 عنصراً عربياً** (الدوال: 152، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_ادابتيرس_كليكهاوس_دبكلينت_تش_ريتريابل_استثناء` | `dbt.adapters.clickhouse.dbclient.ChRetryableException` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_دبكلينت_تش_كلينت_غلاف` | `dbt.adapters.clickhouse.dbclient.ChClientWrapper` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_دبكلينت_تش_كلينت_غلاف_أغلق` | `dbt.adapters.clickhouse.dbclient.ChClientWrapper.close` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_دبكلينت_تش_كلينت_غلاف_جلب_تش_سيتينج` | `dbt.adapters.clickhouse.dbclient.ChClientWrapper.get_ch_setting` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_دبكلينت_تش_كلينت_غلاف_حدّث_موديل_سيتينجس` | `dbt.adapters.clickhouse.dbclient.ChClientWrapper.update_model_settings` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_دبكلينت_تش_كلينت_غلاف_داتاباس_دروبيد` | `dbt.adapters.clickhouse.dbclient.ChClientWrapper.database_dropped` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_دبكلينت_تش_كلينت_غلاف_كولومنس_ين_كويري` | `dbt.adapters.clickhouse.dbclient.ChClientWrapper.columns_in_query` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_دبكلينت_تش_كلينت_غلاف_كوماند` | `dbt.adapters.clickhouse.dbclient.ChClientWrapper.command` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_دبكلينت_تش_كلينت_غلاف_كويري` | `dbt.adapters.clickhouse.dbclient.ChClientWrapper.query` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_دبكلينت_جلب_دب_كلينت` | `dbt.adapters.clickhouse.dbclient.get_db_client` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_دوت_سيباراتيد` | `dbt.adapters.clickhouse.cache.dot_separated` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_ريفيرينك_مفتاح` | `dbt.adapters.clickhouse.cache.ReferenceKey` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_كليك_هاوس_ريلاتيونس_ذاكرة_مؤقتة` | `dbt.adapters.clickhouse.cache.ClickHouseRelationsCache` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_كليك_هاوس_ريلاتيونس_ذاكرة_مؤقتة_أسقط` | `dbt.adapters.clickhouse.cache.ClickHouseRelationsCache.drop` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_كليك_هاوس_ريلاتيونس_ذاكرة_مؤقتة_أسقط_ستشيما` | `dbt.adapters.clickhouse.cache.ClickHouseRelationsCache.drop_schema` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_كليك_هاوس_ريلاتيونس_ذاكرة_مؤقتة_أضف` | `dbt.adapters.clickhouse.cache.ClickHouseRelationsCache.add` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_كليك_هاوس_ريلاتيونس_ذاكرة_مؤقتة_أضف_ستشيما` | `dbt.adapters.clickhouse.cache.ClickHouseRelationsCache.add_schema` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_كليك_هاوس_ريلاتيونس_ذاكرة_مؤقتة_امسح` | `dbt.adapters.clickhouse.cache.ClickHouseRelationsCache.clear` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_كليك_هاوس_ريلاتيونس_ذاكرة_مؤقتة_جلب_ريلاتيونس` | `dbt.adapters.clickhouse.cache.ClickHouseRelationsCache.get_relations` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_كليك_هاوس_ريلاتيونس_ذاكرة_مؤقتة_حدّث_ستشيماس` | `dbt.adapters.clickhouse.cache.ClickHouseRelationsCache.update_schemas` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_كليك_هاوس_ريلاتيونس_ذاكرة_مؤقتة_رينام` | `dbt.adapters.clickhouse.cache.ClickHouseRelationsCache.rename` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_كليك_هاوس_ريلاتيونس_ذاكرة_مؤقتة_فرّغ_جراف` | `dbt.adapters.clickhouse.cache.ClickHouseRelationsCache.dump_graph` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_مخزّن_ريلاتيون` | `dbt.adapters.clickhouse.cache.CachedRelation` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_مخزّن_ريلاتيون_أضف_ريفيرينك` | `dbt.adapters.clickhouse.cache.CachedRelation.add_reference` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_مخزّن_ريلاتيون_ريليس_ريفيرينسيس` | `dbt.adapters.clickhouse.cache.CachedRelation.release_references` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_مخزّن_ريلاتيون_رينام` | `dbt.adapters.clickhouse.cache.CachedRelation.rename` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_مخزّن_ريلاتيون_رينام_مفتاح` | `dbt.adapters.clickhouse.cache.CachedRelation.rename_key` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_مخزّن_ريلاتيون_فرّغ_جراف_ينتري` | `dbt.adapters.clickhouse.cache.CachedRelation.dump_graph_entry` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_مخزّن_ريلاتيون_كوليكت_كونسيكوينسيس` | `dbt.adapters.clickhouse.cache.CachedRelation.collect_consequences` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_مخزّن_ريلاتيون_مفتاح` | `dbt.adapters.clickhouse.cache.CachedRelation.key` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ذاكرة_مؤقتة_مخزّن_ريلاتيون_هل_ريفيرينسيد_حسب` | `dbt.adapters.clickhouse.cache.CachedRelation.is_referenced_by` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_تضمين_بوليسي` | `dbt.adapters.clickhouse.relation.ClickHouseIncludePolicy` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_تضمين_بوليسي_إلى_قاموس` | `dbt.adapters.clickhouse.relation.ClickHouseIncludePolicy.to_dict` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_تضمين_بوليسي_إلى_مسجباك` | `dbt.adapters.clickhouse.relation.ClickHouseIncludePolicy.to_msgpack` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_تضمين_بوليسي_فروم_قاموس` | `dbt.adapters.clickhouse.relation.ClickHouseIncludePolicy.from_dict` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_تضمين_بوليسي_فروم_مسجباك` | `dbt.adapters.clickhouse.relation.ClickHouseIncludePolicy.from_msgpack` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون` | `dbt.adapters.clickhouse.relation.ClickHouseRelation` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_إلى_قاموس` | `dbt.adapters.clickhouse.relation.ClickHouseRelation.to_dict` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_إلى_مسجباك` | `dbt.adapters.clickhouse.relation.ClickHouseRelation.to_msgpack` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_إنشاء_فروم` | `dbt.adapters.clickhouse.relation.ClickHouseRelation.create_from` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_جلب_عند_كلوستير` | `dbt.adapters.clickhouse.relation.ClickHouseRelation.get_on_cluster` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_ديريفاتيف` | `dbt.adapters.clickhouse.relation.ClickHouseRelation.derivative` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_ريندير` | `dbt.adapters.clickhouse.relation.ClickHouseRelation.render` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_ريندير_يفينت_وقت_صفّي` | `dbt.adapters.clickhouse.relation.ClickHouseRelation.render_event_time_filter` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_فروم_قاموس` | `dbt.adapters.clickhouse.relation.ClickHouseRelation.from_dict` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_فروم_مسجباك` | `dbt.adapters.clickhouse.relation.ClickHouseRelation.from_msgpack` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_مطابقات` | `dbt.adapters.clickhouse.relation.ClickHouseRelation.matches` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_نوع` | `dbt.adapters.clickhouse.relation.ClickHouseRelationType` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_كوت_بوليسي` | `dbt.adapters.clickhouse.relation.ClickHouseQuotePolicy` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_كوت_بوليسي_إلى_قاموس` | `dbt.adapters.clickhouse.relation.ClickHouseQuotePolicy.to_dict` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_كوت_بوليسي_إلى_مسجباك` | `dbt.adapters.clickhouse.relation.ClickHouseQuotePolicy.to_msgpack` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_كوت_بوليسي_فروم_قاموس` | `dbt.adapters.clickhouse.relation.ClickHouseQuotePolicy.from_dict` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_كوت_بوليسي_فروم_مسجباك` | `dbt.adapters.clickhouse.relation.ClickHouseQuotePolicy.from_msgpack` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كريدينتيالس_كليك_هاوس_كريدينتيالس` | `dbt.adapters.clickhouse.credentials.ClickHouseCredentials` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كريدينتيالس_كليك_هاوس_كريدينتيالس_إلى_قاموس` | `dbt.adapters.clickhouse.credentials.ClickHouseCredentials.to_dict` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كريدينتيالس_كليك_هاوس_كريدينتيالس_إلى_مسجباك` | `dbt.adapters.clickhouse.credentials.ClickHouseCredentials.to_msgpack` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كريدينتيالس_كليك_هاوس_كريدينتيالس_فروم_قاموس` | `dbt.adapters.clickhouse.credentials.ClickHouseCredentials.from_dict` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كريدينتيالس_كليك_هاوس_كريدينتيالس_فروم_مسجباك` | `dbt.adapters.clickhouse.credentials.ClickHouseCredentials.from_msgpack` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن` | `dbt.adapters.clickhouse.column.ClickHouseColumn` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_تشانجيس` | `dbt.adapters.clickhouse.column.ClickHouseColumnChanges` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_فيكسيدسترينج_نوع` | `dbt.adapters.clickhouse.column.ClickHouseColumn.fixedstring_type` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_كان_يكسباند_إلى` | `dbt.adapters.clickhouse.column.ClickHouseColumn.can_expand_to` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_ليتيرال` | `dbt.adapters.clickhouse.column.ClickHouseColumn.literal` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_نص_حجم` | `dbt.adapters.clickhouse.column.ClickHouseColumn.string_size` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_نص_نوع` | `dbt.adapters.clickhouse.column.ClickHouseColumn.string_type` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_نوميريك_نوع` | `dbt.adapters.clickhouse.column.ClickHouseColumn.numeric_type` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_نيستيد_نوع` | `dbt.adapters.clickhouse.column.ClickHouseColumn.nested_type` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_هل_ثابت_نص` | `dbt.adapters.clickhouse.column.ClickHouseColumn.is_fixed_string` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_هل_عشري` | `dbt.adapters.clickhouse.column.ClickHouseColumn.is_float` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_هل_نص` | `dbt.adapters.clickhouse.column.ClickHouseColumn.is_string` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_هل_نوميريك` | `dbt.adapters.clickhouse.column.ClickHouseColumn.is_numeric` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كولومن_كليك_هاوس_كولومن_هل_ينتيجير` | `dbt.adapters.clickhouse.column.ClickHouseColumn.is_integer` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير` | `dbt.adapters.clickhouse.connections.ClickHouseConnectionManager` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_أضف_كويري` | `dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.add_query` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_استثناء_هاندلير` | `dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.exception_handler` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_افتح` | `dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.open` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_بداية` | `dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.begin` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_بيانات_نوع_كود_إلى_اسم` | `dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.data_type_code_to_name` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_جلب_تابل_فروم_ريسبونس` | `dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.get_table_from_response` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_جلب_ريسبونس` | `dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.get_response` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_جلب_ستاتوس` | `dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.get_status` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_جلب_كريدينتيالس` | `dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.get_credentials` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_ريليس` | `dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.release` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_كانسيل` | `dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.cancel` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_كوميت` | `dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.commit` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_يكسيكوت` | `dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.execute` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كويري_كوت_يدينتيفير` | `dbt.adapters.clickhouse.query.quote_identifier` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_كويري_يسكاب_نص` | `dbt.adapters.clickhouse.query.escape_str` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ناتيفيكلينت_تش_ناتيف_كلينت` | `dbt.adapters.clickhouse.nativeclient.ChNativeClient` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ناتيفيكلينت_تش_ناتيف_كلينت_أغلق` | `dbt.adapters.clickhouse.nativeclient.ChNativeClient.close` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ناتيفيكلينت_تش_ناتيف_كلينت_جلب_تش_سيتينج` | `dbt.adapters.clickhouse.nativeclient.ChNativeClient.get_ch_setting` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ناتيفيكلينت_تش_ناتيف_كلينت_كولومنس_ين_كويري` | `dbt.adapters.clickhouse.nativeclient.ChNativeClient.columns_in_query` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ناتيفيكلينت_تش_ناتيف_كلينت_كوماند` | `dbt.adapters.clickhouse.nativeclient.ChNativeClient.command` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ناتيفيكلينت_تش_ناتيف_كلينت_كويري` | `dbt.adapters.clickhouse.nativeclient.ChNativeClient.query` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_ناتيفيكلينت_ناتيف_كلينت_نتيجة` | `dbt.adapters.clickhouse.nativeclient.NativeClientResult` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_هتبكلينت_تش_هتب_كلينت` | `dbt.adapters.clickhouse.httpclient.ChHttpClient` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_هتبكلينت_تش_هتب_كلينت_أغلق` | `dbt.adapters.clickhouse.httpclient.ChHttpClient.close` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_هتبكلينت_تش_هتب_كلينت_جلب_تش_سيتينج` | `dbt.adapters.clickhouse.httpclient.ChHttpClient.get_ch_setting` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_هتبكلينت_تش_هتب_كلينت_داتاباس_دروبيد` | `dbt.adapters.clickhouse.httpclient.ChHttpClient.database_dropped` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_هتبكلينت_تش_هتب_كلينت_كولومنس_ين_كويري` | `dbt.adapters.clickhouse.httpclient.ChHttpClient.columns_in_query` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_هتبكلينت_تش_هتب_كلينت_كوماند` | `dbt.adapters.clickhouse.httpclient.ChHttpClient.command` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_هتبكلينت_تش_هتب_كلينت_كويري` | `dbt.adapters.clickhouse.httpclient.ChHttpClient.query` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_وتيل_إعادة_محاولة_عند_داتاباس_خطأ` | `dbt.adapters.clickhouse.util.retry_on_database_error` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_وتيل_كومبار_فيرسيونس` | `dbt.adapters.clickhouse.util.compare_versions` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_وتيل_هيد_ستاك_تراك` | `dbt.adapters.clickhouse.util.hide_stack_trace` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_وتيل_ينجين_كان_اتوميك_يكستشانج` | `dbt.adapters.clickhouse.util.engine_can_atomic_exchange` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_إعداد` | `dbt.adapters.clickhouse.impl.ClickHouseConfig` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_إعداد_إلى_قاموس` | `dbt.adapters.clickhouse.impl.ClickHouseConfig.to_dict` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_إعداد_إلى_مسجباك` | `dbt.adapters.clickhouse.impl.ClickHouseConfig.to_msgpack` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_إعداد_فروم_قاموس` | `dbt.adapters.clickhouse.impl.ClickHouseConfig.from_dict` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_إعداد_فروم_مسجباك` | `dbt.adapters.clickhouse.impl.ClickHouseConfig.from_msgpack` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_أسقط_ستشيما` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.drop_schema` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_تاريخ_فونكتيون` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.date_function` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_تشيك_ينكريمينتال_ستشيما_تشانجيس` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.check_incremental_schema_changes` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_تش_داتاباس` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_ch_database` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_روس_ديفيرينت_سقل` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_rows_different_sql` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_ريلاتيون` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_relation` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_فيلتيريد_كاتالوج` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_filtered_catalog` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_كاتالوج` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_catalog` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_كريدينتيالس` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_credentials` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_كسف_بيانات` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_csv_data` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_كليكهاوس_كلوستير_اسم` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_clickhouse_cluster_name` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_كليكهاوس_لوكال_دب_بريفيكس` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_clickhouse_local_db_prefix` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_كليكهاوس_لوكال_سوفيكس` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_clickhouse_local_suffix` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_كولومن_ستشيما_فروم_كويري` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_column_schema_from_query` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_موديل_سيتينجس` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_model_settings` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_جلب_موديل_كويري_سيتينجس` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.get_model_query_settings` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_حدّث_كولومن_سقل` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.update_column_sql` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_ريندير_راو_كولومنس_كونسترينتس` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.render_raw_columns_constraints` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_ريندير_موديل_كونسترينت` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.render_model_constraint` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_ريندير_يفينت_وقت_صفّي` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.render_event_time_filter` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_س_3_ساورك_كلاوس` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.s3source_clause` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_سوبورتس_اتوميك_يكستشانج` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.supports_atomic_exchange` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_شاولد_عند_كلوستير` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.should_on_cluster` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_شغّل_سقل_فور_تيستس` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.run_sql_for_tests` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_صفّي_سيتينجس_حسب_ينجين` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.filter_settings_by_engine` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_فاليدات_ينكريمينتال_ستراتيجي` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.validate_incremental_strategy` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_فورمات_كولومنس` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.format_columns` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_قائمة_ريلاتيونس_ويثاوت_كاتشينج` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.list_relations_without_caching` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_كالكولات_ينكريمينتال_ستراتيجي` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.calculate_incremental_strategy` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_كان_يكستشانج` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.can_exchange` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_كليكهاوس_دب_ينجين_كلاوس` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.clickhouse_db_engine_clause` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_كونفيرت_بولين_نوع` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.convert_boolean_type` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_كونفيرت_تاريخ_نوع` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.convert_date_type` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_كونفيرت_تاريخ_ووقت_نوع` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.convert_datetime_type` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_كونفيرت_رقم_نوع` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.convert_number_type` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_كونفيرت_نص_نوع` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.convert_text_type` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_كونفيرت_وقت_نوع` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.convert_time_type` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_هل_عند_ور_بعد_فيرسيون` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.is_at_or_after_version` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_ادابتير_هل_قبل_فيرسيون` | `dbt.adapters.clickhouse.impl.ClickHouseAdapter.is_before_version` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كليك_هاوس_داتاباس` | `dbt.adapters.clickhouse.impl.ClickHouseDatabase` | دالة |
| `مكتبة_ادابتيرس_كليكهاوس_دبكلينت_DEDUP_نافذة_سيتينج` | `dbt.adapters.clickhouse.dbclient.DEDUP_WINDOW_SETTING` | ثابت |
| `مكتبة_ادابتيرس_كليكهاوس_دبكلينت_ND_موتاتيون_سيتينج` | `dbt.adapters.clickhouse.dbclient.ND_MUTATION_SETTING` | ثابت |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_NODE_TYPE_ساورك` | `dbt.adapters.clickhouse.relation.NODE_TYPE_SOURCE` | ثابت |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_NODE_TYPE_فونكتيون` | `dbt.adapters.clickhouse.relation.NODE_TYPE_FUNCTION` | ثابت |
| `مكتبة_ادابتيرس_كليكهاوس_ريلاتيون_كليك_هاوس_ريلاتيون_نوع_CTE` | `dbt.adapters.clickhouse.relation.ClickHouseRelationType.CTE` | ثابت |
| `مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_TYPE_تشيكينج` | `dbt.adapters.clickhouse.connections.TYPE_CHECKING` | ثابت |
| `مكتبة_ادابتيرس_كليكهاوس_كونيكتيونس_كليك_هاوس_كونيكتيون_ماناجير_TYPE` | `dbt.adapters.clickhouse.connections.ClickHouseConnectionManager.TYPE` | ثابت |
| `مكتبة_ادابتيرس_كليكهاوس_كويري_BS` | `dbt.adapters.clickhouse.query.BS` | ثابت |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_GET_كاتالوج_MACRO_NAME` | `dbt.adapters.clickhouse.impl.GET_CATALOG_MACRO_NAME` | ثابت |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_ND_موتاتيون_سيتينج` | `dbt.adapters.clickhouse.impl.ND_MUTATION_SETTING` | ثابت |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_TYPE_تشيكينج` | `dbt.adapters.clickhouse.impl.TYPE_CHECKING` | ثابت |
| `مكتبة_ادابتيرس_كليكهاوس_يمبل_كولومنس_EQUAL_SQL` | `dbt.adapters.clickhouse.impl.COLUMNS_EQUAL_SQL` | ثابت |
| `مكتبة_تضمين_كليكهاوس_باكاج_PATH` | `dbt.include.clickhouse.PACKAGE_PATH` | ثابت |
