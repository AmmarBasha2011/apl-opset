# مكتبة opset للغة APL

مكتبة opset للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `opset`.

## التثبيت

```
عمار مكتبة تحميل opset
```

أو من داخل مشروعك:

```apl
استورد opset
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `opset`، فلازم تكون متسطبة:

```
pip install opset
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 27، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وبسيت_جكب_سيكريت_هاندلير_جكب_خطأ` | `opset.gcp_secret_handler.GcpError` | دالة |
| `وبسيت_جكب_سيكريت_هاندلير_ريتريف_جكب_سيكريت_قيمة` | `opset.gcp_secret_handler.retrieve_gcp_secret_value` | دالة |
| `وبسيت_جكب_سيكريت_هاندلير_ميسينج_جكب_سيكريت_ماناجير_ليبراري` | `opset.gcp_secret_handler.MissingGcpSecretManagerLibrary` | دالة |
| `وبسيت_جكب_سيكريت_هاندلير_ميكسيد_جكب_قيمة_أنواع_خطأ` | `opset.gcp_secret_handler.MixedGcpValueTypesError` | دالة |
| `وبسيت_جكب_سيكريت_هاندلير_هل_جكب_افيلابل` | `opset.gcp_secret_handler.is_gcp_available` | دالة |
| `وبسيت_جكب_سيكريت_هاندلير_وبسيت_سيكريت_ماناجير_كلينت` | `opset.gcp_secret_handler.OpsetSecretManagerClient` | دالة |
| `وبسيت_جكب_سيكريت_هاندلير_وبسيت_سيكريت_ماناجير_كلينت_جلب_ور_إنشاء` | `opset.gcp_secret_handler.OpsetSecretManagerClient.get_or_create` | دالة |
| `وبسيت_جكب_سيكريت_هاندلير_ونسوبورتيد_جكب_قيمة_أنواع_خطأ` | `opset.gcp_secret_handler.UnsupportedGcpValueTypesError` | دالة |
| `وبسيت_جكب_سيكريت_هاندلير_ينفاليد_جكب_سيكريت_نص_استثناء` | `opset.gcp_secret_handler.InvalidGcpSecretStringException` | دالة |
| `وبسيت_كونفيجوراتور_أساس_بروسيسور` | `opset.configurator.BaseProcessor` | دالة |
| `وبسيت_كونفيجوراتور_إعداد` | `opset.configurator.Config` | دالة |
| `وبسيت_كونفيجوراتور_إعداد_سيتوب_ونيت_تيست` | `opset.configurator.Config.setup_unit_test` | دالة |
| `وبسيت_كونفيجوراتور_إعداد_موك_إعداد` | `opset.configurator.Config.mock_config` | دالة |
| `وبسيت_كونفيجوراتور_باكوارد_إعداد` | `opset.configurator.BackwardConfig` | دالة |
| `وبسيت_كونفيجوراتور_باكوارد_إعداد_ضبط_إعداد` | `opset.configurator.BackwardConfig.set_config` | دالة |
| `وبسيت_كونفيجوراتور_حمّل_تسجيل_إعداد` | `opset.configurator.load_logging_config` | دالة |
| `وبسيت_كونفيجوراتور_هوست_اسم_بروسيسور` | `opset.configurator.HostNameProcessor` | دالة |
| `وبسيت_كونفيجوراتور_وبسيت_إعداد_الريدي_ينيتياليزيد_خطأ` | `opset.configurator.OpsetConfigAlreadyInitializedError` | دالة |
| `وبسيت_كونفيجوراتور_وبسيت_تسجيل_إعداد` | `opset.configurator.OpsetLoggingConfig` | دالة |
| `وبسيت_كونفيجوراتور_وبسيت_سيتينجس_أساس_موديل` | `opset.configurator.OpsetSettingsBaseModel` | دالة |
| `وبسيت_كونفيجوراتور_وبسيت_سيتينجس_أساس_موديل_بارس_قيم` | `opset.configurator.OpsetSettingsBaseModel.parse_values` | دالة |
| `وبسيت_كونفيجوراتور_وبسيت_سيتينجس_مين_موديل` | `opset.configurator.OpsetSettingsMainModel` | دالة |
| `وبسيت_كونفيجوراتور_وبسيت_سيتينجس_مين_موديل_موديل_بوست_ينيت` | `opset.configurator.OpsetSettingsMainModel.model_post_init` | دالة |
| `وبسيت_كونفيجوراتور_وبسيت_نوت_ينيتياليزيد_خطأ` | `opset.configurator.OpsetNotInitializedError` | دالة |
| `وبسيت_كونفيجوراتور_ينيت_وبسيت_إعداد` | `opset.configurator.init_opset_config` | دالة |
| `وبسيت_وتيلس_كونفيرت_نوع` | `opset.utils.convert_type` | دالة |
| `وبسيت_وتيلس_موك_إعداد_ملف` | `opset.utils.mock_config_file` | دالة |
| `وبسيت_جكب_سيكريت_هاندلير_OPSET_GCP_بريفيكس` | `opset.gcp_secret_handler.OPSET_GCP_PREFIX` | ثابت |
| `وبسيت_كونفيجوراتور_OPSET_GCP_بريفيكس` | `opset.configurator.OPSET_GCP_PREFIX` | ثابت |
| `وبسيت_كونفيجوراتور_OPSET_SKIP_فاليداتيون_FLAG` | `opset.configurator.OPSET_SKIP_VALIDATION_FLAG` | ثابت |
| `وبسيت_كونفيجوراتور_OPSET_UNIT_TEST_FLAG` | `opset.configurator.OPSET_UNIT_TEST_FLAG` | ثابت |
| `وبسيت_كونفيجوراتور_OPSET_إعداد_فيلينام` | `opset.configurator.OPSET_CONFIG_FILENAME` | ثابت |
