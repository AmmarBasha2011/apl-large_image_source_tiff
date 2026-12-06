"""مولّد تلقائياً — مكتبة large_image_source_tiff لـ APL.

مكتبة large_image_source_tiff للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية large_image_source_tiff، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LARGE_IMAGE_SOURCE_TIFF_FUNCS = {
    "لارج_يماج_ساورك_تيف_افتح": "large_image_source_tiff.open",
    "لارج_يماج_ساورك_تيف_تيف_ريدير_باتش_ليبتيف": "large_image_source_tiff.tiff_reader.patchLibtiff",
    "لارج_يماج_ساورك_تيف_تيف_ريدير_تيليد_تيف_ديريكتوري": "large_image_source_tiff.tiff_reader.TiledTiffDirectory",
    "لارج_يماج_ساورك_تيف_تيف_ريدير_تيليد_تيف_ديريكتوري_اقرأ_يماج": "large_image_source_tiff.tiff_reader.TiledTiffDirectory.read_image",
    "لارج_يماج_ساورك_تيف_تيف_ريدير_تيليد_تيف_ديريكتوري_بارس_يماج_ديسكريبتيون": "large_image_source_tiff.tiff_reader.TiledTiffDirectory.parse_image_description",
    "لارج_يماج_ساورك_تيف_تيف_ريدير_تيليد_تيف_ديريكتوري_جلب_تيل": "large_image_source_tiff.tiff_reader.TiledTiffDirectory.getTile",
    "لارج_يماج_ساورك_تيف_تيف_ملف_تيل_ساورك": "large_image_source_tiff.TiffFileTileSource",
    "لارج_يماج_ساورك_تيف_تيف_ملف_تيل_ساورك_جلب_اسوسياتيد_يماجيس_قائمة": "large_image_source_tiff.TiffFileTileSource.getAssociatedImagesList",
    "لارج_يماج_ساورك_تيف_تيف_ملف_تيل_ساورك_جلب_تيف_دير": "large_image_source_tiff.TiffFileTileSource.getTiffDir",
    "لارج_يماج_ساورك_تيف_تيف_ملف_تيل_ساورك_جلب_تيل": "large_image_source_tiff.TiffFileTileSource.getTile",
    "لارج_يماج_ساورك_تيف_تيف_ملف_تيل_ساورك_جلب_تيل_IO_تيف_خطأ": "large_image_source_tiff.TiffFileTileSource.getTileIOTiffError",
    "لارج_يماج_ساورك_تيف_تيف_ملف_تيل_ساورك_جلب_ميتاداتا": "large_image_source_tiff.TiffFileTileSource.getMetadata",
    "لارج_يماج_ساورك_تيف_تيف_ملف_تيل_ساورك_جلب_ناتيف_ماجنيفيكاتيون": "large_image_source_tiff.TiffFileTileSource.getNativeMagnification",
    "لارج_يماج_ساورك_تيف_تيف_ملف_تيل_ساورك_جلب_ينتيرنال_ميتاداتا": "large_image_source_tiff.TiffFileTileSource.getInternalMetadata",
    "لارج_يماج_ساورك_تيف_كان_اقرأ": "large_image_source_tiff.canRead",
    "لارج_يماج_ساورك_تيف_يكسيبتيونس_IO_افتح_تيف_خطأ": "large_image_source_tiff.exceptions.IOOpenTiffError",
    "لارج_يماج_ساورك_تيف_يكسيبتيونس_IO_تيف_خطأ": "large_image_source_tiff.exceptions.IOTiffError",
    "لارج_يماج_ساورك_تيف_يكسيبتيونس_تيف_خطأ": "large_image_source_tiff.exceptions.TiffError",
    "لارج_يماج_ساورك_تيف_يكسيبتيونس_فاليداتيون_تيف_خطأ": "large_image_source_tiff.exceptions.ValidationTiffError",
    "لارج_يماج_ساورك_تيف_يكسيبتيونس_ينفاليد_وبيراتيون_تيف_خطأ": "large_image_source_tiff.exceptions.InvalidOperationTiffError",
}

LARGE_IMAGE_SOURCE_TIFF_CONSTS = {
    "لارج_يماج_ساورك_تيف_TILE_فورمات_NUMPY": "large_image_source_tiff.TILE_FORMAT_NUMPY",
    "لارج_يماج_ساورك_تيف_TILE_فورمات_PIL": "large_image_source_tiff.TILE_FORMAT_PIL",
}

IMPORT_MODULES = ['large_image_source_tiff', 'large_image_source_tiff.exceptions', 'large_image_source_tiff.tiff_reader']
IMPORT_CHECK = r"(?<![\w.])(?:large_image_source_tiff)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LARGE_IMAGE_SOURCE_TIFF_HELP = [
    "# large_image_source_tiff - مكتبة large_image_source_tiff للغة APL",
]

_LARGE_IMAGE_SOURCE_TIFF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _large_image_source_tiff_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LARGE_IMAGE_SOURCE_TIFF_CONSTS:
        return LARGE_IMAGE_SOURCE_TIFF_CONSTS[word]
    if word in LARGE_IMAGE_SOURCE_TIFF_FUNCS:
        return LARGE_IMAGE_SOURCE_TIFF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LARGE_IMAGE_SOURCE_TIFF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LARGE_IMAGE_SOURCE_TIFF_TOKEN.sub(_large_image_source_tiff_replace, text)
