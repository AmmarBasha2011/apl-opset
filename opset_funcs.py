"""مولّد تلقائياً — مكتبة opset لـ APL.

مكتبة opset للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية opset، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPSET_FUNCS = {
    "وبسيت_جكب_سيكريت_هاندلير_جكب_خطأ": "opset.gcp_secret_handler.GcpError",
    "وبسيت_جكب_سيكريت_هاندلير_ريتريف_جكب_سيكريت_قيمة": "opset.gcp_secret_handler.retrieve_gcp_secret_value",
    "وبسيت_جكب_سيكريت_هاندلير_ميسينج_جكب_سيكريت_ماناجير_ليبراري": "opset.gcp_secret_handler.MissingGcpSecretManagerLibrary",
    "وبسيت_جكب_سيكريت_هاندلير_ميكسيد_جكب_قيمة_أنواع_خطأ": "opset.gcp_secret_handler.MixedGcpValueTypesError",
    "وبسيت_جكب_سيكريت_هاندلير_هل_جكب_افيلابل": "opset.gcp_secret_handler.is_gcp_available",
    "وبسيت_جكب_سيكريت_هاندلير_وبسيت_سيكريت_ماناجير_كلينت": "opset.gcp_secret_handler.OpsetSecretManagerClient",
    "وبسيت_جكب_سيكريت_هاندلير_وبسيت_سيكريت_ماناجير_كلينت_جلب_ور_إنشاء": "opset.gcp_secret_handler.OpsetSecretManagerClient.get_or_create",
    "وبسيت_جكب_سيكريت_هاندلير_ونسوبورتيد_جكب_قيمة_أنواع_خطأ": "opset.gcp_secret_handler.UnsupportedGcpValueTypesError",
    "وبسيت_جكب_سيكريت_هاندلير_ينفاليد_جكب_سيكريت_نص_استثناء": "opset.gcp_secret_handler.InvalidGcpSecretStringException",
    "وبسيت_كونفيجوراتور_أساس_بروسيسور": "opset.configurator.BaseProcessor",
    "وبسيت_كونفيجوراتور_إعداد": "opset.configurator.Config",
    "وبسيت_كونفيجوراتور_إعداد_سيتوب_ونيت_تيست": "opset.configurator.Config.setup_unit_test",
    "وبسيت_كونفيجوراتور_إعداد_موك_إعداد": "opset.configurator.Config.mock_config",
    "وبسيت_كونفيجوراتور_باكوارد_إعداد": "opset.configurator.BackwardConfig",
    "وبسيت_كونفيجوراتور_باكوارد_إعداد_ضبط_إعداد": "opset.configurator.BackwardConfig.set_config",
    "وبسيت_كونفيجوراتور_حمّل_تسجيل_إعداد": "opset.configurator.load_logging_config",
    "وبسيت_كونفيجوراتور_هوست_اسم_بروسيسور": "opset.configurator.HostNameProcessor",
    "وبسيت_كونفيجوراتور_وبسيت_إعداد_الريدي_ينيتياليزيد_خطأ": "opset.configurator.OpsetConfigAlreadyInitializedError",
    "وبسيت_كونفيجوراتور_وبسيت_تسجيل_إعداد": "opset.configurator.OpsetLoggingConfig",
    "وبسيت_كونفيجوراتور_وبسيت_سيتينجس_أساس_موديل": "opset.configurator.OpsetSettingsBaseModel",
    "وبسيت_كونفيجوراتور_وبسيت_سيتينجس_أساس_موديل_بارس_قيم": "opset.configurator.OpsetSettingsBaseModel.parse_values",
    "وبسيت_كونفيجوراتور_وبسيت_سيتينجس_مين_موديل": "opset.configurator.OpsetSettingsMainModel",
    "وبسيت_كونفيجوراتور_وبسيت_سيتينجس_مين_موديل_موديل_بوست_ينيت": "opset.configurator.OpsetSettingsMainModel.model_post_init",
    "وبسيت_كونفيجوراتور_وبسيت_نوت_ينيتياليزيد_خطأ": "opset.configurator.OpsetNotInitializedError",
    "وبسيت_كونفيجوراتور_ينيت_وبسيت_إعداد": "opset.configurator.init_opset_config",
    "وبسيت_وتيلس_كونفيرت_نوع": "opset.utils.convert_type",
    "وبسيت_وتيلس_موك_إعداد_ملف": "opset.utils.mock_config_file",
}

OPSET_CONSTS = {
    "وبسيت_جكب_سيكريت_هاندلير_OPSET_GCP_بريفيكس": "opset.gcp_secret_handler.OPSET_GCP_PREFIX",
    "وبسيت_كونفيجوراتور_OPSET_GCP_بريفيكس": "opset.configurator.OPSET_GCP_PREFIX",
    "وبسيت_كونفيجوراتور_OPSET_SKIP_فاليداتيون_FLAG": "opset.configurator.OPSET_SKIP_VALIDATION_FLAG",
    "وبسيت_كونفيجوراتور_OPSET_UNIT_TEST_FLAG": "opset.configurator.OPSET_UNIT_TEST_FLAG",
    "وبسيت_كونفيجوراتور_OPSET_إعداد_فيلينام": "opset.configurator.OPSET_CONFIG_FILENAME",
}

IMPORT_MODULES = ['opset', 'opset.configurator', 'opset.gcp_secret_handler', 'opset.utils']
IMPORT_CHECK = r"(?<![\w.])(?:opset)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPSET_HELP = [
    "# opset - مكتبة opset للغة APL",
]

_OPSET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _opset_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPSET_CONSTS:
        return OPSET_CONSTS[word]
    if word in OPSET_FUNCS:
        return OPSET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPSET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPSET_TOKEN.sub(_opset_replace, text)
