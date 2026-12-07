"""مولّد تلقائياً — مكتبة zipfile38 لـ APL.

مكتبة zipfile38 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zipfile38، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZIPFILE38_FUNCS = {
    "زيبفيل_38_LZMA_ديكومبريسور": "zipfile38.LZMADecompressor",
    "زيبفيل_38_LZMA_ديكومبريسور_ديكومبريس": "zipfile38.LZMADecompressor.decompress",
    "زيبفيل_38_LZMA_كومبريسور": "zipfile38.LZMACompressor",
    "زيبفيل_38_LZMA_كومبريسور_فلوش": "zipfile38.LZMACompressor.flush",
    "زيبفيل_38_LZMA_كومبريسور_كومبريس": "zipfile38.LZMACompressor.compress",
    "زيبفيل_38_اضمم_معلومات": "zipfile38.ZipInfo",
    "زيبفيل_38_اضمم_معلومات_فروم_ملف": "zipfile38.ZipInfo.from_file",
    "زيبفيل_38_اضمم_معلومات_ملف_هيدير": "zipfile38.ZipInfo.FileHeader",
    "زيبفيل_38_اضمم_معلومات_هل_دير": "zipfile38.ZipInfo.is_dir",
    "زيبفيل_38_اضمم_ملف": "zipfile38.ZipFile",
    "زيبفيل_38_اضمم_ملف_أغلق": "zipfile38.ZipFile.close",
    "زيبفيل_38_اضمم_ملف_افتح": "zipfile38.ZipFile.open",
    "زيبفيل_38_اضمم_ملف_اقرأ": "zipfile38.ZipFile.read",
    "زيبفيل_38_اضمم_ملف_اكتب": "zipfile38.ZipFile.write",
    "زيبفيل_38_اضمم_ملف_برينتدير": "zipfile38.ZipFile.printdir",
    "زيبفيل_38_اضمم_ملف_تيستزيب": "zipfile38.ZipFile.testzip",
    "زيبفيل_38_اضمم_ملف_جيتينفو": "zipfile38.ZipFile.getinfo",
    "زيبفيل_38_اضمم_ملف_سيتباسورد": "zipfile38.ZipFile.setpassword",
    "زيبفيل_38_اضمم_ملف_ناميليست": "zipfile38.ZipFile.namelist",
    "زيبفيل_38_اضمم_ملف_وريتيستر": "zipfile38.ZipFile.writestr",
    "زيبفيل_38_اضمم_ملف_يكستراكت": "zipfile38.ZipFile.extract",
    "زيبفيل_38_اضمم_ملف_يكستراكتال": "zipfile38.ZipFile.extractall",
    "زيبفيل_38_اضمم_ملف_ينفوليست": "zipfile38.ZipFile.infolist",
    "زيبفيل_38_اضمم_يكست_ملف": "zipfile38.ZipExtFile",
    "زيبفيل_38_اضمم_يكست_ملف_أغلق": "zipfile38.ZipExtFile.close",
    "زيبفيل_38_اضمم_يكست_ملف_ابحث": "zipfile38.ZipExtFile.seek",
    "زيبفيل_38_اضمم_يكست_ملف_اطّلع": "zipfile38.ZipExtFile.peek",
    "زيبفيل_38_اضمم_يكست_ملف_اقرأ": "zipfile38.ZipExtFile.read",
    "زيبفيل_38_اضمم_يكست_ملف_اقرأ_1": "zipfile38.ZipExtFile.read1",
    "زيبفيل_38_اضمم_يكست_ملف_تيل": "zipfile38.ZipExtFile.tell",
    "زيبفيل_38_اضمم_يكست_ملف_ريدابل": "zipfile38.ZipExtFile.readable",
    "زيبفيل_38_اضمم_يكست_ملف_ريدلين": "zipfile38.ZipExtFile.readline",
    "زيبفيل_38_اضمم_يكست_ملف_سيكابل": "zipfile38.ZipExtFile.seekable",
    "زيبفيل_38_باد_اضمم_ملف": "zipfile38.BadZipFile",
    "زيبفيل_38_بي_اضمم_ملف": "zipfile38.PyZipFile",
    "زيبفيل_38_بي_اضمم_ملف_وريتيبي": "zipfile38.PyZipFile.writepy",
    "زيبفيل_38_لارج_اضمم_ملف": "zipfile38.LargeZipFile",
    "زيبفيل_38_مسار": "zipfile38.Path",
    "زيبفيل_38_مسار_اقرأ_بايتات": "zipfile38.Path.read_bytes",
    "زيبفيل_38_مسار_اقرأ_نص": "zipfile38.Path.read_text",
    "زيبفيل_38_مسار_جوينباث": "zipfile38.Path.joinpath",
    "زيبفيل_38_مسار_هل_دير": "zipfile38.Path.is_dir",
    "زيبفيل_38_مسار_هل_ملف": "zipfile38.Path.is_file",
    "زيبفيل_38_مسار_يتيردير": "zipfile38.Path.iterdir",
    "زيبفيل_38_مسار_يكسيستس": "zipfile38.Path.exists",
    "زيبفيل_38_مين": "zipfile38.main",
    "زيبفيل_38_هل_زيبفيل": "zipfile38.is_zipfile",
}

ZIPFILE38_CONSTS = {
    "زيبفيل_38_BZIP2_فيرسيون": "zipfile38.BZIP2_VERSION",
    "زيبفيل_38_LZMA_فيرسيون": "zipfile38.LZMA_VERSION",
    "زيبفيل_38_MAX_يكستراكت_فيرسيون": "zipfile38.MAX_EXTRACT_VERSION",
    "زيبفيل_38_ZIP64_LIMIT": "zipfile38.ZIP64_LIMIT",
    "زيبفيل_38_ZIP64_فيرسيون": "zipfile38.ZIP64_VERSION",
    "زيبفيل_38_ZIP_BZIP2": "zipfile38.ZIP_BZIP2",
    "زيبفيل_38_ZIP_LZMA": "zipfile38.ZIP_LZMA",
    "زيبفيل_38_ZIP_MAX_كومينت": "zipfile38.ZIP_MAX_COMMENT",
    "زيبفيل_38_ZIP_ديفلاتيد": "zipfile38.ZIP_DEFLATED",
    "زيبفيل_38_ZIP_ستوريد": "zipfile38.ZIP_STORED",
    "زيبفيل_38_ZIP_فيليكاونت_LIMIT": "zipfile38.ZIP_FILECOUNT_LIMIT",
    "زيبفيل_38_اضمم_يكست_ملف_MAX_N": "zipfile38.ZipExtFile.MAX_N",
    "زيبفيل_38_اضمم_يكست_ملف_MAX_SEEK_READ": "zipfile38.ZipExtFile.MAX_SEEK_READ",
    "زيبفيل_38_اضمم_يكست_ملف_MIN_READ_SIZE": "zipfile38.ZipExtFile.MIN_READ_SIZE",
    "زيبفيل_38_افتراضي_فيرسيون": "zipfile38.DEFAULT_VERSION",
}

IMPORT_MODULES = ['zipfile38']
IMPORT_CHECK = r"(?<![\w.])(?:zipfile38)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZIPFILE38_HELP = [
    "# zipfile38 - مكتبة zipfile38 للغة APL",
]

_ZIPFILE38_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zipfile38_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZIPFILE38_CONSTS:
        return ZIPFILE38_CONSTS[word]
    if word in ZIPFILE38_FUNCS:
        return ZIPFILE38_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZIPFILE38_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZIPFILE38_TOKEN.sub(_zipfile38_replace, text)
