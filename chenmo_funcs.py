"""مولّد تلقائياً — مكتبة chenmo لـ APL.

مكتبة chenmo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية chenmo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHENMO_FUNCS = {
    "تشينمو_إعداد_جلب_إعداد_مسار": "chenmo.config.get_config_path",
    "تشينمو_إعداد_جلب_ابي_إعداد": "chenmo.config.get_api_config",
    "تشينمو_إعداد_حمّل_إعداد": "chenmo.config.load_config",
    "تشينمو_إعداد_ينسور_إعداد_دير": "chenmo.config.ensure_config_dir",
    "تشينمو_ابي_API_كلينت": "chenmo.api.APIClient",
    "تشينمو_ابي_API_كلينت_جينيرات_بلوت_يفينت": "chenmo.api.APIClient.generate_plot_event",
    "تشينمو_ابي_API_كلينت_جينيرات_تشاراكتير": "chenmo.api.APIClient.generate_character",
    "تشينمو_ابي_API_كلينت_جينيرات_كونتينت": "chenmo.api.APIClient.generate_content",
    "تشينمو_ابي_API_كلينت_جينيرات_ورلد_سيتينج": "chenmo.api.APIClient.generate_world_setting",
    "تشينمو_ابي_جلب_ابي_كلينت": "chenmo.api.get_api_client",
    "تشينمو_ستوراج_ستوراج_ماناجير": "chenmo.storage.StorageManager",
    "تشينمو_ستوراج_ستوراج_ماناجير_إنشاء_ورك": "chenmo.storage.StorageManager.create_work",
    "تشينمو_ستوراج_ستوراج_ماناجير_احذف_ورك": "chenmo.storage.StorageManager.delete_work",
    "تشينمو_ستوراج_ستوراج_ماناجير_انسخ_ورك": "chenmo.storage.StorageManager.copy_work",
    "تشينمو_ستوراج_ستوراج_ماناجير_جلب_ورك_مانيفيست": "chenmo.storage.StorageManager.get_work_manifest",
    "تشينمو_ستوراج_ستوراج_ماناجير_حمّل_ينتيتي": "chenmo.storage.StorageManager.load_entity",
    "تشينمو_ستوراج_ستوراج_ماناجير_ساف_ينتيتي": "chenmo.storage.StorageManager.save_entity",
    "تشينمو_ستوراج_ستوراج_ماناجير_قائمة_ينتيتيس": "chenmo.storage.StorageManager.list_entities",
    "تشينمو_ستوراج_ستوراج_ماناجير_ورك_يكسيستس": "chenmo.storage.StorageManager.work_exists",
    "تشينمو_كور_تشينمو_ينجين": "chenmo.core.ChenmoEngine",
    "تشينمو_كور_تشينمو_ينجين_بيرسونا": "chenmo.core.ChenmoEngine.persona",
    "تشينمو_كور_تشينمو_ينجين_ترانسموت": "chenmo.core.ChenmoEngine.transmute",
    "تشينمو_كور_تشينمو_ينجين_حدّث": "chenmo.core.ChenmoEngine.update",
    "تشينمو_كور_تشينمو_ينجين_ديبلوي": "chenmo.core.ChenmoEngine.deploy",
    "تشينمو_كور_تشينمو_ينجين_ريجيستير": "chenmo.core.ChenmoEngine.register",
    "تشينمو_كور_تشينمو_ينجين_شغّل": "chenmo.core.ChenmoEngine.run",
    "تشينمو_كور_تشينمو_ينجين_فابريكات": "chenmo.core.ChenmoEngine.fabricate",
    "تشينمو_كور_تشينمو_ينجين_كور": "chenmo.core.ChenmoEngine.core",
    "تشينمو_كور_تشينمو_ينجين_ميرور": "chenmo.core.ChenmoEngine.mirror",
    "تشينمو_كور_تشينمو_ينجين_ميكس": "chenmo.core.ChenmoEngine.mix",
    "تشينمو_كور_تشينمو_ينجين_ينسبيكت": "chenmo.core.ChenmoEngine.inspect",
    "تشينمو_كور_ميكس_سلسلة": "chenmo.core.MixChain",
    "تشينمو_كور_وبيراتيون_سلسلة": "chenmo.core.OperationChain",
    "تشينمو_كور_ورك_سلسلة": "chenmo.core.WorkChain",
    "تشينمو_وبيراتيونس_وبيراتيون_ماناجير": "chenmo.operations.OperationManager",
    "تشينمو_وبيراتيونس_وبيراتيون_ماناجير_بيرسونا": "chenmo.operations.OperationManager.persona",
    "تشينمو_وبيراتيونس_وبيراتيون_ماناجير_ترانسموت": "chenmo.operations.OperationManager.transmute",
    "تشينمو_وبيراتيونس_وبيراتيون_ماناجير_حدّث": "chenmo.operations.OperationManager.update",
    "تشينمو_وبيراتيونس_وبيراتيون_ماناجير_ديبلوي": "chenmo.operations.OperationManager.deploy",
    "تشينمو_وبيراتيونس_وبيراتيون_ماناجير_ريجيستير": "chenmo.operations.OperationManager.register",
    "تشينمو_وبيراتيونس_وبيراتيون_ماناجير_شغّل": "chenmo.operations.OperationManager.run",
    "تشينمو_وبيراتيونس_وبيراتيون_ماناجير_فابريكات": "chenmo.operations.OperationManager.fabricate",
    "تشينمو_وبيراتيونس_وبيراتيون_ماناجير_كور": "chenmo.operations.OperationManager.core",
    "تشينمو_وبيراتيونس_وبيراتيون_ماناجير_ميرور": "chenmo.operations.OperationManager.mirror",
    "تشينمو_وبيراتيونس_وبيراتيون_ماناجير_ميكس": "chenmo.operations.OperationManager.mix",
    "تشينمو_وبيراتيونس_وبيراتيون_ماناجير_ينسبيكت": "chenmo.operations.OperationManager.inspect",
    "تشينمو_وتيلس_إنشاء_مانيفيست": "chenmo.utils.create_manifest",
    "تشينمو_وتيلس_جلب_ستوراج_مسار": "chenmo.utils.get_storage_path",
    "تشينمو_وتيلس_جلب_ورك_مسار": "chenmo.utils.get_work_path",
    "تشينمو_وتيلس_حمّل_جسون": "chenmo.utils.load_json",
    "تشينمو_وتيلس_حمّل_جسون_ملف": "chenmo.utils.load_json_file",
    "تشينمو_وتيلس_ساف_جسون_ملف": "chenmo.utils.save_json_file",
    "تشينمو_وتيلس_فاليدات_ناميسباك": "chenmo.utils.validate_namespace",
    "تشينمو_وتيلس_هل_تيمب_ورك": "chenmo.utils.is_temp_work",
    "تشينمو_وتيلس_ينسور_تشينمو_دير": "chenmo.utils.ensure_chenmo_dir",
    "تشينمو_وتيلس_ينسور_ورك_ديريكتوريس": "chenmo.utils.ensure_work_directories",
}

CHENMO_CONSTS = {
}

IMPORT_MODULES = ['chenmo', 'chenmo.api', 'chenmo.config', 'chenmo.core', 'chenmo.operations', 'chenmo.storage', 'chenmo.utils']
IMPORT_CHECK = r"(?<![\w.])(?:chenmo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHENMO_HELP = [
    "# chenmo - مكتبة chenmo للغة APL",
]

_CHENMO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _chenmo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHENMO_CONSTS:
        return CHENMO_CONSTS[word]
    if word in CHENMO_FUNCS:
        return CHENMO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHENMO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHENMO_TOKEN.sub(_chenmo_replace, text)
