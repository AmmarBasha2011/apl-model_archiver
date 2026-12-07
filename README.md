# مكتبة model_archiver للغة APL

مكتبة model_archiver للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `model_archiver`.

## التثبيت

```
عمار مكتبة تحميل model_archiver
```

أو من داخل مشروعك:

```apl
استورد model_archiver
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `model_archiver`، فلازم تكون متسطبة:

```
pip install model-archiver
```

## الكلمات اللي بتضيفها

**34 عنصراً عربياً** (الدوال: 29، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موديل_ارتشيفير_ارج_بارسير_ارج_بارسير` | `model_archiver.arg_parser.ArgParser` | دالة |
| `موديل_ارتشيفير_ارج_بارسير_ارج_بارسير_يكسبورت_موديل_ارجس_بارسير` | `model_archiver.arg_parser.ArgParser.export_model_args_parser` | دالة |
| `موديل_ارتشيفير_مانيفيست_كومبونينتس_بوبليشير_بوبليشير` | `model_archiver.manifest_components.publisher.Publisher` | دالة |
| `موديل_ارتشيفير_مانيفيست_كومبونينتس_مانيفيست_رونتيم_نوع` | `model_archiver.manifest_components.manifest.RuntimeType` | دالة |
| `موديل_ارتشيفير_مانيفيست_كومبونينتس_مانيفيست_مانيفيست` | `model_archiver.manifest_components.manifest.Manifest` | دالة |
| `موديل_ارتشيفير_مانيفيست_كومبونينتس_موديل_موديل` | `model_archiver.manifest_components.model.Model` | دالة |
| `موديل_ارتشيفير_مانيفيست_كومبونينتس_ينجين_ينجين` | `model_archiver.manifest_components.engine.Engine` | دالة |
| `موديل_ارتشيفير_مانيفيست_كومبونينتس_ينجين_ينجين_نوع` | `model_archiver.manifest_components.engine.EngineType` | دالة |
| `موديل_ارتشيفير_موديل_ارتشيفير_خطأ_موديل_ارتشيفير_خطأ` | `model_archiver.model_archiver_error.ModelArchiverError` | دالة |
| `موديل_ارتشيفير_موديل_باكاجينج_باكاج_موديل` | `model_archiver.model_packaging.package_model` | دالة |
| `موديل_ارتشيفير_موديل_باكاجينج_جينيرات_موديل_ارتشيف` | `model_archiver.model_packaging.generate_model_archive` | دالة |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس` | `model_archiver.model_packaging_utils.ModelExportUtils` | دالة |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_ارتشيف` | `model_archiver.model_packaging_utils.ModelExportUtils.archive` | دالة |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_ارتشيف_دير` | `model_archiver.model_packaging_utils.ModelExportUtils.archive_dir` | دالة |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_تشيك_كوستوم_موديل_أنواع` | `model_archiver.model_packaging_utils.ModelExportUtils.check_custom_model_types` | دالة |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_تشيك_مار_الريدي_يكسيستس` | `model_archiver.model_packaging_utils.ModelExportUtils.check_mar_already_exists` | دالة |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_تشيك_موديل_اسم_ريجيكس_ور_يكسيت` | `model_archiver.model_packaging_utils.ModelExportUtils.check_model_name_regex_or_exit` | دالة |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_جد_فريد` | `model_archiver.model_packaging_utils.ModelExportUtils.find_unique` | دالة |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_جلب_ارتشيف_يكسبورت_مسار` | `model_archiver.model_packaging_utils.ModelExportUtils.get_archive_export_path` | دالة |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_جينيرات_بوبليشير` | `model_archiver.model_packaging_utils.ModelExportUtils.generate_publisher` | دالة |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_جينيرات_مانيفيست_جسون` | `model_archiver.model_packaging_utils.ModelExportUtils.generate_manifest_json` | دالة |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_جينيرات_موديل` | `model_archiver.model_packaging_utils.ModelExportUtils.generate_model` | دالة |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_جينيرات_ينجين` | `model_archiver.model_packaging_utils.ModelExportUtils.generate_engine` | دالة |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_ديريكتوري_صفّي` | `model_archiver.model_packaging_utils.ModelExportUtils.directory_filter` | دالة |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_فاليدات_ينبوتس` | `model_archiver.model_packaging_utils.ModelExportUtils.validate_inputs` | دالة |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_كلين_تيمب_فيليس` | `model_archiver.model_packaging_utils.ModelExportUtils.clean_temp_files` | دالة |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_كونفيرت_ونكس_موديل` | `model_archiver.model_packaging_utils.ModelExportUtils.convert_onnx_model` | دالة |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_ماك_دير` | `model_archiver.model_packaging_utils.ModelExportUtils.make_dir` | دالة |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_ملف_صفّي` | `model_archiver.model_packaging_utils.ModelExportUtils.file_filter` | دالة |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_MAR_INF` | `model_archiver.model_packaging_utils.MAR_INF` | ثابت |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_MODEL_ارتشيف_فيرسيون` | `model_archiver.model_packaging_utils.MODEL_ARCHIVE_VERSION` | ثابت |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_MODEL_سيرفير_فيرسيون` | `model_archiver.model_packaging_utils.MODEL_SERVER_VERSION` | ثابت |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_ONNX_TYPE` | `model_archiver.model_packaging_utils.ONNX_TYPE` | ثابت |
| `موديل_ارتشيفير_موديل_باكاجينج_وتيلس_مانيفيست_FILE_NAME` | `model_archiver.model_packaging_utils.MANIFEST_FILE_NAME` | ثابت |
