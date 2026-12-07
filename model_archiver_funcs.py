"""مولّد تلقائياً — مكتبة model_archiver لـ APL.

مكتبة model_archiver للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية model_archiver، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MODEL_ARCHIVER_FUNCS = {
    "موديل_ارتشيفير_ارج_بارسير_ارج_بارسير": "model_archiver.arg_parser.ArgParser",
    "موديل_ارتشيفير_ارج_بارسير_ارج_بارسير_يكسبورت_موديل_ارجس_بارسير": "model_archiver.arg_parser.ArgParser.export_model_args_parser",
    "موديل_ارتشيفير_مانيفيست_كومبونينتس_بوبليشير_بوبليشير": "model_archiver.manifest_components.publisher.Publisher",
    "موديل_ارتشيفير_مانيفيست_كومبونينتس_مانيفيست_رونتيم_نوع": "model_archiver.manifest_components.manifest.RuntimeType",
    "موديل_ارتشيفير_مانيفيست_كومبونينتس_مانيفيست_مانيفيست": "model_archiver.manifest_components.manifest.Manifest",
    "موديل_ارتشيفير_مانيفيست_كومبونينتس_موديل_موديل": "model_archiver.manifest_components.model.Model",
    "موديل_ارتشيفير_مانيفيست_كومبونينتس_ينجين_ينجين": "model_archiver.manifest_components.engine.Engine",
    "موديل_ارتشيفير_مانيفيست_كومبونينتس_ينجين_ينجين_نوع": "model_archiver.manifest_components.engine.EngineType",
    "موديل_ارتشيفير_موديل_ارتشيفير_خطأ_موديل_ارتشيفير_خطأ": "model_archiver.model_archiver_error.ModelArchiverError",
    "موديل_ارتشيفير_موديل_باكاجينج_باكاج_موديل": "model_archiver.model_packaging.package_model",
    "موديل_ارتشيفير_موديل_باكاجينج_جينيرات_موديل_ارتشيف": "model_archiver.model_packaging.generate_model_archive",
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس": "model_archiver.model_packaging_utils.ModelExportUtils",
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_ارتشيف": "model_archiver.model_packaging_utils.ModelExportUtils.archive",
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_ارتشيف_دير": "model_archiver.model_packaging_utils.ModelExportUtils.archive_dir",
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_تشيك_كوستوم_موديل_أنواع": "model_archiver.model_packaging_utils.ModelExportUtils.check_custom_model_types",
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_تشيك_مار_الريدي_يكسيستس": "model_archiver.model_packaging_utils.ModelExportUtils.check_mar_already_exists",
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_تشيك_موديل_اسم_ريجيكس_ور_يكسيت": "model_archiver.model_packaging_utils.ModelExportUtils.check_model_name_regex_or_exit",
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_جد_فريد": "model_archiver.model_packaging_utils.ModelExportUtils.find_unique",
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_جلب_ارتشيف_يكسبورت_مسار": "model_archiver.model_packaging_utils.ModelExportUtils.get_archive_export_path",
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_جينيرات_بوبليشير": "model_archiver.model_packaging_utils.ModelExportUtils.generate_publisher",
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_جينيرات_مانيفيست_جسون": "model_archiver.model_packaging_utils.ModelExportUtils.generate_manifest_json",
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_جينيرات_موديل": "model_archiver.model_packaging_utils.ModelExportUtils.generate_model",
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_جينيرات_ينجين": "model_archiver.model_packaging_utils.ModelExportUtils.generate_engine",
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_ديريكتوري_صفّي": "model_archiver.model_packaging_utils.ModelExportUtils.directory_filter",
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_فاليدات_ينبوتس": "model_archiver.model_packaging_utils.ModelExportUtils.validate_inputs",
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_كلين_تيمب_فيليس": "model_archiver.model_packaging_utils.ModelExportUtils.clean_temp_files",
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_كونفيرت_ونكس_موديل": "model_archiver.model_packaging_utils.ModelExportUtils.convert_onnx_model",
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_ماك_دير": "model_archiver.model_packaging_utils.ModelExportUtils.make_dir",
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_موديل_يكسبورت_وتيلس_ملف_صفّي": "model_archiver.model_packaging_utils.ModelExportUtils.file_filter",
}

MODEL_ARCHIVER_CONSTS = {
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_MAR_INF": "model_archiver.model_packaging_utils.MAR_INF",
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_MODEL_ارتشيف_فيرسيون": "model_archiver.model_packaging_utils.MODEL_ARCHIVE_VERSION",
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_MODEL_سيرفير_فيرسيون": "model_archiver.model_packaging_utils.MODEL_SERVER_VERSION",
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_ONNX_TYPE": "model_archiver.model_packaging_utils.ONNX_TYPE",
    "موديل_ارتشيفير_موديل_باكاجينج_وتيلس_مانيفيست_FILE_NAME": "model_archiver.model_packaging_utils.MANIFEST_FILE_NAME",
}

IMPORT_MODULES = ['model_archiver', 'model_archiver.arg_parser', 'model_archiver.manifest_components.engine', 'model_archiver.manifest_components.manifest', 'model_archiver.manifest_components.model', 'model_archiver.manifest_components.publisher', 'model_archiver.model_archiver_error', 'model_archiver.model_packaging', 'model_archiver.model_packaging_utils']
IMPORT_CHECK = r"(?<![\w.])(?:model_archiver)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MODEL_ARCHIVER_HELP = [
    "# model_archiver - مكتبة model_archiver للغة APL",
]

_MODEL_ARCHIVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _model_archiver_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MODEL_ARCHIVER_CONSTS:
        return MODEL_ARCHIVER_CONSTS[word]
    if word in MODEL_ARCHIVER_FUNCS:
        return MODEL_ARCHIVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MODEL_ARCHIVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MODEL_ARCHIVER_TOKEN.sub(_model_archiver_replace, text)
