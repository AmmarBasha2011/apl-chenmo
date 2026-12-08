# مكتبة chenmo للغة APL

مكتبة chenmo للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `chenmo`.

## التثبيت

```
عمار مكتبة تحميل chenmo
```

أو من داخل مشروعك:

```apl
استورد chenmo
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `chenmo`، فلازم تكون متسطبة:

```
pip install chenmo
```

## الكلمات اللي بتضيفها

**56 عنصراً عربياً** (الدوال: 56، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تشينمو_إعداد_جلب_إعداد_مسار` | `chenmo.config.get_config_path` | دالة |
| `تشينمو_إعداد_جلب_ابي_إعداد` | `chenmo.config.get_api_config` | دالة |
| `تشينمو_إعداد_حمّل_إعداد` | `chenmo.config.load_config` | دالة |
| `تشينمو_إعداد_ينسور_إعداد_دير` | `chenmo.config.ensure_config_dir` | دالة |
| `تشينمو_ابي_API_كلينت` | `chenmo.api.APIClient` | دالة |
| `تشينمو_ابي_API_كلينت_جينيرات_بلوت_يفينت` | `chenmo.api.APIClient.generate_plot_event` | دالة |
| `تشينمو_ابي_API_كلينت_جينيرات_تشاراكتير` | `chenmo.api.APIClient.generate_character` | دالة |
| `تشينمو_ابي_API_كلينت_جينيرات_كونتينت` | `chenmo.api.APIClient.generate_content` | دالة |
| `تشينمو_ابي_API_كلينت_جينيرات_ورلد_سيتينج` | `chenmo.api.APIClient.generate_world_setting` | دالة |
| `تشينمو_ابي_جلب_ابي_كلينت` | `chenmo.api.get_api_client` | دالة |
| `تشينمو_ستوراج_ستوراج_ماناجير` | `chenmo.storage.StorageManager` | دالة |
| `تشينمو_ستوراج_ستوراج_ماناجير_إنشاء_ورك` | `chenmo.storage.StorageManager.create_work` | دالة |
| `تشينمو_ستوراج_ستوراج_ماناجير_احذف_ورك` | `chenmo.storage.StorageManager.delete_work` | دالة |
| `تشينمو_ستوراج_ستوراج_ماناجير_انسخ_ورك` | `chenmo.storage.StorageManager.copy_work` | دالة |
| `تشينمو_ستوراج_ستوراج_ماناجير_جلب_ورك_مانيفيست` | `chenmo.storage.StorageManager.get_work_manifest` | دالة |
| `تشينمو_ستوراج_ستوراج_ماناجير_حمّل_ينتيتي` | `chenmo.storage.StorageManager.load_entity` | دالة |
| `تشينمو_ستوراج_ستوراج_ماناجير_ساف_ينتيتي` | `chenmo.storage.StorageManager.save_entity` | دالة |
| `تشينمو_ستوراج_ستوراج_ماناجير_قائمة_ينتيتيس` | `chenmo.storage.StorageManager.list_entities` | دالة |
| `تشينمو_ستوراج_ستوراج_ماناجير_ورك_يكسيستس` | `chenmo.storage.StorageManager.work_exists` | دالة |
| `تشينمو_كور_تشينمو_ينجين` | `chenmo.core.ChenmoEngine` | دالة |
| `تشينمو_كور_تشينمو_ينجين_بيرسونا` | `chenmo.core.ChenmoEngine.persona` | دالة |
| `تشينمو_كور_تشينمو_ينجين_ترانسموت` | `chenmo.core.ChenmoEngine.transmute` | دالة |
| `تشينمو_كور_تشينمو_ينجين_حدّث` | `chenmo.core.ChenmoEngine.update` | دالة |
| `تشينمو_كور_تشينمو_ينجين_ديبلوي` | `chenmo.core.ChenmoEngine.deploy` | دالة |
| `تشينمو_كور_تشينمو_ينجين_ريجيستير` | `chenmo.core.ChenmoEngine.register` | دالة |
| `تشينمو_كور_تشينمو_ينجين_شغّل` | `chenmo.core.ChenmoEngine.run` | دالة |
| `تشينمو_كور_تشينمو_ينجين_فابريكات` | `chenmo.core.ChenmoEngine.fabricate` | دالة |
| `تشينمو_كور_تشينمو_ينجين_كور` | `chenmo.core.ChenmoEngine.core` | دالة |
| `تشينمو_كور_تشينمو_ينجين_ميرور` | `chenmo.core.ChenmoEngine.mirror` | دالة |
| `تشينمو_كور_تشينمو_ينجين_ميكس` | `chenmo.core.ChenmoEngine.mix` | دالة |
| `تشينمو_كور_تشينمو_ينجين_ينسبيكت` | `chenmo.core.ChenmoEngine.inspect` | دالة |
| `تشينمو_كور_ميكس_سلسلة` | `chenmo.core.MixChain` | دالة |
| `تشينمو_كور_وبيراتيون_سلسلة` | `chenmo.core.OperationChain` | دالة |
| `تشينمو_كور_ورك_سلسلة` | `chenmo.core.WorkChain` | دالة |
| `تشينمو_وبيراتيونس_وبيراتيون_ماناجير` | `chenmo.operations.OperationManager` | دالة |
| `تشينمو_وبيراتيونس_وبيراتيون_ماناجير_بيرسونا` | `chenmo.operations.OperationManager.persona` | دالة |
| `تشينمو_وبيراتيونس_وبيراتيون_ماناجير_ترانسموت` | `chenmo.operations.OperationManager.transmute` | دالة |
| `تشينمو_وبيراتيونس_وبيراتيون_ماناجير_حدّث` | `chenmo.operations.OperationManager.update` | دالة |
| `تشينمو_وبيراتيونس_وبيراتيون_ماناجير_ديبلوي` | `chenmo.operations.OperationManager.deploy` | دالة |
| `تشينمو_وبيراتيونس_وبيراتيون_ماناجير_ريجيستير` | `chenmo.operations.OperationManager.register` | دالة |
| `تشينمو_وبيراتيونس_وبيراتيون_ماناجير_شغّل` | `chenmo.operations.OperationManager.run` | دالة |
| `تشينمو_وبيراتيونس_وبيراتيون_ماناجير_فابريكات` | `chenmo.operations.OperationManager.fabricate` | دالة |
| `تشينمو_وبيراتيونس_وبيراتيون_ماناجير_كور` | `chenmo.operations.OperationManager.core` | دالة |
| `تشينمو_وبيراتيونس_وبيراتيون_ماناجير_ميرور` | `chenmo.operations.OperationManager.mirror` | دالة |
| `تشينمو_وبيراتيونس_وبيراتيون_ماناجير_ميكس` | `chenmo.operations.OperationManager.mix` | دالة |
| `تشينمو_وبيراتيونس_وبيراتيون_ماناجير_ينسبيكت` | `chenmo.operations.OperationManager.inspect` | دالة |
| `تشينمو_وتيلس_إنشاء_مانيفيست` | `chenmo.utils.create_manifest` | دالة |
| `تشينمو_وتيلس_جلب_ستوراج_مسار` | `chenmo.utils.get_storage_path` | دالة |
| `تشينمو_وتيلس_جلب_ورك_مسار` | `chenmo.utils.get_work_path` | دالة |
| `تشينمو_وتيلس_حمّل_جسون` | `chenmo.utils.load_json` | دالة |
| `تشينمو_وتيلس_حمّل_جسون_ملف` | `chenmo.utils.load_json_file` | دالة |
| `تشينمو_وتيلس_ساف_جسون_ملف` | `chenmo.utils.save_json_file` | دالة |
| `تشينمو_وتيلس_فاليدات_ناميسباك` | `chenmo.utils.validate_namespace` | دالة |
| `تشينمو_وتيلس_هل_تيمب_ورك` | `chenmo.utils.is_temp_work` | دالة |
| `تشينمو_وتيلس_ينسور_تشينمو_دير` | `chenmo.utils.ensure_chenmo_dir` | دالة |
| `تشينمو_وتيلس_ينسور_ورك_ديريكتوريس` | `chenmo.utils.ensure_work_directories` | دالة |
